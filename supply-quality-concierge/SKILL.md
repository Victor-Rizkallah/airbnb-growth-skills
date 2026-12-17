---
name: supply-quality-concierge
description: Find the one quality attribute that is capping conversion on user- or supplier-created content, fix it by hand for a small matched cohort, prove the lift honestly, and plan how to scale the fix. This is the method behind Airbnb's professional photography programme. Use it whenever conversion is flat despite healthy traffic, when listings, profiles, product pages, store fronts, job posts, templates or onboarding setups vary widely in quality, when the user asks "why do some listings convert and others don't", wants to audit listing or profile quality, is considering a done-for-you or white-glove service, or mentions the Airbnb photography story.
---

# Supply-quality concierge

When the thing buyers judge is made by your users, your conversion rate is capped by how good they are at making it. They are usually bad at it for reasons you can fix more cheaply than they can.

## What Airbnb actually did

- Early 2009, during Y Combinator: revenue had been flat at about $200 a week for months. Joe Gebbia noticed the roughly 40 New York listings shared one trait: poor photos.
- Paul Graham pushed the non-scalable fix. The founders rented a camera, flew to New York, and photographed the listings themselves over several weekends.
- Weekly revenue went from $200 to $400, the first improvement in over eight months.
- It became a programme: a pilot with about 20 freelance photographers in 2010, announced publicly in October 2011, by which time it had 1,000+ freelancers and 13,000 properties shot across 383 cities. Free to hosts on request. Photographers were reportedly paid around $40 to $60 a shoot. Photographed listings carried a verified mark.

## What the legend gets wrong

- **"2.5x more bookings" is not a causal number.** Airbnb never published how it was derived. Hosts chose whether to ask for a shoot, so the photographed group selected itself, and the hosts who opt in are the motivated ones. An independent Carnegie Mellon study in Management Science, which adjusted for which hosts took part, estimated about 9% higher occupancy from verified photos, mostly explained by image quality itself rather than the badge. The lift is real and far smaller than the marketing.
- **The famous doubling was about 40 listings and $200.** It showed direction, not magnitude.

Both points shape this skill: do the fix by hand first, and measure it against untouched twins so you do not fool yourself the way the 2.5x figure fools readers.

## The mechanism

1. Buyers decide on a small number of visible attributes.
2. Suppliers underinvest in them because they lack skill, equipment, time, or the knowledge that it matters.
3. You have what they lack: data on what converts, and scale economics on fixing it.
4. So you fix it for them. First by hand, to learn what "good" is. Then with paid specialists. Then with tooling and defaults.

It transfers to anything where users create what other users evaluate: listings, seller pages, freelancer profiles, job posts, course pages, app-store entries, public templates, and B2B setups where a customer's poor configuration makes your product look bad.

## Fit check

| Question | If no |
|---|---|
| Is the evaluated content made by users or suppliers, not by you? | Nothing to concierge. Fix your own pages. |
| Does quality vary a lot between units with similar traffic? | Quality is not the constraint. Look at price, supply mix or demand. |
| Can you observe a per-unit outcome (views to contact, to booking, to purchase)? | You cannot prove a lift. Instrument first. |
| Is there at least one attribute suppliers cannot easily fix themselves? | Still do the fix by hand for a small cohort, to prove the lift and learn what good looks like. Then skip paid specialists and go straight to guiding suppliers to do it themselves (rung 3). |

## What to get from the user

- A sample of units with per-unit performance: a CSV export, a list of URLs, or screenshots. Thirty units is workable; a hundred is better.
- What one conversion is worth to the business in contribution margin.
- Whether a unit keeps trading (a listing booked week after week) or converts once and is gone (a used item, a job post). It changes how the pilot is measured.
- Who could do the upgrade work (the team, freelancers, you).

If they have no per-unit data, do the qualitative audit in step 2 on whatever they can show and be explicit that the ranking is a hypothesis.

Most requests arrive with only part of this. Do not stall on it: proceed with what you have, state each assumption as you make it, and list them in the output so the user can correct them.

## Procedure

1. **Find the gap with data.** If you have a CSV of units with an outcome column and attribute columns, run:

   ```
   python scripts/concierge_pilot.py gap units.csv --metric <outcome_column> --id <id_column>
   ```

   It compares the best and worst units on every numeric attribute and ranks the gaps. The outcome can be a rate, a count or a yes/no written as 1/0; add `--lower-is-better` for outcomes like days to sell. `assets/example_units.csv` shows the expected shape. Attributes that move together (photo count and photo quality, say) are flagged, because they may be one cause counted twice. If attributes are not yet columns (photo quality, clarity of title), score them yourself in step 2 and add them as columns first.

2. **Audit a sample by eye.** Open ten of the best and ten of the worst units. If all you have is an export, ask for links or screenshots of those twenty; a spreadsheet cannot show what a buyer sees, and until you have looked, the attribute you pick is a hypothesis from the columns alone. For each, score 1 to 5 (5 is best) on the rubric in `references/audit-rubric.md` (first-impression image, coverage, clarity of the offer, completeness, trust signals, price legibility). You are looking for the attribute where the best and worst differ most *and* which a buyer sees in the first three seconds. Quote or describe specific examples; a table of scores without examples is not convincing to the team that has to act on it.

