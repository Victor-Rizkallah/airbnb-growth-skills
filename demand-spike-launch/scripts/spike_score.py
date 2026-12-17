#!/usr/bin/env python3
"""Rank demand spikes by how badly the existing options will fail to serve them.

Standard library only (Python 3.8+). The Airbnb pattern was not "launch at
events". It was "launch where demand will exceed incumbent capacity on a known
date, in front of an audience that talks". This script scores candidate spikes
on those terms and shows how much the answer depends on your capacity estimate,
which is usually the shakiest number in the table.

Input CSV, one row per spike:
    name               label (event, deadline, season, shutdown ...)
    date               YYYY-MM-DD when demand peaks. For a recurring spike, the
                       next occurrence you could be ready for
    demand_units       units of demand in the window, in units your product
                       serves (visitors needing beds, filers needing an
                       accountant, cars needing a space ...)
    incumbent_capacity units the existing options can serve in the same window.
                       Use your HIGH estimate: it is the cautious one
    audience_fit       1-5, 5 = the crowd is exactly your ideal early user
    amplification      1-5, 5 = dense with press, creators or tightly connected
                       peers who will talk about the shortage
    supply_reachable   1-5, 5 = you can certainly stand up enough supply by then
    repeatable         1-5, optional (default 3): 1 = one-off, 3 = a few like it
                       each year, 5 = monthly or more often

Usage:
    python spike_score.py spikes.csv --today 2026-03-01
    python spike_score.py spikes.csv --today 2026-03-01 --supply-target 150

Score = pressure^0.30 x fit^0.25 x reach^0.20 x amplification^0.15 x
repeatable^0.10, scaled to 100, times a size factor between 0.7 and 1.0 that
favours larger gaps. Pressure is demand / capacity and counts from the minimum
(--min-pressure) up to 2x; beyond 2x extra shortage adds nothing.
"""
import argparse
import csv
import math
import sys
from datetime import date

REQUIRED = ["name", "date", "demand_units", "incumbent_capacity", "audience_fit", "amplification", "supply_reachable"]


def parse_date(v, what):
    try:
        return date.fromisoformat(v.strip())
    except ValueError:
        sys.exit(f"{what}: '{v}' is not a date in YYYY-MM-DD form.")


def number(row, key, line, default=None):
    v = (row.get(key) or "").strip()
    if not v:
        if default is None:
            sys.exit(f"Line {line}: {key} is blank.")
        return default
    try:
        x = float(v.replace(",", ""))
    except ValueError:
        sys.exit(f"Line {line}: {key} is '{v}', expected a number.")
    if math.isnan(x) or math.isinf(x) or x < 0:
        sys.exit(f"Line {line}: {key} is {v}; it cannot be negative.")
    return x


def rating(row, key, line, default=None):
    x = number(row, key, line, default)
    if not 1 <= x <= 5:
        sys.exit(f"Line {line}: {key} is {x:g}; ratings run from 1 to 5, where 5 is best.")
    return x


