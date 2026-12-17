#!/usr/bin/env python3
"""Two tools for a supply-quality concierge pilot. Standard library only (Python 3.8+).

  gap      Which observable attribute separates your best units from your worst?
  readout  Did the hand-done upgrade move the metric, net of everything else
           that changed over the same weeks?

GAP
---
CSV with one row per unit (listing, profile, store, template ...). One column is
the outcome; every other numeric column is a candidate attribute. The outcome
can be a rate, a count or a yes/no written as 1/0.

    python concierge_pilot.py gap units.csv --metric conversion --id listing_id
    python concierge_pilot.py gap units.csv --metric days_to_sell --lower-is-better

READOUT
-------
For units that keep trading (a listing booked week after week), one row per
unit with the metric over equal windows before and after the upgrade:

    pair_id,group,before,after
    1,treated,3,7
    1,control,4,4

For units that convert once (a used item, a job post), there is no "before".
Give the outcome over a fixed window from listing, 1/0 or a number:

    pair_id,group,outcome
    1,treated,1
    1,control,0

'group' is treated or control (upgraded/untouched, pilot/twin and similar are
understood; anything else is refused, never guessed). 'pair_id' links each
upgraded unit to its matched untouched twin. Leave the column out only if you
did not match; the comparison is then weaker.

    python concierge_pilot.py readout pilot.csv --cost-per-unit 50 --margin-per-metric-unit 12 --horizon-periods 12
"""
import argparse
import csv
import itertools
import math
import random
import re
import statistics as st
import sys

TREATED = {"treated", "treatment", "upgraded", "upgrade", "test", "pilot", "concierge", "variant", "t", "1", "yes", "true"}
CONTROL = {"control", "untouched", "twin", "holdout", "baseline", "comparison", "c", "0", "no", "false"}


def load(path):
    for enc in ("utf-8-sig", "cp1252"):
        try:
            with open(path, newline="", encoding=enc) as f:
                reader = csv.DictReader(f)
                if not reader.fieldnames:
                    sys.exit(f"{path} is empty.")
                cols = [(c or "").strip() for c in reader.fieldnames]
                if len(cols) == 1 and (";" in cols[0] or "\t" in cols[0]):
                    sys.exit(f"{path} does not look comma-separated. Save it as a comma-separated CSV.")
                rows = []
                for line, r in enumerate(reader, 2):
                    if None in r:
                        sys.exit(f"Line {line} has more cells than the header. If a text field contains a comma, "
                                 "put it in double quotes.")
                    row = {(k or "").strip(): (v or "").strip() for k, v in r.items()}
                    if any(row.values()):
                        row["_line"] = line
                        rows.append(row)
            if not rows:
                sys.exit(f"{path} has a header but no data rows.")
            return rows, cols
        except UnicodeDecodeError:
            continue
        except OSError as e:
            sys.exit(f"Cannot read {path}: {e.strerror or e}")
    sys.exit(f"Cannot decode {path}. Save it as UTF-8.")


def fnum(v):
    """Number or None. Refuses a decimal comma rather than misreading 1,5 as 15."""
    if v is None or v == "":
        return None
    s = v.replace("%", "").replace("$", "").replace("£", "").replace("€", "").strip()
    if re.fullmatch(r"-?\d+,\d{1,2}", s):
        sys.exit(f"'{v}' looks like a decimal comma. Use a dot for decimals (1.5) and re-export.")
    try:
        x = float(s.replace(",", ""))
    except ValueError:
        return None
    return None if math.isnan(x) or math.isinf(x) else x


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(a, b):
    ma, mb = st.fmean(a), st.fmean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den if den else 0.0


def fmt_p(p):
    return "< 0.001" if p < 0.001 else f"{p:.3f}"


# ---------------------------------------------------------------- gap

