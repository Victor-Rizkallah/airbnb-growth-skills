---
name: experiment-guardrails
description: Plan and read A/B tests without fooling yourself, using the specific failure modes Airbnb's data science team documented in 2014, namely stopping when the p-value first dips, declaring a redesign neutral when it was broken in one browser, slicing until something is significant, and biased assignment that only an A/A test reveals. Includes a sample-size and run-length planner and a results reader that checks sample-ratio mismatch, peeking and broken segments. Use this whenever the user wants to design, size, run, review or interpret an A/B test, split test or experiment, asks "is this significant", "can we call it", "how long should we run it", shares experiment results or a dashboard export, has a test that looks flat or suspiciously good, or wants to set up experimentation practice for a growth team.
---

# Experiment guardrails

Most wrong experiment calls come from four mistakes. Airbnb published real examples of each. This skill plans a test so those mistakes cannot happen and reads a result so they get caught.

## What Airbnb actually did

From "Experiments at Airbnb" (Jan Overgoor, 2014) and the companion post on their reporting framework:

- **One primary metric, at the end of the funnel.** They judged search experiments on conversion from search to booking, not clicks or contacts. Their reasons: the flow has several steps and several paths, people browse logged out and switch devices, and a booking can take days to confirm. An intermediate metric can rise while bookings do not.
- **The peeking example.** They raised the maximum on the search price filter from $300 to $1,000. On day 7 the test showed a 4% lift with p = 0.05. Left to run, the effect faded to nothing. Anyone who stopped on day 7 would have shipped a false win.
- **Run length is decided first.** Choose the smallest effect worth detecting, compute how long that takes at your traffic, and commit. They also plotted effect and p-value over time to see whether the result had settled.
- **The broken-segment example.** A full redesign of the search page came out neutral. Breaking the result down by browser showed one thing: in older Internet Explorer a click action was broken. After the fix, Internet Explorer showed the same lift of over 2% as the other browsers. "Neutral" had been a positive change plus a bug.
- **The warning attached to it.** Slice a neutral test enough ways and something will look significant by chance. Across 100 country cuts expect about five false positives.
- **A/A tests found a real bug.** Evenly split dummy experiments looked fine. Dummy experiments split 75/25 showed a strong bias against the treatment, which exposed a fault in how logged-out visitors were assigned.
- **Exposure is logged when the treatment is served.** Their framework recorded a user as exposed only at the point the treatment actually rendered, so users who never reached the changed page did not dilute the comparison.

## What the legend gets wrong

The Internet Explorer bug belongs to the search redesign, and the day-7 false positive belongs to the price filter. Retellings routinely merge them. They teach opposite lessons: one says do not trust an early win, the other says do not trust a flat result until you have looked for breakage.

The famous "star to heart lifted engagement 30%" claim, by contrast, has no defined metric and no described test behind it. Treat single-number design anecdotes as hypotheses.

## The four mistakes

| Mistake | How it shows up | Guardrail |
|---|---|---|
| Peeking | "It hit significance, ship it" before the planned date | Fix sample and stop date in advance; before then only p < 0.001 justifies calling a result |
| Hidden breakage | One platform, browser, app version or locale sharply worse than the rest, whatever the overall number says | Pre-declared technical segments, checked early for defects and again at read-out |
| Slicing for wins | "It worked for returning mobile users in Germany" | Correct for the number of slices examined; a slice found afterwards is a hypothesis for the next test |
| Broken assignment | Arms are not the size they should be, or A/A tests show differences | Sample-ratio check before reading any result; A/A tests at the split you actually use |

Two different early looks, which people confuse: looking at the **primary metric** early to call a winner is peeking and needs p < 0.001. Looking at **technical segments** early to find a defect is quality control, should happen on day 2 and day 7, and a segment that is sharply worse from the first day is a reason to pause, fix and restart, not a result.

## What to get from the user

For planning: the change, the primary metric and its current rate, new users per day entering the experiment, the smallest lift that would change a decision, and how long a user takes to convert.

For reading: an export of results. Best is one row per date, per segment, per variant with users and conversions. Totals per variant also work, with fewer checks possible. Also the planned sample, if there was one.

Most requests arrive with only part of this. Do not stall on it: proceed with what you have, state each assumption as you make it, and list them in the output so the user can correct them.

## Planning a test

1. **Write the hypothesis and the primary metric.** One metric: the outcome the business is paid on, or the closest measurable step to it. If the proposed primary is a proxy (clicks, signups, trial starts, add-to-cart), say what it stands in for and make the real outcome a guardrail, since a rise in the proxy that does not carry through is the commonest false win. If the change alters price, the primary must be revenue per visitor, not conversion; see `references/special-cases.md`. Name two or three guardrail metrics that must not get worse (revenue per user, cancellations, support contacts, page speed).

2. **Define the unit and the exposure point.** Randomise by user where users log in, by device or visitor where they do not, and by page or market for SEO and marketplace-wide changes. Log exposure at the moment the treatment is actually served.

