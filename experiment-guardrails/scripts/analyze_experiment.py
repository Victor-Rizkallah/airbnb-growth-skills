#!/usr/bin/env python3
"""Read an A/B test the way a careful growth team does. Standard library only.

Input: a CSV of aggregated counts in long format. Required columns:
    variant, users, conversions
Optional:
    date            (YYYY-MM-DD) enables the day-by-day analysis
    any other col   is treated as a segment dimension (browser, country, platform ...)

One row per (date, segment values, variant). Example:

    date,browser,variant,users,conversions
    2026-03-02,chrome,control,5120,214
    2026-03-02,chrome,treatment,5098,221
    2026-03-02,ie,control,1010,40
    2026-03-02,ie,treatment,1003,22

Usage:
    python analyze_experiment.py results.csv --control control --planned-n 40000
    python analyze_experiment.py results.csv --where browser=chrome --from 2026-03-23   # check a specific claim

It reports, in order: sample-ratio mismatch, the overall effect with a
confidence interval, how the result moved over time (and what it was on the
day the planned sample was reached), and any segment that behaves differently
from everyone else.

Method notes: p-values are from a pooled two-proportion z-test. Intervals are
on the relative lift (log risk ratio, 95%). Near p = 0.05 the two can disagree
slightly about whether zero is excluded; trust the interval. A segment is
compared with all other users combined (a test of difference between the two
lifts), so a broken segment is caught whatever the overall result is.
"""
import argparse
import csv
import math
import sys
from collections import defaultdict
from statistics import NormalDist

N = NormalDist()
RESERVED = {"variant", "users", "conversions", "date"}
Z95 = N.inv_cdf(0.975)


def chi2_sf_1df(x):
    return math.erfc(math.sqrt(max(x, 0.0) / 2))


def srm_p(n_c, n_t, expected_t_share):
    tot = n_c + n_t
    if tot == 0:
        return 1.0
    e_t = tot * expected_t_share
    e_c = tot - e_t
    return chi2_sf_1df((n_t - e_t) ** 2 / e_t + (n_c - e_c) ** 2 / e_c)


def ztest(n_c, x_c, n_t, x_t):
    """Two-proportion z-test plus a log-risk-ratio interval. None if an arm is empty."""
    if min(n_c, n_t) <= 0:
        return None
    p_c, p_t = x_c / n_c, x_t / n_t
    pool = (x_c + x_t) / (n_c + n_t)
    se0 = math.sqrt(pool * (1 - pool) * (1 / n_c + 1 / n_t))
    p = 1.0 if se0 == 0 else 2 * (1 - N.cdf(abs((p_t - p_c) / se0)))
    out = {"p_c": p_c, "p_t": p_t, "abs": p_t - p_c, "p": p, "rel": None, "lo": None, "hi": None,
           "lrr": None, "se": None}
    if x_c > 0 and x_t > 0:
        lrr = math.log(p_t / p_c)
        se = math.sqrt((1 - p_c) / x_c + (1 - p_t) / x_t)
        out.update(rel=math.exp(lrr) - 1, lo=math.exp(lrr - Z95 * se) - 1, hi=math.exp(lrr + Z95 * se) - 1,
                   lrr=lrr, se=se)
    return out


def pct(x, signed=True):
    if x is None:
        return "n/a"
    return f"{x:+.1%}" if signed else f"{x:.2%}"


def pf(p):
    return "< 0.0001" if p < 0.0001 else f"{p:.4f}"


