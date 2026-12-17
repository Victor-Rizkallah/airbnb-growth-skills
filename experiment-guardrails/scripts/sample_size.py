#!/usr/bin/env python3
"""Sample size and run-length planner for a conversion-rate A/B test.

Standard library only. Answers the question that has to be settled BEFORE the
test starts: "how many users per arm, and how many full weeks, do we need to
detect the effect we care about?"

Examples
--------
  python sample_size.py --baseline 0.04 --mde-rel 0.05 --daily-users 12000 --start 2027-01-04
  python sample_size.py --baseline 0.04 --mde-abs 0.004 --daily-users 3000 --arms 3
  python sample_size.py --baseline 0.022 --daily-users 1800 --max-weeks 12   # what CAN we detect?

Rates are fractions: 0.04 means 4%.

--daily-users is the number of NEW units entering the experiment per day. A
returning visitor is already in an arm and adds no sample. If you only know
daily visits, pass the share that are first-time with --new-share.
"""
import argparse
import math
from datetime import date, timedelta
from statistics import NormalDist

ND = NormalDist()
Z = ND.inv_cdf


def n_per_arm(p1, p2, alpha, power):
    """Users per arm for a two-sided two-proportion z-test."""
    z_a = Z(1 - alpha / 2)
    z_b = Z(power)
    p_bar = (p1 + p2) / 2
    num = (z_a * math.sqrt(2 * p_bar * (1 - p_bar))
           + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(num / (p2 - p1) ** 2)


def power_at(p1, p2, n, alpha):
    z_a = Z(1 - alpha / 2)
    p_bar = (p1 + p2) / 2
    num = abs(p2 - p1) * math.sqrt(n) - z_a * math.sqrt(2 * p_bar * (1 - p_bar))
    return ND.cdf(num / math.sqrt(p1 * (1 - p1) + p2 * (1 - p2)))


def detectable_rel_lift(p1, n, alpha, power):
    """Smallest relative lift detectable with n users per arm (bisection)."""
    if n < 2:
        return None
    lo, hi = 1e-5, min(5.0, (0.999 - p1) / p1)
    if n_per_arm(p1, p1 * (1 + hi), alpha, power) > n:
        return None
    for _ in range(60):
        mid = (lo + hi) / 2
        if n_per_arm(p1, p1 * (1 + mid), alpha, power) > n:
            lo = mid
        else:
            hi = mid
    return hi


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--baseline", type=float, required=True,
                    help="Control conversion rate on the PRIMARY metric, e.g. 0.04")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--mde-rel", type=float, help="Minimum detectable effect, relative (0.05 = +5%%)")
    g.add_argument("--mde-abs", type=float, help="Minimum detectable effect, absolute (0.004 = +0.4pt)")
    ap.add_argument("--daily-users", type=float, required=True,
                    help="NEW users entering the experiment per day, all arms combined")
    ap.add_argument("--new-share", type=float, default=1.0,
                    help="If --daily-users counts visits, the share that are first-time (default 1.0)")
    ap.add_argument("--arms", type=int, default=2, help="Number of arms including control (default 2)")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.80)
    ap.add_argument("--max-weeks", type=int, default=8,
                    help="Longest run you would tolerate, and the length of the what-can-we-detect table (default 8)")
    ap.add_argument("--start", help="Start date YYYY-MM-DD; prints the stop and read-out dates")
    ap.add_argument("--window-days", type=int, default=0,
                    help="Days allowed between exposure and conversion (e.g. 14 for a 14-day trial). "
                         "The read-out waits this long after enrolment stops")
    a = ap.parse_args()

    if not 0 < a.baseline < 1:
        ap.error("--baseline must be a fraction between 0 and 1 (0.04 for 4%)")
    if not 0 < a.new_share <= 1:
        ap.error("--new-share must be a fraction between 0 and 1")
    if a.daily_users <= 0 or a.arms < 2 or a.max_weeks < 1:
        ap.error("--daily-users must be positive, --arms at least 2, --max-weeks at least 1")
    if a.mde_rel is not None and a.mde_rel == 0 or a.mde_abs is not None and a.mde_abs == 0:
        ap.error("the minimum detectable effect cannot be zero")
    if a.mde_rel is not None and abs(a.mde_rel) >= 5:
        ap.error("--mde-rel is a fraction: 0.05 means +5%")
    if a.start:
        try:
            date.fromisoformat(a.start)
        except ValueError:
            ap.error(f"--start '{a.start}' is not a date in YYYY-MM-DD form")

    alpha = a.alpha
    notes = []
    alpha_txt = f"alpha {a.alpha} (two-sided)"
    if a.arms > 2:
        alpha = a.alpha / (a.arms - 1)  # Bonferroni across treatment-vs-control comparisons
        alpha_txt = f"alpha {alpha:.4f} per comparison (two-sided; {a.alpha} split across {a.arms - 1} treatments)"

    new_daily = a.daily_users * a.new_share
    per_arm_daily = new_daily / a.arms
    print("# Experiment plan\n")
    print(f"- Baseline rate: {a.baseline:.2%}")
    if a.new_share < 1:
        print(f"- Traffic: {a.daily_users:,.0f} visits/day x {a.new_share:.0%} first-time = {new_daily:,.0f} new "
              f"users/day across {a.arms} arms ({per_arm_daily:,.0f}/arm/day)")
    else:
        print(f"- Traffic: {new_daily:,.0f} new users/day across {a.arms} arms ({per_arm_daily:,.0f}/arm/day)")
    print(f"- {alpha_txt}, power {a.power}")

    def table(weeks, p2=None):
        hdr = "| Weeks | Users/arm | Smallest detectable relative lift |"
        sep = "|---|---|---|"
        if p2 is not None:
            hdr += " Power for your target |"
            sep += "---|"
        print(hdr); print(sep)
        for w in range(1, weeks + 1):
            n = int(per_arm_daily * 7 * w)
            d = detectable_rel_lift(a.baseline, n, alpha, a.power)
            row = f"| {w} | {n:,} | {'>500%' if d is None else f'{d:+.1%}'} |"
            if p2 is not None:
                row += f" {power_at(a.baseline, p2, n, alpha):.0%} |"
            print(row)

    if a.mde_rel is None and a.mde_abs is None:
        print(f"\n## What you can detect by run length (up to --max-weeks {a.max_weeks})\n")
        table(a.max_weeks)
        print("\nPick the row whose lift you honestly believe the change could produce. If no row qualifies, "
              "do not run this as an A/B test (see SKILL.md, 'When you lack traffic').")
        if a.new_share == 1.0:
            print("\nNote: this assumes every one of the daily users is new to the experiment. Over a multi-week "
                  "run returning visitors stop adding sample; pass --new-share if --daily-users counts visits.")
        return

    p2 = a.baseline * (1 + a.mde_rel) if a.mde_rel is not None else a.baseline + a.mde_abs
    if not 0 < p2 < 1:
        ap.error("the minimum detectable effect pushes the treatment rate outside (0, 1)")
    n = n_per_arm(a.baseline, p2, alpha, a.power)
    days = math.ceil(n / per_arm_daily)
    weeks = max(1, math.ceil(days / 7))  # whole weeks: weekday and weekend behaviour differ
    run_days = weeks * 7
    n_at_stop = int(per_arm_daily * run_days)
    rel = p2 / a.baseline - 1

    print(f"- Target: {a.baseline:.2%} -> {p2:.2%} ({rel:+.1%} relative, {(p2 - a.baseline) * 100:+.3f} pt absolute)")
    print("\n## Result\n")
    print(f"- **Users per arm needed: {n:,}**  (total {n * a.arms:,})")
    print(f"- Days to reach it: {days}")
    print(f"- **Planned run: {weeks} full week(s) = {run_days} days of enrolment**, reaching about "
          f"{n_at_stop:,} per arm ({power_at(a.baseline, p2, n_at_stop, alpha):.0%} power for the target).")
    print(f"- Expected conversions per arm at stop: about {n_at_stop * a.baseline:,.0f}")
    if a.start:
        s = date.fromisoformat(a.start)
        stop = s + timedelta(days=run_days - 1)
        print(f"- **Enrol {s} to {stop} inclusive.**", end=" ")
        if a.window_days:
            print(f"**Read out on or after {stop + timedelta(days=a.window_days + 1)}**, once the last enrolled "
                  f"user's {a.window_days}-day conversion window has closed.")
        else:
            print(f"**Read out on {stop + timedelta(days=1)}.**")
        if s.weekday() != 0:
            notes.append("the start date is not a Monday; that is fine as long as the run is whole weeks.")
    else:
        extra = f" plus {a.window_days} days for the conversion window" if a.window_days else ""
        print(f"- Stop date: start date + {run_days - 1} days{extra}. Pass --start to print the dates. "
              "Write the stop date down before launch.")

    if weeks > a.max_weeks:
        got = int(per_arm_daily * 7 * a.max_weeks)
        d = detectable_rel_lift(a.baseline, got, alpha, a.power)
        print(f"\n**That is longer than {a.max_weeks} weeks** (the --max-weeks tolerance; default 8). "
              f"In {a.max_weeks} weeks you reach {got:,} per arm: enough to detect "
              f"{'>500%' if d is None else f'{d:+.1%}'} or larger, with only "
              f"{power_at(a.baseline, p2, got, alpha):.0%} power for your {rel:+.1%} target.")
        opts = ["test a bolder change",
                "move the primary metric to an earlier, higher-rate step that you have shown predicts the real outcome",
                "ship behind a flag with a long-running holdout, or use qualitative tests instead"]
        if a.arms > 2:
            opts.insert(2, "drop arms to concentrate traffic")
        print("Options: " + "; ".join(f"({i}) {o}" for i, o in enumerate(opts, 1)) + ".")
    print("\n## Shorter and longer runs\n")
    table(max(weeks, min(a.max_weeks, weeks + 4)), p2)

    if weeks > 6:
        notes.append("runs longer than about six weeks at the visitor level lose accuracy as cookies are cleared "
                     "and people switch devices; prefer logged-in assignment or a larger effect.")
    if days < 7:
        notes.append("the sample fills in under 7 days, but run the full week so every weekday is represented.")
    if n * a.baseline < 100:
        notes.append("fewer than about 100 expected conversions per arm: the normal approximation is shaky. "
                     "Treat the result as directional.")
    if a.new_share == 1.0:
        notes.append("this assumes every one of the daily users is new to the experiment. Returning visitors add "
                     "no sample; if --daily-users counts visits, pass --new-share and the run will lengthen.")
    for n_ in notes:
        print(f"\nNote: {n_}")


if __name__ == "__main__":
    main()