def cmd_gap(a):
    rows, cols = load(a.csv)
    if a.metric not in cols:
        sys.exit(f"Metric column '{a.metric}' not found. Columns: {', '.join(cols)}")
    data = [(fnum(r[a.metric]), r) for r in rows]
    bad = sum(1 for m, _ in data if m is None)
    data = [(m, r) for m, r in data if m is not None]
    if len(data) < 8:
        sys.exit(f"Only {len(data)} rows have a numeric '{a.metric}'"
                 + (f" ({bad} are blank or text)" if bad else "") + ". Need at least 8 units.")
    sign = -1 if a.lower_is_better else 1
    data.sort(key=lambda x: sign * x[0])
    vals = [m for m, _ in data]
    distinct = sorted(set(vals))
    if len(distinct) == 1:
        sys.exit(f"'{a.metric}' is the same for every unit, so there is no best and worst to compare.")
    if len(distinct) == 2:
        worst_v, best_v = (distinct[1], distinct[0]) if a.lower_is_better else (distinct[0], distinct[1])
        worst = [d for d in data if d[0] == worst_v]
        best = [d for d in data if d[0] == best_v]
        how = f"units with {a.metric} = {best_v:g} against units with {a.metric} = {worst_v:g}"
    else:
        q = max(2, len(data) // 4)
        lo_cut, hi_cut = vals[q - 1], vals[-q]
        worst = [d for d in data if sign * d[0] <= sign * lo_cut]
        best = [d for d in data if sign * d[0] >= sign * hi_cut]
        if lo_cut == hi_cut or len(worst) + len(best) > len(data):
            sys.exit(f"'{a.metric}' has too many tied values to form a best and a worst group.")
        how = "best quarter against worst quarter (units tied at a cut-off are kept together)"
    print(f"# Quality gap by `{a.metric}`" + (" (lower is better)" if a.lower_is_better else "") + "\n")
    print(f"{len(data)} units" + (f"; {bad} left out for a blank or non-numeric {a.metric}" if bad else "")
          + f". Comparing {how}.")
    if len(data) < 30:
        print(f"\n**Only {len(data)} units.** Treat everything below as a hint, not a finding.")
    print(f"\n- Worst group: {len(worst)} units, mean {a.metric} {st.fmean(m for m, _ in worst):.4g}")
    print(f"- Best group: {len(best)} units, mean {a.metric} {st.fmean(m for m, _ in best):.4g}\n")

    res = []
    for c in cols:
        if c in (a.metric, a.id):
            continue
        allv = [(m, fnum(r.get(c, ""))) for m, r in data]
        allv = [(m, v) for m, v in allv if v is not None]
        if len(allv) < len(data) * 0.6:
            continue
        sd = st.pstdev([v for _, v in allv])
        if sd == 0:
            continue
        b = [v for v in (fnum(r.get(c, "")) for _, r in worst) if v is not None]
        t = [v for v in (fnum(r.get(c, "")) for _, r in best) if v is not None]
        if len(b) < 2 or len(t) < 2:
            continue
        d = (st.fmean(t) - st.fmean(b)) / sd
        rho = sign * pearson(ranks([m for m, _ in allv]), ranks([v for _, v in allv]))
        res.append((abs(d), c, st.fmean(b), st.fmean(t), d, rho))
    if not res:
        sys.exit("No numeric attribute columns that vary between units. Score the attributes you can see "
                 "(1 to 5) and add them as columns.")
    res.sort(reverse=True)
    top = res[0][1]

    def col(c):
        return {id(r): fnum(r.get(c, "")) for _, r in data}

    topv = col(top)
    print(f"| Attribute | Worst-group mean | Best-group mean | Gap (std. units) | Rank corr. with outcome | "
          f"Rank corr. with `{top}` |")
    print("|---|---|---|---|---|---|")
    overlap = []
    for _, c, mb, mt, d, rho in res:
        if c == top:
            w = "-"
        else:
            cv = col(c)
            pairs = [(topv[k], cv[k]) for k in topv if topv[k] is not None and cv[k] is not None]
            r_top = pearson(ranks([x for x, _ in pairs]), ranks([y for _, y in pairs])) if len(pairs) > 3 else 0.0
            w = f"{r_top:+.2f}"
            if abs(r_top) >= 0.6 and abs(d) >= 0.5:
                overlap.append((c, r_top))
        print(f"| {c} | {mb:.3g} | {mt:.3g} | {d:+.2f} | {rho:+.2f} | {w} |")
    print("\n## How to read this\n")
    print("- **Gap** is best-group mean minus worst-group mean, in standard deviations of that attribute across "
          "all units. Above about 0.8 is large; below 0.2 is nothing. A positive rank correlation means more of "
          "the attribute goes with a better outcome.")
    if overlap:
        names = ", ".join(f"{c} ({r:+.2f})" for c, r in overlap)
        print(f"- **Moves together with `{top}`: {names}.** These may be the same underlying thing measured "
              "twice. Do not count them as separate causes; the pilot should change one and hold the other.")
    print("- This is correlation. Good suppliers do many things well at once, so the top attribute is a "
          "**candidate** for the pilot, not a proven cause. Airbnb's 2.5x figure for photographed listings had "
          "this flaw; an independent study that adjusted for which hosts took part put the effect on occupancy "
          "near 9%.")
    print("- Choose the pilot attribute by three tests: large gap here, buyers visibly judge on it, and suppliers "
          "struggle to fix it themselves. Then prove it with `readout`.")


# ---------------------------------------------------------------- readout

def perm_p_paired(diffs, rng):
    n = len(diffs)
    obs = abs(st.fmean(diffs))
    if n <= 16:
        cnt = tot = 0
        for signs in itertools.product((1, -1), repeat=n):
            tot += 1
            if abs(st.fmean(s * d for s, d in zip(signs, diffs))) >= obs - 1e-12:
                cnt += 1
        return cnt / tot
    cnt, B = 0, 10000
    for _ in range(B):
        if abs(st.fmean(d if rng.random() < 0.5 else -d for d in diffs)) >= obs - 1e-12:
            cnt += 1
    return (cnt + 1) / (B + 1)


def perm_p_unpaired(t, c, rng):
    obs = abs(st.fmean(t) - st.fmean(c))
    pool = t + c
    cnt, B = 0, 10000
    for _ in range(B):
        rng.shuffle(pool)
        if abs(st.fmean(pool[:len(t)]) - st.fmean(pool[len(t):])) >= obs - 1e-12:
            cnt += 1
    return (cnt + 1) / (B + 1)


def boot_ci(vals, rng, B=5000):
    n = len(vals)
    means = sorted(st.fmean(vals[rng.randrange(n)] for _ in range(n)) for _ in range(B))
    return means[int(0.025 * B)], means[int(0.975 * B)]


def cmd_readout(a):
    rows, cols = load(a.csv)
    lower = {c.lower(): c for c in cols}
    rng = random.Random(7)
    if "group" not in lower:
        sys.exit(f"Need a 'group' column. Found: {', '.join(cols)}")
    one_off = "outcome" in lower and not ("before" in lower and "after" in lower)
    if not one_off and not ("before" in lower and "after" in lower):
        sys.exit("Need either 'before' and 'after' columns (units that keep trading) or an 'outcome' column "
                 f"(units that convert once). Found: {', '.join(cols)}")
    treated_labels = {a.treated_label.lower()} if a.treated_label else TREATED
    control_labels = {a.control_label.lower()} if a.control_label else CONTROL
    has_pair = "pair_id" in lower
    if has_pair:
        blanks = [r["_line"] for r in rows if not r[lower["pair_id"]]]
        if blanks and len(blanks) < len(rows):
            sys.exit(f"pair_id is blank on line(s) {', '.join(map(str, blanks[:8]))}. Fill it in for every row, "
                     "or remove the column if the units were not matched.")
        has_pair = not blanks

    T, C, pairs, unknown = [], [], {}, set()
    for r in rows:
        g = r[lower["group"]].lower()
        if g in treated_labels:
            is_t = True
        elif g in control_labels:
            is_t = False
        else:
            unknown.add(r[lower["group"]])
            continue
        if one_off:
            b, af = 0.0, fnum(r[lower["outcome"]])
        else:
            b, af = fnum(r[lower["before"]]), fnum(r[lower["after"]])
        if b is None or af is None:
            sys.exit(f"Line {r['_line']}: a metric value is blank or not a number. Fix or remove the row "
                     "(and its twin) deliberately; rows are never dropped silently.")
        (T if is_t else C).append((b, af))
        if has_pair:
            slot = pairs.setdefault(r[lower["pair_id"]], {})
            key = "t" if is_t else "c"
            if key in slot:
                sys.exit(f"Pair {r[lower['pair_id']]} has two {'upgraded' if is_t else 'untouched'} rows. "
                         "Each pair needs exactly one of each.")
            slot[key] = af - b
    if unknown:
        sys.exit(f"Unrecognised group label(s): {', '.join(sorted(unknown))}. Use 'treated' and 'control', or "
                 "say which is which with --treated-label and --control-label.")
    if not T or not C:
        sys.exit("Need both upgraded and untouched rows. Without untouched units you cannot separate the "
                 "upgrade from seasonality, a marketing push, or regression to the mean.")
    if has_pair:
        broken = [k for k, p in pairs.items() if len(p) < 2]
        if broken:
            sys.exit(f"Incomplete pair(s): {', '.join(broken[:8])}. Each pair needs one upgraded and one "
                     "untouched row. Complete them or remove them deliberately.")

    tb, ta = st.fmean(b for b, _ in T), st.fmean(x for _, x in T)
    cb, ca = st.fmean(b for b, _ in C), st.fmean(x for _, x in C)
    print("# Concierge pilot read-out\n")
    if one_off:
        print("One-off outcome per unit (no before period), so this is a straight comparison of upgraded units "
              "with their untouched twins.\n")
        print("| Group | Units | Mean outcome |")
        print("|---|---|---|")
        print(f"| Upgraded | {len(T)} | {ta:.3g} |")
        print(f"| Untouched | {len(C)} | {ca:.3g} |")
    else:
        print("| Group | Units | Before | After | Change |")
        print("|---|---|---|---|---|")
        print(f"| Upgraded | {len(T)} | {tb:.3g} | {ta:.3g} | {ta - tb:+.3g} |")
        print(f"| Untouched | {len(C)} | {cb:.3g} | {ca:.3g} | {ca - cb:+.3g} |")

    n_eff = len(pairs) if has_pair else min(len(T), len(C))
    if has_pair:
        diffs = [p["t"] - p["c"] for p in pairs.values()]
        did = st.fmean(diffs)
        wins = sum(1 for d in diffs if d > 0)
        losses = sum(1 for d in diffs if d < 0)
        print(f"\n- Matched pairs: {len(diffs)}. Upgraded unit beat its twin in {wins}, lost in {losses}, "
              f"tied in {len(diffs) - wins - losses}.")
    else:
        dt, dc = [x - b for b, x in T], [x - b for b, x in C]
        did = st.fmean(dt) - st.fmean(dc)
        print("\n- Unmatched design: weaker than matched pairs; the interval below is deliberately wide.")
    label = ("Difference between upgraded and untouched" if one_off
             else "Net effect of the upgrade (difference-in-differences)")
    per = "per unit" if one_off else "per unit per period"
    rel_base = ca if one_off else tb
    rel = f"{did / rel_base:+.0%} on the {'untouched group' if one_off else 'upgraded group' + chr(39) + 's baseline'}" \
        if rel_base > 0 else "no relative figure: the baseline is zero or negative"
    print(f"- **{label}: {did:+.3g} {per}** ({rel})")

    if n_eff < 5:
        print(f"- Only {n_eff} {'pair(s)' if has_pair else 'unit(s) per group'}: too few for an interval or a "
              "p-value to mean anything.")
        print("\n## Verdict\n")
        print("**Too small to read.** Report the direction as an anecdote and extend the pilot to at least "
              "20 pairs before deciding anything.")
        return
    if has_pair:
        p = perm_p_paired(diffs, rng)
        lo, hi = boot_ci(diffs, rng)
    else:
        p = perm_p_unpaired(dt, dc, rng)
        lo, hi = boot_ci(dt, rng)
        clo, chi = boot_ci(dc, rng)
        lo, hi = lo - chi, hi - clo
    print(f"- 95% interval: {lo:+.3g} to {hi:+.3g}. Permutation p-value: {fmt_p(p)}.")
    if not one_off:
        naive = ta - tb
        if abs(naive) > 1e-12 and abs(naive - did) / abs(naive) > 0.25:
            print(f"- The plain before/after number ({naive:+.3g}) would have "
                  f"{'over' if abs(naive) > abs(did) else 'under'}stated the effect; the untouched group moved "
                  f"{ca - cb:+.3g} on its own.")
    print("- If twins compete for the same buyers, some of the upgraded unit's gain is taken from its twin and "
          "this comparison counts it twice. Check that the untouched group did not fall behind units outside "
          "the pilot.")

    econ = a.cost_per_unit is not None and a.margin_per_metric_unit is not None
    pays = None
    cur = a.currency + (" " if a.currency[-1:].isalpha() else "")
    money = lambda x: f"{'-' if x < 0 else ''}{cur}{abs(x):,.2f}"
    econ_lines = []
    if econ:
        gain, glo, ghi = (did * a.margin_per_metric_unit, lo * a.margin_per_metric_unit,
                          hi * a.margin_per_metric_unit)
        econ_lines.append(f"- Cost to upgrade one unit: {money(a.cost_per_unit)}")
        if one_off:
            net = gain - a.cost_per_unit
            pays = net > 0
            econ_lines.append(f"- Extra margin per upgraded unit: {money(gain)} (interval {money(glo)} to "
                              f"{money(ghi)})")
            econ_lines.append(f"- **Net per upgraded unit: {money(net)}.** A unit that converts once has to pay "
                              "for its upgrade in that one conversion.")
            if pays and glo - a.cost_per_unit <= 0:
                econ_lines.append("- At the low end of the interval it loses money. Tighten the estimate before "
                                  "scaling.")
        else:
            econ_lines.append(f"- Extra margin per upgraded unit per period: {money(gain)} (interval "
                              f"{money(glo)} to {money(ghi)})")
            if gain > 0:
                pb = a.cost_per_unit / gain
                horizon = a.horizon_periods
                pays = pb <= horizon if horizon else True
                econ_lines.append(f"- **Payback: {pb:.1f} periods.**")
                if horizon:
                    roi = (gain * horizon - a.cost_per_unit) / a.cost_per_unit
                    econ_lines.append(f"- Return over {horizon} periods, if the lift persists: {roi:+.0%}. Check "
                                      "persistence: photo and copy upgrades usually last, promotional boosts do "
                                      "not.")
                if glo <= 0:
                    econ_lines.append("- At the low end of the interval the upgrade never pays back. Tighten the "
                                      "estimate before scaling.")
            else:
                pays = False
                econ_lines.append("- Does not pay back.")

    print("\n## Verdict\n")
    if p < 0.05 and did < 0:
        print("**The upgrade made things worse.** The upgraded units did reliably worse than their twins. Stop, "
              "and find out what the change removed that buyers relied on before trying another attribute.")
    elif p < 0.05 and did > 0:
        if not econ:
            print("**The upgrade works.** Whether it pays is a separate question: pass --cost-per-unit and "
                  "--margin-per-metric-unit to answer it before moving up the scale ladder.")
        elif pays:
            print("**The upgrade works and pays for itself** on the figures below. Move to the next rung of the "
                  "scale ladder.")
        else:
            print("**The upgrade works but does not pay at this cost.** The lift is real; the way it is delivered "
                  "is too expensive. Find a cheaper way to deliver the same change before scaling.")
    elif did > 0:
        print("**Promising, not proven.** The direction is right but a pilot this size cannot rule out luck. "
              "Extend to more pairs before funding a programme.")
    else:
        print("**No lift shown.** Either this attribute is not the bottleneck or the upgrade was not good enough "
              "to matter. Go back to `gap` and pick the next candidate.")
    if econ:
        print("\n## Economics\n")
        for line in econ_lines:
            print(line)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gap", help="rank attributes by how much they separate best units from worst")
    g.add_argument("csv")
    g.add_argument("--metric", required=True, help="outcome column")
    g.add_argument("--id", default="id", help="identifier column to leave out of the comparison")
    g.add_argument("--lower-is-better", action="store_true",
                   help="set when a smaller outcome is better (days to sell, refund rate)")
    g.set_defaults(fn=cmd_gap)
    r = sub.add_parser("readout", help="read a matched-pair pilot")
    r.add_argument("csv")
    r.add_argument("--cost-per-unit", type=float, help="cost of upgrading one unit")
    r.add_argument("--margin-per-metric-unit", type=float,
                   help="contribution margin to you per one unit of the metric (per booking, per sale)")
    r.add_argument("--horizon-periods", type=int,
                   help="periods you are willing to wait for payback (ignored for one-off outcomes)")
    r.add_argument("--currency", default="$", help="currency symbol for the economics (default $)")
    r.add_argument("--treated-label", help="group label for upgraded units, if not a standard one")
    r.add_argument("--control-label", help="group label for untouched units, if not a standard one")
    r.set_defaults(fn=cmd_readout)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