def ci(r):
    return "n/a" if r["lo"] is None else f"{pct(r['lo'])} to {pct(r['hi'])}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--control", default="control", help="Name of the control variant (default: control)")
    ap.add_argument("--treatment", help="Treatment variant to analyse (default: the only other one)")
    ap.add_argument("--expected-split", type=float, default=0.5,
                    help="Share of users the TREATMENT should receive (default 0.5)")
    ap.add_argument("--planned-n", type=int, help="Planned users per arm from sample_size.py")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--from", dest="date_from", help="Only rows on or after this date (YYYY-MM-DD)")
    ap.add_argument("--to", dest="date_to", help="Only rows on or before this date (YYYY-MM-DD)")
    ap.add_argument("--where", action="append", default=[], metavar="COL=VALUE",
                    help="Only rows where a segment column equals a value; repeatable")
    ap.add_argument("--force", action="store_true",
                    help="Print the full analysis even when the sample-ratio check fails")
    a = ap.parse_args()

    try:
        f = open(a.csv, newline="", encoding="utf-8-sig")
    except OSError as e:
        sys.exit(f"Cannot read {a.csv}: {e.strerror or e}")
    with f:
        reader = csv.DictReader(f)
        header = [h for h in (reader.fieldnames or []) if h is not None]
        rows = []
        for line, r in enumerate(reader, 2):
            if None in r:
                sys.exit(f"Line {line} has more cells than the header. Check for an unquoted comma.")
            if any((v or "").strip() for v in r.values()):
                rows.append({k: (v or "") for k, v in r.items()})
    if not header:
        sys.exit(f"{a.csv} is empty. Expected columns: variant, users, conversions (plus optional date and "
                 "segment columns).")
    if len(header) == 1 and (";" in header[0] or "\t" in header[0]):
        sys.exit(f"{a.csv} does not look comma-separated. Save it as a comma-separated CSV.")
    cols = {c.strip().lower(): c for c in header}
    for need in ("variant", "users", "conversions"):
        if need not in cols:
            sys.exit(f"Missing required column: {need}. Found: {', '.join(header)}")
    if not rows:
        sys.exit(f"{a.csv} has a header but no data rows.")
    for line, r in enumerate(rows, 2):
        vals = []
        for k in ("users", "conversions"):
            raw = r[cols[k]].strip().replace(",", "")
            try:
                x = float(raw or 0)
            except ValueError:
                sys.exit(f"Data row {line - 1}: {k} is '{r[cols[k]]}', expected a number.")
            if x < 0 or x != x:
                sys.exit(f"Data row {line - 1}: {k} is {raw}; it cannot be negative.")
            r[cols[k]] = raw
            vals.append(x)
        if vals[1] > vals[0]:
            sys.exit(f"Data row {line - 1}: {vals[1]:g} conversions from {vals[0]:g} users. Conversions cannot "
                     "exceed users; this script reads conversion rates, with at most one conversion per user. "
                     "Check that the two columns are not swapped or counting events.")
    has_date = "date" in cols

    # Filters -----------------------------------------------------------------
    filters = []
    for w in a.where:
        if "=" not in w:
            sys.exit(f"--where expects COL=VALUE, got '{w}'")
        k, v = w.split("=", 1)
        if k.strip().lower() not in cols:
            sys.exit(f"--where column '{k}' not in CSV. Columns: {list(rows[0].keys())}")
        col = cols[k.strip().lower()]
        rows = [r for r in rows if r[col].strip().lower() == v.strip().lower()]
        filters.append(f"{k.strip()} = {v.strip()}")
    if (a.date_from or a.date_to) and not has_date:
        sys.exit("--from/--to need a date column")
    if a.date_from:
        rows = [r for r in rows if r[cols["date"]].strip() >= a.date_from]
        filters.append(f"from {a.date_from}")
    if a.date_to:
        rows = [r for r in rows if r[cols["date"]].strip() <= a.date_to]
        filters.append(f"to {a.date_to}")
    if not rows:
        sys.exit("No rows left after filtering.")
    filtered_cols = {cols[w.split('=', 1)[0].strip().lower()] for w in a.where}
    seg_dims = [orig for low, orig in cols.items() if low not in RESERVED and orig not in filtered_cols]

    variants = sorted({r[cols["variant"]].strip() for r in rows})
    if a.control not in variants:
        sys.exit(f"Control '{a.control}' not in variants {variants}. Use --control.")
    others = [v for v in variants if v != a.control]
    if not others:
        sys.exit(f"Only one variant in the data ('{a.control}'). A read-out needs a control and a treatment.")
    if a.treatment and a.treatment not in variants:
        sys.exit(f"Treatment '{a.treatment}' not in variants {variants}.")
    treat = a.treatment or (others[0] if len(others) == 1 else None)
    if treat is None:
        sys.exit(f"Several treatments {others}; choose one with --treatment and run once per treatment "
                 f"(use --alpha {a.alpha / len(others):.4f} to correct for {len(others)} comparisons).")

    def num(r, k):
        return float(r[cols[k]] or 0)

    tot = defaultdict(lambda: [0.0, 0.0])
    daily = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0]))
    seg = {d: defaultdict(lambda: defaultdict(lambda: [0.0, 0.0])) for d in seg_dims}
    seg_daily = {d: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: [0.0, 0.0]))) for d in seg_dims}
    for r in rows:
        v = r[cols["variant"]].strip()
        if v not in (a.control, treat):
            continue
        u, c = num(r, "users"), num(r, "conversions")
        tot[v][0] += u; tot[v][1] += c
        day = r[cols["date"]].strip() if has_date else None
        if has_date:
            daily[day][v][0] += u; daily[day][v][1] += c
        for dim in seg_dims:
            val = r[dim].strip() or "(blank)"
            cell = seg[dim][val][v]
            cell[0] += u; cell[1] += c
            if has_date:
                dc = seg_daily[dim][val][day][v]
                dc[0] += u; dc[1] += c

    n_c, x_c = tot[a.control]
    n_t, x_t = tot[treat]
    problems, blocking, notes = [], [], []

    print(f"# Experiment read-out: {treat} vs {a.control}\n")
    if filters:
        print(f"**Filtered view: {'; '.join(filters)}.** A slice chosen after seeing the data is exploratory. "
              "It can raise a hypothesis for the next test; it cannot confirm a win.\n")

    # 1. Sample ratio mismatch -------------------------------------------------
    sp = srm_p(n_c, n_t, a.expected_split)
    share = n_t / (n_c + n_t) if n_c + n_t else 0
    print("## 1. Is the split healthy? (sample ratio mismatch)\n")
    print(f"- {a.control}: {n_c:,.0f} users | {treat}: {n_t:,.0f} users | "
          f"treatment share {share:.2%} vs expected {a.expected_split:.0%}")
    srm_fail = sp < 0.001
    if srm_fail:
        print(f"- **FAIL** (p = {sp:.2g}). The arms are not the size the randomiser should have produced. "
              "Something is dropping or double-counting users in one arm.")
        problems.append("sample ratio mismatch: no effect estimate can be trusted until it is explained")
        if seg_dims:
            print("\nWhere the imbalance is:\n")
            print("| Dimension | Segment | Control users | Treatment users | Treatment share | Split p |")
            print("|---|---|---|---|---|---|")
            for dim in seg_dims:
                for val, cell in sorted(seg[dim].items(), key=lambda kv: srm_p(kv[1][a.control][0], kv[1][treat][0], a.expected_split)):
                    sc, stn = cell[a.control][0], cell[treat][0]
                    s_ = srm_p(sc, stn, a.expected_split)
                    print(f"| {dim} | {val} | {sc:,.0f} | {stn:,.0f} | {stn / (sc + stn) if sc + stn else 0:.2%} | {s_:.2g} |")
        if not a.force:
            print("\n## Verdict\n")
            print("**INVESTIGATE: SAMPLE RATIO MISMATCH. Nothing else is reported, on purpose.**\n")
            print("Usual causes, in rough order of frequency:")
            print("- The exposure event fires at a different point in the two arms (a redirect, a slower page, "
                  "a crash before logging).")
            print("- Bot or fraud filtering removes more traffic from one arm.")
            print("- Caching or a CDN serves one arm's page to users assigned to the other.")
            print("- Assignment differs for logged-out visitors, or users are re-randomised on login.")
            print("- The experiment was ramped unevenly and the analysis window includes the ramp.")
            print("\nFix the cause and rerun the test. Re-run with --force only to help locate the fault, "
                  "never to report a result.")
            return
    else:
        print(f"- OK (p = {sp:.3f}).")

    # 2. Overall effect --------------------------------------------------------
    r = ztest(n_c, x_c, n_t, x_t)
    print("\n## 2. Overall effect on the primary metric\n")
    if r is None:
        sys.exit("Cannot compute: an arm has zero users.")
    print("| Arm | Users | Conversions | Rate |\n|---|---|---|---|")
    print(f"| {a.control} | {n_c:,.0f} | {x_c:,.0f} | {pct(r['p_c'], False)} |")
    print(f"| {treat} | {n_t:,.0f} | {x_t:,.0f} | {pct(r['p_t'], False)} |")
    print(f"\n- Relative lift: **{pct(r['rel'])}** (95% CI {ci(r)})")
    print(f"- Absolute difference: {r['abs'] * 100:+.3f} pt | p-value: {pf(r['p'])}")
    sig = r["p"] < a.alpha
    reached_frac = None
    if a.planned_n and not filters:
        reached_frac = min(n_c, n_t) / a.planned_n
        print(f"- Planned sample: {a.planned_n:,}/arm. Reached: {reached_frac:.0%}.")
        if reached_frac < 1:
            if r["p"] < 0.001:
                notes.append(f"only {reached_frac:.0%} of the planned sample is in, but p < 0.001 clears the strict "
                             "early-stopping bar (Haybittle-Peto); stopping early is defensible if the split and "
                             "segment checks are clean")
            else:
                blocking.append(f"only {reached_frac:.0%} of the planned sample is in; a p-value below 0.05 now is "
                                "a peek, not a result. Before the planned sample, only p < 0.001 justifies stopping")
        elif reached_frac > 1.15:
            notes.append(f"the test ran to {reached_frac:.0%} of the planned sample. The pre-committed result is "
                         "the one on the day the plan was reached (section 3); judge on that, and treat the extra "
                         "days as confirmation only")
    elif not a.planned_n and not filters:
        blocking.append("no --planned-n given, so there is no pre-committed stopping point to check against")
    if min(x_c, x_t) < 100:
        blocking.append("fewer than 100 conversions in an arm; treat as directional")
    planned_reached = reached_frac is not None and reached_frac >= 1

    # 3. Trajectory ------------------------------------------------------------
    if has_date and len(daily) > 1:
        print("\n## 3. How did the result move over time?\n")
        print("| Day | Date | Cum. users/arm | Cum. lift | Cum. p-value | |")
        print("|---|---|---|---|---|---|")
        cn_c = cx_c = cn_t = cx_t = 0.0
        ps, lifts = [], []
        days = sorted(daily)
        at_plan = None
        step = max(1, len(days) // 21)
        for i, d in enumerate(days, 1):
            cn_c += daily[d][a.control][0]; cx_c += daily[d][a.control][1]
            cn_t += daily[d][treat][0]; cx_t += daily[d][treat][1]
            rr = ztest(cn_c, cx_c, cn_t, cx_t)
            if rr is None:
                continue
            ps.append(rr["p"]); lifts.append(rr["rel"])
            mark = "sig" if rr["p"] < a.alpha else ""
            if a.planned_n and at_plan is None and min(cn_c, cn_t) >= a.planned_n and not filters:
                at_plan = (i, d, rr)
                mark = (mark + " planned sample reached").strip()
            if i % step == 0 or i == len(days) or i <= 3 or "planned" in mark:
                print(f"| {i} | {d} | {min(cn_c, cn_t):,.0f} | {pct(rr['rel'])} | {pf(rr['p'])} | {mark} |")
        crossings = sum(1 for i in range(1, len(ps)) if (ps[i] < a.alpha) != (ps[i - 1] < a.alpha))
        sig_days = sum(1 for p in ps if p < a.alpha)
        neg_days = sum(1 for l in lifts if l is not None and l < 0)
        print(f"\n- Days with cumulative p < {a.alpha}: {sig_days} of {len(ps)}. "
              f"Times the result flipped across the threshold: {crossings}. "
              f"Days the cumulative lift was negative: {neg_days} of {len(ps)}.")
        if at_plan:
            i, d, rr = at_plan
            print(f"- **On the day the planned sample was reached (day {i}, {d}): lift {pct(rr['rel'])} "
                  f"(CI {ci(rr)}), p = {pf(rr['p'])}.** This is the pre-committed result.")
        if len(days) % 7:
            notes.append(f"the data covers {len(days)} days, not a whole number of weeks; weekday mix is uneven")
        if len(days) < 7:
            blocking.append("ran less than one full week")
        if not planned_reached:
            if crossings >= 2:
                blocking.append(f"the p-value crossed {a.alpha} {crossings} times; anyone who stopped on a "
                                "'significant' day would have called it differently depending on the day")
            if sig and sig_days <= max(2, len(ps) // 5):
                blocking.append("significance appeared on only a small share of days; likely noise unless the "
                                "planned sample is reached")
        valid = [l for l in lifts if l is not None]
        if len(valid) >= 6:
            early, late = valid[len(valid) // 3 - 1], valid[-1]
            if early * late > 0 and abs(late) < abs(early) * 0.5 and sig:
                blocking.append(f"the lift shrank from {pct(early)} a third of the way in to {pct(late)} now "
                                "(novelty effect or early noise); extend rather than ship on the early number")
    elif not has_date:
        notes.append("no date column, so movement over time could not be checked")

    # 4. Segments --------------------------------------------------------------
    if seg_dims:
        print("\n## 4. Does any segment behave differently from everyone else?\n")
        n_tests = sum(len(seg[d]) for d in seg_dims)
        adj_alpha = a.alpha / max(1, n_tests)
        print(f"{n_tests} segments examined, so a segment only counts below p = {adj_alpha:.4f} (Bonferroni). "
              "'vs rest' tests whether the segment's lift differs from the lift among the other segments "
              "(leaving out any already flagged as broken), which is what reveals breakage whatever the overall "
              "result. Slices you looked at elsewhere (dashboards, "
              "date ranges) add to the count; be stricter if there were many.\n")
        for dim in seg_dims:
            print(f"**{dim}**\n")
            print("| Segment | Users | Share | Control rate | Treatment rate | Lift | 95% CI | p | vs rest p | Flag |")
            print("|---|---|---|---|---|---|---|---|---|---|")
            def versus(cell, pool):
                """Compare one segment's lift with the lift in `pool` (which excludes the segment)."""
                s_ = ztest(cell[a.control][0], cell[a.control][1], cell[treat][0], cell[treat][1])
                o_ = ztest(*pool)
                if s_ is None or o_ is None:
                    return s_, o_, None, False
                if s_["lrr"] is not None and o_["lrr"] is not None:
                    zh = (s_["lrr"] - o_["lrr"]) / math.sqrt(s_["se"] ** 2 + o_["se"] ** 2)
                    return s_, o_, 2 * (1 - N.cdf(abs(zh))), s_["lrr"] < o_["lrr"]
                if cell[treat][1] == 0 and cell[a.control][1] >= 10:
                    return s_, o_, s_["p"], True  # treatment converts nobody here: the classic hard break
                return s_, o_, None, False

            def minus(pool, cell):
                return [pool[0] - cell[a.control][0], pool[1] - cell[a.control][1],
                        pool[2] - cell[treat][0], pool[3] - cell[treat][1]]

            # Find broken segments one at a time, removing each from the comparison pool, so one defect
            # does not make every healthy segment look like a positive outlier.
            healthy = [n_c, x_c, n_t, x_t]
            broken_vals = []
            while True:
                worst = None
                for val, cell in seg[dim].items():
                    if val in broken_vals:
                        continue
                    _, _, ph, wrs = versus(cell, minus(healthy, cell))
                    if ph is not None and ph < adj_alpha and wrs and (worst is None or ph < worst[0]):
                        worst = (ph, val, cell)
                if worst is None:
                    break
                broken_vals.append(worst[1])
                healthy = minus(healthy, worst[2])

            for val, cell in sorted(seg[dim].items(), key=lambda kv: -(kv[1][a.control][0] + kv[1][treat][0])):
                sc_n, sc_x = cell[a.control]; st_n, st_x = cell[treat]
                users = sc_n + st_n
                flags = []
                broken = val in broken_vals
                rr, rest, p_het, worse = versus(cell, healthy if broken else minus(healthy, cell))
                if rr is None:
                    print(f"| {val} | {users:,.0f} | | | | | | | | missing arm |")
                    problems.append(f"{dim}={val} has users in only one arm")
                    continue
                if srm_p(sc_n, st_n, a.expected_split) < 0.001:
                    flags.append("SRM")
                    problems.append(f"sample ratio mismatch inside {dim}={val}")
                if broken:
                    flags.append("**BROKEN?**")
                    evid = ""
                    if has_date:
                        dd = seg_daily[dim][val]
                        dn = sorted(dd)
                        worse_days = sum(1 for d in dn if dd[d][a.control][0] and dd[d][treat][0] and
                                         dd[d][treat][1] / dd[d][treat][0] < dd[d][a.control][1] / dd[d][a.control][0])
                        cc = [0.0] * 4
                        first = None
                        for i, d in enumerate(dn, 1):
                            cc[0] += dd[d][a.control][0]; cc[1] += dd[d][a.control][1]
                            cc[2] += dd[d][treat][0]; cc[3] += dd[d][treat][1]
                            t_ = ztest(*cc)
                            if first is None and t_ and t_["p"] < 0.001:
                                first = i
                        evid = (f" Treatment was worse than control in this segment on {worse_days} of {len(dn)} days"
                                + (f", and the gap was beyond p < 0.001 by day {first}" if first else "")
                                + ". A defect shows up from day one and every day; a preference drifts.")
                    rest_txt = ""
                    if rest and rest["rel"] is not None:
                        rest_txt = (f" Everyone else combined: {pct(rest['rel'])} (CI {ci(rest)}, "
                                    f"p = {pf(rest['p'])}). That is an estimate of the change without the "
                                    "suspected defect, not a result you can ship on.")
                    problems.append(f"{dim}={val} is at {pct(rr['rel'])} against {pct(rest['rel']) if rest else 'n/a'} "
                                    "for everyone else. A gap that size in one technical segment usually means "
                                    "the treatment is broken there, not that those users dislike it. Reproduce the "
                                    "treatment in that segment before concluding anything." + evid + rest_txt)
                elif p_het is not None and p_het < adj_alpha:
                    flags.append("differs (better)")
                elif rr["p"] < adj_alpha:
                    flags.append("significant, in line with rest")
                elif rr["p"] < a.alpha:
                    flags.append("noise-level")
                print(f"| {val} | {users:,.0f} | {users / (n_c + n_t):.0%} | {pct(rr['p_c'], False)} | "
                      f"{pct(rr['p_t'], False)} | {pct(rr['rel'])} | {ci(rr)} | {pf(rr['p'])} | "
                      f"{'n/a' if p_het is None else pf(p_het)} | {' '.join(flags)} |")
            print()

    # 5. Verdict ---------------------------------------------------------------
    print("## Verdict\n")
    if filters:
        print(f"**EXPLORATORY VIEW ONLY.** In this slice: {pct(r['rel'])} (CI {ci(r)}), p = {pf(r['p'])}. "
              "Run the script without filters for the verdict on the experiment.")
    elif problems:
        print("**INVESTIGATE BEFORE DECIDING.** The data has a structural problem:")
        for p_ in dict.fromkeys(problems):
            print(f"- {p_}")
    elif sig and not blocking:
        print(f"**{'WIN' if r['abs'] > 0 else 'LOSS'}.** {pct(r['rel'])} (CI {ci(r)}), "
              "pre-committed sample reached or strict early bar cleared, no segment out of line.")
    elif sig:
        print(f"**PROVISIONAL {'WIN' if r['abs'] > 0 else 'LOSS'}: do not act on this yet.**")
    else:
        print(f"**NO DETECTABLE EFFECT.** The data supports a lift anywhere from {ci(r)}. If the upper end is "
              "below the lift that would justify the change's cost, call it neutral. Ship a neutral change only "
              "if the lower end is above the largest loss you decided in advance you could accept.")
    if blocking:
        print("\nWhy it is not final:")
        for c_ in blocking:
            print(f"- {c_}")
    if notes:
        print("\nNotes:")
        for c_ in notes:
            print(f"- {c_}")


if __name__ == "__main__":
    main()