3. **Size it.**

   ```
   python scripts/sample_size.py --baseline 0.04 --mde-rel 0.05 --daily-users 12000 --start 2027-01-04 --window-days 7
   ```

   - `--daily-users` is **new** users entering per day. Returning visitors are already assigned and add nothing. If the user gives page visits, pass `--new-share` with the first-time share, or the run length will be understated; over a multi-week run this is the largest source of error.
   - `--window-days` is the time allowed from exposure to conversion. The read-out waits that long after enrolment stops.
   - Runs are rounded up to whole weeks so each weekday is equally represented.
   - `--max-weeks` (default 8) is the longest run treated as tolerable, and the length of the detectable-lift table.

   The output includes a table of what each run length can detect and the power it gives for the target. If the run is too long, show the user that table instead of quietly shortening it. Leave out the effect size to get the table alone:

   ```
   python scripts/sample_size.py --baseline 0.04 --daily-users 3000 --max-weeks 12
   ```

   If no detectable effect is plausible for this change, say so (see "When you lack traffic").

4. **Write the plan.** The plan template below is the pre-registration; there is no separate document. Fill every heading and date it before launch. It includes the decision rule: what result ships, what kills, what extends, and the largest loss the team would accept in exchange for shipping a neutral change (the non-inferiority margin), decided now rather than after seeing the data.

5. **Run an A/A first if the assignment path is new.** Same split ratio as the real test. Read it with the script below; it should show no sample-ratio mismatch and no effect.

## Reading a result

Run:

```
python scripts/analyze_experiment.py results.csv --control control --planned-n 154000
```

`assets/example_results.csv` shows the format. The script works through the checks in dependency order; the written read-out leads with the verdict and then gives the evidence in the same order.

1. **Is the split healthy?** If the sample-ratio check fails the script stops there, shows where the imbalance sits, and lists the usual causes. The read-out is then exactly that: the mismatch, where it is, what to check, and "fix and rerun". Do not report an effect.
2. **The overall effect, as an interval.** Lead with the confidence interval. The interval is what the data supports; the point estimate is its middle.
3. **Movement over time.** With a date column: the cumulative lift and p-value by day, how often it crossed the threshold, and **the result on the day the planned sample was reached**. If the test ran on past its planned sample, that day's result is the pre-committed one; later days are confirmation.
4. **Segments.** Each segment's lift with an interval, and a test of whether it differs from the other segments. A technical segment that is markedly worse than the rest is flagged as possibly broken, with how many days it was worse and how early the gap appeared; a defect shows from day one, a preference drifts. The script also gives the effect among everyone else, as an estimate of the change without the suspected defect. That estimate is not a result to ship on.
5. **The verdict.** One of: win, loss, no detectable effect, provisional, or investigate.

**Checking a specific claim.** When someone says "it was up on Chrome last week", test exactly that with `--where browser=chrome --from <date>`. The script labels a filtered view exploratory. Report the interval and say that a slice chosen after seeing the data cannot confirm a win.

**When a segment is flagged as broken.** If you can open the product, reproduce the treatment in that segment and report what you find. If you cannot, say so, and tell the user what to check: load the treatment in that browser, version or locale, look for script errors and for controls that do not respond, and compare error and latency logs between arms for that segment.

**When the recommendation is "fix and rerun".** Size the rerun on the effect seen among the unaffected segments, not on the original target, and show how long that takes. If it is too long to be practical, say so: the honest options are to ship the fixed version as "no worse" under the non-inferiority margin, or to drop it.

Then add what the script cannot know: whether the guardrail metrics held, whether the effect justifies the cost of maintaining the change, and whether there is a qualitative reason to ship a neutral result. Airbnb shipped the neutral price-filter change because some users clearly wanted it and nothing got worse. Shipping a neutral change is legitimate when the interval's lower end is above the loss you said in advance you could accept. Calling it a win is not.

## When you lack traffic

Most early-stage products cannot detect a 5% lift in any reasonable time. Say this plainly instead of running an underpowered test and reading tea leaves.

- Test bigger changes. A test sized for a 30% lift needs a small fraction of the traffic a 5% test does.
- Watch ten users with each version instead.
- Ship behind a flag with a small long-running holdout, and compare after months.
- Use before and after only with a matched control group.

## Output

For a plan (this is the pre-registration):

```
# Experiment plan: <name>
## Assumptions
## Hypothesis
## Primary metric and guardrails
## Unit, split, exposure point
## Sample and run length     script output; enrolment dates; read-out date
## Breakage checks           technical segments, checked on day 2, day 7 and at read-out
## Decision rule             ships / kills / extends; non-inferiority margin for a neutral ship
```

For a read-out:

```
# Experiment read-out: <name>
## Verdict                   one line, then one line on what would change it
## Assumptions
## Split health
## Effect                    interval first; result on the day the planned sample was reached
## Movement over time
## Segments                  anything out of line, and what inspection found or what to inspect
## Claims checked            any specific claim the user raised, tested directly
## Guardrails and cost
## Recommendation            ship / kill / extend / fix and rerun (with the rerun sized)
```

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `unscalable-sprint`: when traffic is too low to test, sit with a handful of real users using each version and watch what they do.
- `supply-quality-concierge`: for a hand-made change to a small number of listings or accounts, compare each against a matched untouched twin over the same weeks.

## Sources

- Airbnb Engineering, "Experiments at Airbnb": https://medium.com/airbnb-engineering/experiments-at-airbnb-e2db3abf39e7
- Airbnb Engineering, "Experiment Reporting Framework": https://medium.com/airbnb-engineering/experiment-reporting-framework-4e3fcd29e6c0
- Airbnb Engineering, "Experimentation & Measurement for Search Engine Optimization": https://medium.com/airbnb-engineering/experimentation-measurement-for-search-engine-optimization-b64136629760
- The star-to-heart claim as originally told: https://review.firstround.com/how-design-thinking-transformed-airbnb-from-failing-startup-to-billion-dollar-business/
