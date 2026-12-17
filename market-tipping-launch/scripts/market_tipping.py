#!/usr/bin/env python3
"""Per-market tipping-point tools for a marketplace or any local-network product.

Standard library only (Python 3.8+). Two subcommands:

  threshold   Find YOUR tipping threshold from history instead of borrowing
              Airbnb's, and check whether the data really supports one.
  status      Where does each market stand against the threshold, which side
              is short, and what is the next move?

THRESHOLD
---------
CSV, one row per market per period (period must sort in time order as text,
for example 2026-03):

    market,period,reviewed_supply,transactions
    Lisbon,2025-01,12,40
    Lisbon,2025-02,19,66
    ...

    python market_tipping.py threshold history.csv

STATUS
------
CSV, one row per market, as of the latest period:

    market,active_supply,reviewed_supply,utilization
    Lisbon,640,420,0.71
    Porto,330,171,0.64
    Braga,40,13,0.18

  active_supply    live units (listings, drivers, sellers, mentors ...)
  reviewed_supply  units with at least one completed, reviewed transaction
  utilization      share of offered capacity that was used in the period
                   (occupancy, fill rate, hours booked / hours offered),
                   as a fraction (0.71) or a percentage (71)

    python market_tipping.py status markets.csv --reviewed-target 60

--reviewed-target defaults to 100 and --supply-target to 3x that: Airbnb's
internal 300 / 100 heuristic for a city (credited to Nathan Blecharczyk,
relayed by Jonathan Golden). It is a starting guess for other products,
nothing more. Replace it with the output of `threshold`.
"""
import argparse
import csv
import math
import random
import statistics as st
import sys
from collections import defaultdict


# ---------------------------------------------------------------- input

def load(path, required):
    try:
        f = open(path, newline="", encoding="utf-8-sig")
    except OSError as e:
        sys.exit(f"Cannot read {path}: {e.strerror or e}")
    with f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            sys.exit(f"{path} is empty. Expected a header row with: {', '.join(required)}")
        cols = [(c or "").strip().lower() for c in reader.fieldnames]
        missing = [c for c in required if c not in cols]
        if missing and len(cols) == 1 and (";" in cols[0] or "\t" in cols[0]):
            sys.exit(f"{path} does not look comma-separated (the header is one column: {cols[0]}). "
                     "Save it as a comma-separated CSV.")
        if missing:
            sys.exit(f"{path} is missing column(s): {', '.join(missing)}. Found: {', '.join(cols)}")
        rows = []
        for line, r in enumerate(reader, 2):
            row = {(k or "").strip().lower(): (v or "").strip()
                   for k, v in r.items() if k is not None and isinstance(v, str)}
            if any(row.values()):
                row["_line"] = line
                rows.append(row)
    if not rows:
        sys.exit(f"{path} has a header but no data rows.")
    return rows


def num(row, col, allow_blank=False):
    v = row.get(col, "")
    if v == "" and allow_blank:
        return None
    try:
        x = float(v.replace(",", "").replace("%", ""))
    except ValueError:
        sys.exit(f"Line {row['_line']}: {col} is '{v}', expected a number.")
    if x < 0 or math.isnan(x) or math.isinf(x):
        sys.exit(f"Line {row['_line']}: {col} is {v}; it cannot be negative.")
    return x


# ---------------------------------------------------------------- status