def score_row(pressure, fit, amp, reach, rep, size, min_pressure):
    p = 1 + 4 * (min(pressure, 2.0) - min_pressure) / (2.0 - min_pressure) if pressure >= min_pressure else 0
    if p <= 0:
        return 0.0
    blend = (p ** 0.30) * (fit ** 0.25) * (reach ** 0.20) * (amp ** 0.15) * (rep ** 0.10)
    return blend / 5.0 * 100 * (0.7 + 0.3 * size)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--today", help="YYYY-MM-DD (default: system date)")
    ap.add_argument("--min-lead-days", type=int, default=42,
                    help="Shortest runway that leaves time to recruit supply before the proof and press phases "
                         "(default 42). Use 21 only if supply is already in hand")
    ap.add_argument("--min-pressure", type=float, default=1.25,
                    help="Smallest demand/capacity ratio that counts as a real gap (default 1.25). Below it, an "
                         "error in your estimates could erase the gap")
    ap.add_argument("--supply-target", type=float, default=None,
                    help="Units you intend to supply and fill. Spikes with fewer than 10x this many unserved "
                         "units are marked too small, since you will only ever capture a small share")
    a = ap.parse_args()
    today = parse_date(a.today, "--today") if a.today else date.today()
    if not 1 <= a.min_pressure < 2:
        sys.exit("--min-pressure must be at least 1 and below 2.")

    try:
        f = open(a.csv, newline="", encoding="utf-8-sig")
    except OSError as e:
        sys.exit(f"Cannot read {a.csv}: {e.strerror or e}")
    with f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            sys.exit(f"{a.csv} is empty. Expected a header row with: {', '.join(REQUIRED)}")
        cols = [(c or "").strip().lower() for c in reader.fieldnames]
        missing = [c for c in REQUIRED if c not in cols]
        if missing and len(cols) == 1 and (";" in cols[0] or "\t" in cols[0]):
            sys.exit(f"{a.csv} does not look comma-separated. Save it as a comma-separated CSV.")
        if missing:
            sys.exit(f"{a.csv} is missing column(s): {', '.join(missing)}. Found: {', '.join(cols)}")
        rows = []
        for line, r in enumerate(reader, 2):
            if None in r:
                sys.exit(f"Line {line} has more cells than the header. If a name contains a comma, put the name "
                         "in double quotes.")
            row = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items()}
            if any(row.values()):
                rows.append((line, row))
    if not rows:
        sys.exit(f"{a.csv} has a header but no data rows.")

    parsed = []
    for line, r in rows:
        demand = number(r, "demand_units", line)
        cap = number(r, "incumbent_capacity", line)
        if cap <= 0:
            sys.exit(f"Line {line}: incumbent_capacity is 0. If nothing serves this demand today there is no "
                     "default choice being taken away, which is what makes a spike work. Enter the capacity of "
                     "the nearest substitute people use now.")
        parsed.append(dict(
            name=(r.get("name") or f"line {line}").replace("|", "/"), d=parse_date(r["date"], f"Line {line}, date"),
            demand=demand, cap=cap, fit=rating(r, "audience_fit", line), amp=rating(r, "amplification", line),
            reach=rating(r, "supply_reachable", line), rep=rating(r, "repeatable", line, 3.0)))

    biggest = max(max(0.0, p["demand"] - p["cap"]) for p in parsed)
    for p in parsed:
        p["over"] = max(0.0, p["demand"] - p["cap"])
        p["pressure"] = p["demand"] / p["cap"]
        p["lead"] = (p["d"] - today).days
        p["size"] = math.log10(p["over"] + 1) / math.log10(biggest + 1) if biggest > 0 else 0.0
        if p["lead"] < 0:
            p["status"] = "passed"
        elif p["pressure"] <= 1:
            p["status"] = "no gap"
        elif p["pressure"] < a.min_pressure:
            p["status"] = "thin gap"
        elif a.supply_target and p["over"] < 10 * a.supply_target:
            p["status"] = "too small"
        elif p["lead"] < a.min_lead_days:
            p["status"] = "too soon"
        else:
            p["status"] = "go"
        p["score"] = (score_row(p["pressure"], p["fit"], p["amp"], p["reach"], p["rep"], p["size"], a.min_pressure)
                      if p["status"] == "go" else None)
        # How much higher could true capacity be before this stops being a gap worth launching into?
        p["margin"] = p["pressure"] / a.min_pressure - 1

    order = {"go": 0, "too soon": 1, "too small": 2, "thin gap": 3, "no gap": 4, "passed": 5}
    parsed.sort(key=lambda p: (order[p["status"]], -(p["score"] or 0), p["d"]))

    print(f"# Demand-spike ranking (as of {today})\n")
    print("| Rank | Spike | Date | Lead (days) | Demand | Capacity | Pressure | Unserved | Capacity margin | "
          "Fit | Amp | Reach | Repeat | Score | Status |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for n, p in enumerate(parsed, 1):
        sc = f"{p['score']:.0f}" if p["score"] is not None else "-"
        mg = f"+{p['margin']:.0%}" if p["margin"] > 0 else "none"
        print(f"| {n} | {p['name']} | {p['d']} | {p['lead']} | {p['demand']:,.0f} | {p['cap']:,.0f} | "
              f"{p['pressure']:.2f}x | {p['over']:,.0f} | {mg} | {p['fit']:.0f} | {p['amp']:.0f} | "
              f"{p['reach']:.0f} | {p['rep']:.0f} | {sc} | {p['status']} |")

    print("\n## Reading the table\n")
    print(f"- **Pressure** is demand / incumbent capacity. Under {a.min_pressure:.2f}x the row is not scored: "
          "at or below 1.00x there is no gap, and just above it an estimating error could erase one.")
    print("- **Capacity margin** is how much higher the true capacity could be before the gap stops counting. "
          "Capacity is usually the least certain figure here, so a small margin means verify before committing.")
    print("- **Unserved** is the ceiling for the launch, not the target. Airbnb took 80 bookings in a city with "
          "about 80,000 visitors and 27,000 hotel rooms, and it was enough for national news. Set a supply "
          "target you can recruit and fill completely.")
    print(f"- **too soon**: a real gap but under {a.min_lead_days} days of runway. Keep it only if supply is "
          "already in hand; otherwise plan for its next occurrence.")
    if a.supply_target:
        print(f"- **too small**: fewer than {10 * a.supply_target:,.0f} unserved units, ten times your supply "
              "target. You will reach only a small share of the people caught short.")
    print("- Only rows with status **go** are scored. Ratings are yours; the score is no better than they are.")

    go = [p for p in parsed if p["status"] == "go"]
    if not go:
        print("\n**No spike qualifies.** Widen the list (deadlines, seasonal peaks, shutdowns and cut-off dates "
              "count as spikes too), check whether a 'too soon' row recurs, or use a different launch motion.")
        return
    best = go[0]
    close = [p for p in go[1:] if best["score"] - p["score"] <= 5]
    print(f"\n## Pick\n")
    print(f"**{best['name']}** ({best['d']}, {best['lead']} days out): {best['pressure']:.2f}x oversubscribed, "
          f"about {best['over']:,.0f} units unserved, score {best['score']:.0f}.")
    if best["margin"] < 0.25:
        print(f"- **Fragile.** If true capacity is more than {best['margin']:.0%} above your estimate, this is no "
              "longer a gap worth launching into. Verify the capacity figure before committing.")
    else:
        print(f"- Holds unless true capacity is more than {best['margin']:.0%} above your estimate.")
    if close:
        names = ", ".join(f"{p['name']} ({p['d']}, score {p['score']:.0f})" for p in close)
        print(f"- **Within 5 points: {names}.** A gap that small is inside the error of the ratings. Choose "
              "between them on what the score cannot see: which you can staff, and which comes first.")
        earlier = [p for p in close if p["d"] < best["d"]]
        if earlier:
            e = min(earlier, key=lambda p: p["d"])
            print(f"- {e['name']} comes {(best['d'] - e['d']).days} days earlier. Running it first gives a "
                  "rehearsal and an earlier answer.")
    others = [p for p in go[1:] if p not in close]
    if others:
        nxt = others[0]
        gap = (nxt["d"] - best["d"]).days
        if gap < 0:
            print(f"- Next best: {nxt['name']} ({nxt['d']}, score {nxt['score']:.0f}), {-gap} days before the "
                  "pick. Use it as the rehearsal.")
        elif gap > 0:
            print(f"- Next best: {nxt['name']} ({nxt['d']}, score {nxt['score']:.0f}), {gap} days after the "
                  "pick. Use it as the second run of the same playbook.")
        else:
            print(f"- Next best: {nxt['name']} (same date, score {nxt['score']:.0f}).")


if __name__ == "__main__":
    main()