3. **Choose one attribute.** It must pass three tests: large gap, buyers visibly judge on it, suppliers cannot easily fix it alone. State what "fixed" looks like in one sentence concrete enough to hand to a freelancer.

4. **Design the pilot as matched pairs.** Pick 20 to 40 below-median units. Pair each with an untouched unit of similar category, price, location and prior performance. Upgrade one of each pair; leave the twin alone. Choose which twin gets the upgrade by coin flip, not by which supplier is keener, because keenness is the confound behind the 2.5x figure.
   - **Units that keep trading:** the metric over equal windows before and after (two to four weeks each).
   - **Units that convert once:** there is no before. Pair units as they are listed, upgrade one of each pair at listing, and measure a fixed-window outcome for both (sold within 30 days, yes or no; or days to sell).
   - **Twins must be similar but not rivals.** If the two units in a pair compete for the same buyer, the upgraded one takes the sale from its twin and the comparison counts that gain twice. Pair across neighbouring sub-markets where you can, and keep an eye on units outside the pilot as a second reference.
   - **Set the minimum lift worth acting on before starting:** the cost of upgrading one unit, divided by the margin on one conversion times the number of periods you are willing to wait (one, for units that convert once). A measured lift below that is a no, however significant.

5. **Do the upgrade by hand.** This is where an assistant can do real work rather than advise: rewrite titles and descriptions, produce a shot list and re-order existing images, restructure the page, draft the message asking the supplier's permission. Keep a log of minutes spent and what was changed per unit; that log becomes the specification and the cost model for scaling.

6. **Read it out honestly.** Put results in a CSV (`pair_id, group, before, after`) and run:

   ```
   python scripts/concierge_pilot.py readout pilot.csv --cost-per-unit <cost> --margin-per-metric-unit <margin> --horizon-periods 12
   ```

   For units that convert once the columns are `pair_id, group, outcome` instead; `assets/example_pilot.csv` shows the before-and-after form. The script reports the net effect against the twins, an interval, a permutation p-value that is valid at small sample sizes, how far the plain before/after number would have misled, and whether the upgrade pays at its cost. Its verdict is one of: works and pays, works but does not pay at this cost, promising but unproven, no lift shown, made things worse, or too small to read. Report the interval, not just the point estimate.

7. **Climb the scale ladder one rung at a time.** Only move up when the rung below has a proven lift and a known unit cost.

   | Rung | Who does the work | Move up when |
   |---|---|---|
   | 1. Founders or team by hand | You | Lift is proven and the steps are written down |
   | 2. Paid specialists, free to supplier | Freelancers to your spec, with QA | Unit cost is stable and payback is under your threshold |
   | 3. Guided self-serve | Supplier, with in-product guidance and examples | Specialists' output can be described as rules |
   | 4. Defaults and automation | The product | Rules are reliable enough to apply without review |
   | 5. Quality mark | The product | You can verify the standard, so buyers can trust the badge |

   Airbnb's programme sat at rung 2 for years and added rung 5. Rungs 3 and 4 are far cheaper today than they were then; propose them early but do not skip rung 1, because that is where you learn what good looks like.

## Output

```
# Supply-quality concierge: <product>
## Verdict            the attribute, the evidence, and the size of the prize (units below the median x expected lift x margin, shown as arithmetic)
## Assumptions        everything assumed for lack of data, so it can be corrected
## Gap analysis       script table and/or audit table, with three specific examples
## Definition of fixed  one sentence + before/after example you produced
## Pilot design       pairs, assignment method, metric, windows, minimum lift worth acting on
## Upgrade kit        the rewritten units, shot lists or templates for the first five; if the units cannot be seen, the specification and one worked example
## Read-out           (after the pilot) script output + plain-English interpretation
## Scale plan         current rung, next rung, unit cost, payback
```

## Guardrails

- Changing a supplier's content needs their consent; draft the ask.
- Upgrades must stay truthful. Better photos of the real thing, clearer words about the real offer. Anything that makes the unit look better than it is converts once and then generates refunds and bad reviews.
- Do not report a before/after number without the control comparison. If the user insists on a headline figure, give the difference-in-differences one.

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `experiment-guardrails`: fix sample size and stop date in advance (two-sided two-proportion test, 5% significance, 80% power, whole weeks), check the split is the size it should be, and look for a broken segment before calling a result.
- `platform-piggyback`: find the larger venue where these users already gather and build a user-initiated, terms-compliant bridge to it; contact suppliers one at a time through channels they published for business, never in bulk.

## Sources

- Joe Gebbia on the photography trip and the $200 to $400 result: https://review.firstround.com/How-design-thinking-transformed-Airbnb-from-failing-startup-to-billion-dollar-business
- Paul Graham on the same period: https://paulgraham.com/airbnbs.html
- Programme scale at the 2011 launch: https://thenextweb.com/news/airbnb-launches-its-photography-program-with-13000-verified-properties
- Independent estimate of the effect (Zhang, Lee, Singh, Srinivasan, Management Science): https://doi.org/10.1287/mnsc.2021.4175