def cmd_status(a):
    rows = load(a.csv, ["market", "active_supply", "reviewed_supply"])
    if a.reviewed_target <= 0 or (a.supply_target is not None and a.supply_target <= 0):
        sys.exit("Targets must be greater than zero.")
    if not 0 <= a.util_low < a.util_high <= 1:
        sys.exit("Need 0 <= --util-low < --util-high <= 1 (fractions, e.g. 0.30 and 0.70).")

    data = []
    for r in rows:
        data.append([r["market"] or "?", num(r, "active_supply"), num(r, "reviewed_supply"),
                     num(r, "utilization", allow_blank=True)])
    us = [d[3] for d in data if d[3] is not None]
    if us:
        top = max(us)
        if top > 100:
            sys.exit("utilization above 100 found. Give it as a fraction (0.71) or a percentage (71).")
        if top > 1.5:
            for d in data:
                if d[3] is not None:
                    d[3] /= 100
        elif top > 1:
            sys.exit(f"utilization of {top:g} is ambiguous: a fraction cannot exceed 1, and as a percentage it "
                     "would be under 2%. Give every value as a fraction (0.71) or every value as a percentage (71).")

    rt = a.reviewed_target
    if a.supply_target is not None:
        stt, st_note = a.supply_target, "as given"
    else:
        ratios = [s / rv for _, s, rv, _ in data if rv >= rt and rv > 0]
        if ratios:
            ratio = st.median(ratios)
            stt = rt * ratio
            st_note = (f"reviewed target x {ratio:.1f}, your own active-to-reviewed ratio in the "
                       f"{len(ratios)} market(s) already past the reviewed target")
        else:
            stt = rt * 3
            st_note = ("reviewed target x 3, Airbnb's 300:100 ratio, a placeholder because none of your markets "
                       "is past the reviewed target yet")

    out, notes = [], []
    names = [d[0] for d in data]
    for dup in sorted({x for x in names if names.count(x) > 1}):
        notes.append(f"{dup} appears {names.count(dup)} times. This command expects one row per market (the "
                     "latest period); the rows are shown separately and the counts below treat them as "
                     "separate markets.")
    for name, s, rv, u in data:
        if rv > s:
            notes.append(f"{name}: reviewed supply ({rv:,.0f}) exceeds active supply ({s:,.0f}). Reviewed units "
                         "should be a subset of active ones; check the export.")
        ps, pr = s / stt, rv / rt
        prog = min(ps, pr)
        stage = "tipped" if prog >= 1 else "building" if prog >= 0.33 else "seeding"
        raw = ("unknown" if u is None else "supply" if u >= a.util_high
               else "demand" if u <= a.util_low else "balanced")
        need_s = max(0.0, stt - s)
        reviews_lag = pr < ps
        if stage == "seeding" and ps < 0.33:
            short = "supply (too few units to read demand)"
            move = (f"Hand-recruit supply: {need_s:,.0f} more units to reach the target, chosen for the mix "
                    "buyers want. Do not pay for demand yet")
        elif stage == "seeding":
            short = raw
            if raw == "supply":
                move = ("Units are in use but few are reviewed: transactions are not turning into reviews. "
                        "Fix review collection before anything else")
            else:
                move = ("Supply exists but is unproven: stop recruiting, send demand to unreviewed units, "
                        "get first reviews")
        elif stage == "building":
            short = raw
            if raw == "supply":
                move = (f"Demand is outrunning supply: recruit {need_s:,.0f} more units"
                        + ("; busy units are still unreviewed, so fix review collection too" if reviews_lag else ""))
            elif raw == "demand":
                move = ("Supply is idle: pause recruiting and bring demand"
                        + (", routed to unreviewed units first" if reviews_lag else ""))
            elif reviews_lag:
                move = (f"Reviews are the gap ({rv:,.0f} of {rt:,.0f}): route demand to unreviewed units "
                        "before adding supply")
            else:
                move = f"Add {need_s:,.0f} units, biased to the mix that fills fastest"
        else:
            short = raw
            move = {"supply": "Grow supply (supplier referrals first) or raise price",
                    "demand": "Shift spend to demand; pause supply recruiting",
                    "balanced": "Self-sustaining: take the launch team off this market",
                    "unknown": "Measure utilization to see which side to push"}[raw]
        out.append((prog, name, s, rv, u, stage, short, move))
    out.sort(key=lambda o: -o[0])

    print(f"# Market status\n")
    print(f"- Reviewed target: {rt:,.0f}. Active-supply target: {stt:,.0f} ({st_note}).")
    print(f"- Short side is read from utilization: supply at or above {a.util_high:.0%}, demand at or below "
          f"{a.util_low:.0%}. Those cut-offs are placeholders until set from your own data.\n")
    print("| Market | Active | Reviewed | Utilization | Progress to tip | Stage | Short side | Next move |")
    print("|---|---|---|---|---|---|---|---|")
    for prog, m, s, rv, u, stage, short, move in out:
        us_ = "n/a" if u is None else f"{u:.0%}"
        ptxt = f"{prog:.0%}" if prog < 10 else "over 1000%"
        print(f"| {m} | {s:,.0f} | {rv:,.0f} | {us_} | {ptxt} | {stage} | {short} | {move} |")

    tipped = [o for o in out if o[5] == "tipped"]
    rest = [o for o in out if o[5] != "tipped"]
    n_seed = sum(1 for o in out if o[5] == "seeding")
    print(f"\n{len(tipped)} tipped, {len(rest) - n_seed} building, {n_seed} seeding.")
    print("\nProgress is the lower of active/target and reviewed/target, because supply nobody has transacted "
          "with does not yet convert buyers.")

    print("\n## Where launch effort should go\n")
    if rest:
        focus = [o[1] for o in rest[:2]] if len(rest) > 1 and rest[1][0] >= 0.5 * max(rest[0][0], 1e-9) else [rest[0][1]]
        paused = [o[1] for o in rest if o[1] not in focus]
        if tipped:
            print(f"- Tipped ({', '.join(o[1] for o in tipped)}): these need balancing, not a launch team.")
        else:
            print("- **No market has tipped.** Until one does, nothing has shown that the playbook works.")
        print(f"- **Concentrate launch effort on: {', '.join(focus)}** (furthest along of those not yet tipped).")
        if paused:
            print(f"- Hold at maintenance, with no recruiting or demand spend: {', '.join(paused)}.")
    else:
        print("- Every market is past the threshold. The launch team is free.")
    print("\n## Gate for opening another market\n")
    gate_ok = bool(tipped) and len(rest) <= 1
    print("Open a new market only when all of these hold:")
    print(f"1. At least one market has tipped: {'yes' if tipped else 'NO'}.")
    print(f"2. No more than one open market is still below the threshold: "
          f"{'yes' if len(rest) <= 1 else f'NO ({len(rest)} are)'}.")
    print("3. A tipped market has held its transactions per reviewed unit for a quarter without launch effort "
          "(check in the history; this script cannot see it).")
    print("4. The launch kit from the tipped market is written down.")
    print(f"\nOn the two conditions visible here: **{'gate open, subject to 3 and 4' if gate_ok else 'gate closed'}**.")
    if notes:
        print("\n## Data notes\n")
        for n in notes:
            print(f"- {n}")


# ---------------------------------------------------------------- threshold

def best_split(xs, ys, min_side):
    """xs ascending. Best single upward step in ys: returns (share of variance explained, index of the
    first point in the upper group), or (0, None)."""
    n = len(xs)
    tot = sum(ys)
    mean = tot / n
    sse = sum((y - mean) ** 2 for y in ys)
    if sse <= 0:
        return 0.0, None
    best_r2, best_i, run = 0.0, None, 0.0
    for i in range(1, n):
        run += ys[i - 1]
        if i < min_side or n - i < min_side or xs[i] == xs[i - 1]:
            continue
        ml, mr = run / i, (tot - run) / (n - i)
        if mr <= ml:
            continue
        r2 = (i * (ml - mean) ** 2 + (n - i) * (mr - mean) ** 2) / sse
        if r2 > best_r2:
            best_r2, best_i = r2, i
    return best_r2, best_i


def cmd_threshold(a):
    rows = load(a.csv, ["market", "period", "reviewed_supply", "transactions"])
    by = defaultdict(list)
    skipped = 0
    for r in rows:
        s, t = num(r, "reviewed_supply"), num(r, "transactions")
        if s <= 0:
            skipped += 1
            continue
        by[r["market"] or "?"].append((r["period"], s, t / s))
    for m in by:
        by[m].sort()
    if len({len(r["period"]) for r in rows}) > 1:
        sys.exit("period values have different lengths (for example 2025-9 and 2025-10), so they will not sort "
                 "in time order. Write every period the same way, zero-padded: 2025-09.")
    obs = [(s, p, m, per) for m, seq in by.items() for per, s, p in seq]
    n = len(obs)
    if n < 24 or len(by) < 2:
        sys.exit(f"{n} usable market-periods from {len(by)} market(s). A threshold needs at least 24 "
                 "market-periods from at least 2 markets, and is only believable with several markets on each "
                 "side of it. Use a placeholder threshold and collect more history.")
    obs.sort(key=lambda o: o[0])
    prods = [o[1] for o in obs]
    eps = 0.05 * (st.median(prods) or 1.0)
    logp = lambda p: math.log(p + eps)
    xs, ys = [o[0] for o in obs], [logp(o[1]) for o in obs]
    min_side = max(5, int(0.15 * n))

    print(f"# Tipping threshold from history\n")
    print(f"{len(by)} markets, {n} market-periods"
          + (f" ({skipped} rows with zero reviewed supply left out)" if skipped else "") + ".\n")

    # Table for the eye: geometric buckets, since supply grows multiplicatively.
    k = max(3, a.buckets)
    lo_s, hi_s = xs[0], xs[-1]
    ratio = (hi_s / lo_s) ** (1 / k) if hi_s > lo_s else 1
    edges = [lo_s * ratio ** i for i in range(1, k)]
    chunks, cur, e = [], [], 0
    for o in obs:
        while e < len(edges) and o[0] > edges[e]:
            e += 1
            if len(cur) >= 5:
                chunks.append(cur)
                cur = []
        cur.append(o)
    if cur:
        if len(cur) >= 5 or not chunks:
            chunks.append(cur)
        else:
            chunks[-1].extend(cur)
    print("| Reviewed supply | Market-periods | Markets | Median transactions per reviewed unit |")
    print("|---|---|---|---|")
    for c in chunks:
        print(f"| {c[0][0]:,.0f} to {c[-1][0]:,.0f} | {len(c)} | {len({o[2] for o in c})} | "
              f"{st.median(o[1] for o in c):.2f} |")
    print("\nTransactions per reviewed unit is the liquidity signal. Below a tipping point each added unit brings "
          "its own share of demand and no more. Above it, units get busier as supply grows, because buyers start "
          "finding what they want and coming back.\n")

    r2, i = best_split(xs, ys, min_side)
    print("## Is there a threshold?\n")
    if i is None:
        print("**No.** Productivity per unit is not higher at high supply than at low supply anywhere in this data.")
        no_threshold_advice()
        return
    T = xs[i]
    below, above = [o for o in obs if o[0] < T], [o for o in obs if o[0] >= T]
    mb, ma = st.median(o[1] for o in below), st.median(o[1] for o in above)
    step = ma / mb - 1 if mb > 0 else float("inf")

    rng = random.Random(20090201)
    perm_hits, n_perm, ysh = 0, 500, ys[:]
    for _ in range(n_perm):
        rng.shuffle(ysh)
        if best_split(xs, ysh, min_side)[0] >= r2:
            perm_hits += 1
    p_perm = (perm_hits + 1) / (n_perm + 1)

    if p_perm > 0.05 or step < 0.15:
        why = (f"the best candidate split (at {T:,.0f} reviewed units) is no stronger than shuffled data would "
               f"produce by chance (p = {p_perm:.2f})" if p_perm > 0.05 else
               f"the best candidate split (at {T:,.0f}) separates {mb:.2f} from {ma:.2f} transactions per unit, "
               f"a difference of only {step:+.0%}")
        print(f"**No clear threshold.** Across every supply level tried, {why}.")
        no_threshold_advice()
        return

    # Range: resample whole markets (months within a market are not independent).
    markets = list(by)
    boots = []
    for _ in range(400):
        pick = [rng.choice(markets) for _ in markets] if len(markets) >= 4 else None
        if pick:
            samp = [(s, logp(p)) for m in pick for _, s, p in by[m]]
        else:
            samp = [(o[0], logp(o[1])) for o in (rng.choice(obs) for _ in obs)]
        samp.sort()
        _, bi = best_split([s for s, _ in samp], [y for _, y in samp], min_side)
        if bi is not None:
            boots.append(samp[bi][0])
    boots.sort()
    if len(boots) >= 200:
        lo, hi = boots[int(0.10 * len(boots))], boots[min(len(boots) - 1, int(0.90 * len(boots)))]
    else:
        lo = hi = None

    # Does each market show it in its own history?
    periods = sorted({o[3] for o in obs})
    pidx = {p: j for j, p in enumerate(periods)}
    crossers, cross_at = [], {}
    for m, seq in by.items():
        b = [p for _, s, p in seq if s < T]
        ab = [p for _, s, p in seq if s >= T]
        if ab:
            cross_at[m] = min(pidx[per] for per, s, _ in seq if s >= T)
        if len(b) >= 3 and len(ab) >= 3 and st.median(b) > 0:
            crossers.append((m, st.median(ab) / st.median(b) - 1))
    confirmed = [c for c in crossers if c[1] >= 0.15]
    never = [m for m, seq in by.items() if all(s < T for _, s, _ in seq) and len(seq) >= 6]

    # Calendar control: did markets that stayed below change over the same dates?
    ctrl = []
    for m, _ in crossers:
        c = cross_at[m]
        for nm in never:
            pre = [p for per, _, p in by[nm] if pidx[per] < c]
            post = [p for per, _, p in by[nm] if pidx[per] >= c]
            if len(pre) >= 3 and len(post) >= 3 and st.median(pre) > 0:
                ctrl.append(st.median(post) / st.median(pre) - 1)
    ctrl_change = st.median(ctrl) if ctrl else None
    cross_times = [cross_at[m] for m, _ in crossers]
    same_date = len(cross_times) >= 3 and max(cross_times) - min(cross_times) <= 1

    rng_txt = (f"likely range {lo:,.0f} to {hi:,.0f}" if lo is not None and hi > lo
               else "range could not be estimated; treat the figure as rough")
    if not crossers or len(confirmed) * 2 < len(crossers):
        print(f"**A difference between markets, not a demonstrated tipping point.** Market-periods with "
              f"{T:,.0f} or more reviewed units run at {ma:.2f} transactions per unit against {mb:.2f} below "
              f"({step:+.0%}; chance alone would give this p = {p_perm:.3f}).")
        if not crossers:
            print("- But no market has enough history on both sides of that level, so the busy markets may "
                  "simply be better markets. Size and productivity can share a cause (a bigger city, a stronger "
                  "category) without one producing the other.")
        else:
            print(f"- But of the {len(crossers)} market(s) that crossed that level, {len(confirmed)} got more "
                  "productive on doing so. The gap is between markets, not within them.")
        print(f"- Use {T:,.0f} as a working target, labelled unproven, and rerun when a market has crossed it.")
        return

    calendar_fail = same_date or (ctrl_change is not None and ctrl_change >= 0.5 * step)
    if calendar_fail:
        head = (f"**Doubtful. There is a step at about {T:,.0f} reviewed units, but the calendar may explain it** "
                f"({rng_txt}). Read the checks below before using the figure.")
    elif ctrl_change is None:
        head = (f"**Probably, around {T:,.0f} reviewed units, but unconfirmed** ({rng_txt}). No market stayed "
                "small for comparison, so a company-wide change cannot be ruled out.")
    else:
        head = f"**Yes, around {T:,.0f} reviewed units** ({rng_txt})."
    print(head + "\n")
    print(f"- Below it: {mb:.2f} transactions per reviewed unit (median of {len(below)} market-periods). "
          f"At or above: {ma:.2f} ({len(above)} market-periods). Step: {step:+.0%}.")
    print(f"- Chance alone would produce a split this strong with p = {p_perm:.3f} "
          f"({n_perm} shuffles of the data).")
    print(f"- **Within markets:** {len(confirmed)} of {len(crossers)} markets that crossed this level got more "
          "productive when they did ("
          + ", ".join(f"{m} {d:+.0%}" for m, d in sorted(crossers, key=lambda c: -c[1])) + ").")
    if ctrl_change is not None:
        verdict = ("That is small next to the step, so the calendar does not explain it."
                   if ctrl_change < 0.5 * step else
                   "**That is a large part of the step.** Seasonality, a product change or a marketing push may "
                   "explain much of it; do not treat the threshold as established.")
        print(f"- **Calendar check:** over the same dates, markets that stayed below the level "
              f"({', '.join(never)}) changed by {ctrl_change:+.0%}. {verdict}")
    else:
        print("- **Calendar check not possible:** no market stayed below this level for long enough to serve as "
              "a comparison, so a seasonal or company-wide change cannot be ruled out.")
    if same_date:
        print("- **Warning: every market crossed within a month of each other.** A step that arrives on the same "
              "date everywhere is more likely a calendar or product event than tipping. Check what happened in "
              f"{periods[min(cross_times)]}.")
    half = len(below) // 2
    if half >= 5:
        b_lo, b_hi = st.median(o[1] for o in below[:half]), st.median(o[1] for o in below[half:])
        if b_lo > 0 and b_hi / b_lo - 1 >= 0.15:
            print(f"- Productivity was already rising below the level ({b_lo:.2f} in the lower half, {b_hi:.2f} "
                  "in the upper). That is a gradual gain more than a sharp tipping point; read the figure as the "
                  "middle of the climb.")
    target = hi if lo is not None and hi > T else T
    print(f"\n## Use it\n")
    if calendar_fail:
        print("Do not adopt this as the threshold yet. If you need a working target meanwhile, label it unproven:")
    print(f"Plan to the cautious end of the range: `python market_tipping.py status markets.csv "
          f"--reviewed-target {target:.0f}`. Leave --supply-target out and it is set from your own ratio of "
          "active to reviewed supply.")
    print("\nThis is a pattern in a handful of markets, not an experiment. It tells you roughly where markets "
          "like these started to pull; rerun it as each new market matures.")


def no_threshold_advice():
    print("\nEither no market has tipped yet, or this product does not have local network effects strong enough "
          "to tip. In the second case launching market by market still buys focus, but not a flywheel, and the "
          "case for funding many markets is weaker. Keep a placeholder target and rerun as history accumulates.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("status", help="stage, short side and next move per market")
    s.add_argument("csv")
    s.add_argument("--reviewed-target", type=float, default=100,
                   help="Reviewed units at which a market tips (default 100, Airbnb's placeholder)")
    s.add_argument("--supply-target", type=float, default=None,
                   help="Active units needed. Default: reviewed target x your own active:reviewed ratio in markets "
                        "past the reviewed target, or x3 if there are none")
    s.add_argument("--util-high", type=float, default=0.70,
                   help="Utilization at or above which supply is the short side (placeholder: set from your data)")
    s.add_argument("--util-low", type=float, default=0.30,
                   help="Utilization at or below which demand is the short side (placeholder: set from your data)")
    s.set_defaults(fn=cmd_status)
    t = sub.add_parser("threshold", help="find and test a tipping threshold in monthly history")
    t.add_argument("csv")
    t.add_argument("--buckets", type=int, default=6, help="Rows in the display table (does not affect the result)")
    t.set_defaults(fn=cmd_threshold)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
