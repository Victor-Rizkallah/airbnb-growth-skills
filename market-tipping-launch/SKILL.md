---
name: market-tipping-launch
description: Launch a marketplace or local-network product one market at a time and know when each market has tipped, using Airbnb's city playbook (hand-recruit the first supply, then point demand at it, then let reviews accumulate) and its internal "300 listings, 100 reviewed" heuristic. Diagnoses whether each market is supply- or demand-constrained, tells you what to do next in each, and derives your own tipping threshold from your data instead of borrowing Airbnb's. Includes a script. Use this whenever the user is launching or expanding a marketplace, two-sided platform, community, delivery, mobility, services or B2B network; asks about the chicken-and-egg or cold-start problem, liquidity, critical mass, which side to grow first, how many markets to open, city or country expansion, international launch, or responding to a well-funded clone; or mentions Airbnb's city launches or the 300/100 number.
---

# Market tipping launch

A market tips when there is enough reviewed supply that buyers reliably find what they want and come back. Before that point every unit of supply has to be pushed. After it, the market pulls. The job is to get one market over the line before spreading to the next.

## What Airbnb actually did

- **One market first.** After the event launches of 2008, the company concentrated on New York until it worked.
- **Supply first, by hand.** In new and immature markets the first listings came from direct outreach. A regional lead described the approach: local teams chose the mix by neighbourhood, size and price, and after calling and activating about 100 listings in a market, they pointed demand at them to see what converted.
- **The threshold.** Jonathan Golden, an early product lead, wrote that Nathan Blecharczyk had determined that 300 listings, with 100 of them reviewed, was the "magic number" at which growth in a market took off.
- **Diagnosing the constraint.** The company first judged a market supply-constrained when occupancy rose above a threshold, and later used a per-market model. The threshold was never published.
- **Meetups to launch a city.** Chesky has said that to launch a city they would travel there and hold a meetup. The first international host meetup was in Paris in September 2009.
- **International expansion under attack, 2011-12.** A well-funded European clone appeared and hired hundreds of people within weeks. Airbnb declined to buy it. It acquired a small German competitor in mid-2011 to get a Hamburg office and local team, and in January 2012 announced six more offices for the first quarter. By Chesky's own account he ran international himself, hired more than a dozen country managers, and gave each market a launch kit, local press and a large meetup. He has called localisation probably the highest-return thing they did.
- **Where users came from.** Gustaf Alströmer, who led growth, has said word of mouth accounted for well over half of guest acquisition and about 70% of host acquisition.

## What the legend gets wrong

- **300/100 is a heuristic, not a finding.** It is one executive's internal rule of thumb for apartments in a city, relayed second-hand, with no data published. It tells you that a threshold exists and that reviewed supply is what counts. It does not tell you your number.
- **Meetups were not a measurable growth channel.** Lenny Rachitsky, who worked on Airbnb's supply growth, writes that the company never saw measurable impact from them, while still calling them important early on. Their value was community and learning.
- **Supply first is common, not universal.** In Rachitsky's survey of seventeen marketplaces, fourteen concentrated on supply early. Three did not. Diagnose your own constraint.

## The mechanism

- **Liquidity is local.** A host in Lisbon is useless to a traveller going to Oslo. Supply and demand only count where they can meet, so growth has to be judged market by market. For non-geographic products the "market" is whatever boundary makes supply substitutable: a vertical, a language, a job category, a price band.
- **Reviewed supply is what counts.** A listing nobody has transacted with does not convert, so it adds little to liquidity. That is why the heuristic has two numbers.
- **Below the threshold, push. Above it, steer.** Before a market tips, added supply sits idle unless you bring demand to it by hand. After it tips, each new unit gets busier as the market grows, and the work becomes balancing whichever side is short.
- **Spreading early is the usual failure.** Ten markets at a tenth of the threshold have no liquidity anywhere.

## Fit check

| Question | If no |
|---|---|
| Does value depend on supply and demand being in the same market (place, category, language)? | No local tipping point. Treat it as one global market and use other skills. |
| Can you measure supply, reviewed or proven supply, and utilisation per market? | Instrument that first. |
| Can the team concentrate on one or two markets for a quarter? | Then the plan is to make that possible; spreading thin is the problem to solve. |

## What to get from the user

- What a "market" is for this product and which ones are open.
- Per market: active supply, supply with at least one completed and reviewed transaction, and utilisation (share of offered capacity actually used).
- History per market by month, if any exists: reviewed supply and transactions.
- The team available for launch work.
- Whether a competitor is forcing the timetable.

Most requests arrive with only part of this. Do not stall on it: proceed with what you have, state each assumption as you make it, and list them in the output so the user can correct them.

## Procedure

1. **Define the market and the unit.** State what makes two units of supply substitutable for a buyer. If the user's "markets" are too broad (a whole country for a service that only works within a city), say so and redraw them, because every number that follows depends on it.

   If the user gives both a snapshot and a history, check that they agree before using either: the latest history row for each market should match the snapshot, and both should list the same markets. Where they differ, say so, use the more recent, and list the discrepancy under Assumptions.

2. **Find your own threshold if there is history.** With monthly data per market:

   ```
   python scripts/market_tipping.py threshold history.csv
   ```

   It finds the level of reviewed supply that best separates low-productivity market-months from high-productivity ones (productivity being transactions per reviewed unit), then tries to knock the result down four ways: could shuffled data produce it, does each market show the step in its own history, did markets that stayed small change over the same dates, and did every market cross on the same date. It answers one of:

   | Script says | Meaning | What to do |
   |---|---|---|
   | Yes, around N (range) | A step that survives the checks | Use the cautious end of the range as the reviewed target |
   | Probably, unconfirmed | A step, but no small market to compare against | Use it, labelled unconfirmed |
   | Doubtful | The step coincides with a date, so seasonality or a product change may explain it | Do not adopt; find out what happened that month |
   | A difference between markets | Big markets are more productive, but none got more productive by growing | Working target only; size may not be the cause |
   | No clear threshold | Nothing distinguishable from noise | Either nothing has tipped, or the product has no local tipping point. Worth knowing before funding a market-by-market expansion |

   Report the range, not only the point. It comes from a handful of markets and is an observation, not an experiment. `assets/example_history.csv` shows the format.

   With no history, start from 300 active and 100 reviewed as a placeholder, say plainly that it is Airbnb's number for a different product, and plan to replace it as soon as two markets have six months of data.

3. **Read every market's status.**

   ```
   python scripts/market_tipping.py status markets.csv --reviewed-target <R>
   ```

   `assets/example_markets.csv` shows the format. For each market it gives progress to the threshold (the lower of the two ratios), stage (seeding, building, tipped), which side is short, and the next move. It then names where launch effort should go and whether the gate for opening another market is open.

   - Leave `--supply-target` out and the script sets it from the user's own ratio of active to reviewed supply in markets already past the reviewed target, falling back to three times the reviewed target (Airbnb's ratio) when there are none. Pass it only if the user has a reason for a different number.
   - `--util-high` and `--util-low` (0.70 and 0.30) are placeholders. Set them from the user's data: the utilisation above which buyers start failing to find supply (searches with no result, requests declined, waits rising), and the level below which suppliers go quiet or leave.
   - In a market with very little supply, utilisation says nothing about demand, so the script reports supply as the short side there whatever the figure.

4. **Concentrate, and answer the expansion question.** Launch effort (recruiting, demand spend, the team's time) goes to the one or two markets furthest along among those not yet tipped. Name them. Tipped markets get balancing, not a launch team. Everything else is held at maintenance. This is usually the most valuable sentence in the output and the least welcome.

   When the user asks whether to open more markets, apply the gate the script prints: at least one market has tipped; no more than one open market is still below the threshold; a tipped market has held its productivity for a quarter without launch effort; and the launch kit is written. If the gate is closed, say no, say which condition fails, and say what would open it. If growth is flat in tipped markets too, more markets will not fix it: that is a balance or retention problem inside those markets, and the next move column says which side.

5. **Write the plan for the focus market by stage.**

   | Stage | Goal | What to do |
   |---|---|---|
   | Seeding | First ~100 good units | Decide the supply mix first (location, type, price band) from what demand will want. Recruit each unit by direct, individual outreach; see `platform-piggyback` for where suppliers already are and its outreach rules. Raise quality by hand (`supply-quality-concierge`). Do not spend on demand yet. |
   | Building | Turn supply into reviewed supply | Point demand at the market: local press (`story-ladder-pr`), a dated spike (`demand-spike-launch`), targeted paid acquisition. Route early demand towards units with no reviews. Watch which part of the mix fills and recruit more of that. |
   | Tipped | Balance | Read utilisation. If high, grow supply, mainly through supplier referrals (`referral-loop-engineer`), which Rachitsky rates as Airbnb's most efficient supply lever. If low, shift spend to demand. Move the launch team on. |

6. **Assemble the launch kit for the next market.** So the second market takes less effort than the first, write down: the target supply mix and how it was chosen; the outreach scripts that worked; quality standards and the upgrade procedure; localisation checklist (language, currency, payment methods, local trust signals, legal requirements for suppliers); the local press plan; week-by-week targets up to the threshold; and who owns the market. Chesky's account credits a kit like this, plus a country manager per market, for the speed of the 2012 expansion.

7. **Choose the next market.** Rank candidates by: demand already leaking in (searches, signups or requests from that market with no supply to serve them), similarity to a tipped market, travel or trade links to tipped markets (their users become its first demand), ease of reaching supply, and regulatory risk. Demand leakage is the strongest signal because it is already your customers asking.

8. **If a funded competitor is forcing the pace,** say what Airbnb's response consisted of and what it cost: a local team in place fast (they bought one), country managers with real authority, a kit, and the founder's own time. Acquisitions of local players are only worth it if their supply moves over; Golden's stated aim was for 60 to 80% of acquired supply to migrate. Speed bought with a thin presence in many markets is the failure this skill exists to prevent.

9. **Set the weekly scoreboard per market:** active supply, reviewed supply, utilisation, transactions per reviewed unit, new supply by source, time from new unit to first transaction. Review weekly; rerun `status` monthly.

## Output

```
# Market tipping plan: <product>
## Verdict            which market to concentrate on, how far it is from tipping, what constrains it
## Assumptions        everything assumed for lack of data, so it can be corrected
## Market definition  the unit, the boundary, why
## Threshold          from data (script output) or placeholder, stated as such
## Status             script table for all markets
## Concentration call which markets get effort, which are paused, why
## Focus-market plan  stage, target supply mix, actions with owners and weekly targets
## Launch kit         contents, drafted as far as possible
## Next market        ranked candidates with the evidence
## Scoreboard         metrics, cadence
```

## Guardrails

- Do not present 300/100 as a rule. Always label it as Airbnb's unpublished heuristic for a different product.
- Supplier recruiting follows the outreach rules in `platform-piggyback`. No scraped lists, no bulk messages, no personas.
- Check local regulation for the supply side before recruiting in a new market. Short-term rental regulation later constrained Airbnb in several major cities.
- Seeded or subsidised supply must be real and available. Listings that cannot actually be booked poison the first buyers' experience and the reviews that follow.

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `platform-piggyback`: find the larger venue where these users already gather and build a user-initiated, terms-compliant bridge to it; contact suppliers one at a time through channels they published for business, never in bulk.
- `supply-quality-concierge`: find the visible quality attribute that separates the best units from the worst, fix it by hand for a small group, and compare against untouched matched twins before scaling.
- `story-ladder-pr`: attach to a story already being covered, pitch the writers who covered it, smallest outlets first, and use each piece as proof for the next tier.
- `demand-spike-launch`: launch on a known date when demand will exceed what incumbents can serve, with supply recruited first and a plan for the week after.
- `referral-loop-engineer`: two-sided reward paid on a qualifying action, asked for at moments of satisfaction, with the funnel instrumented and incrementality measured by holdout.

## Sources

- Lenny Rachitsky's essay on growing marketplace supply (on Andrew Chen's site), quoting Jonathan Golden on 300/100 and on migrating acquired supply: https://andrewchen.com/grow-marketplace-supply/
- Jonathan Golden, "Lessons learned scaling Airbnb 100x": https://medium.com/@jgolden/lessons-learned-scaling-airbnb-100x-b862364fb3a7
- Lenny Rachitsky, how marketplaces solved the chicken-and-egg problem: https://www.lennysnewsletter.com/p/how-to-kickstart-and-scale-a-marketplace-business---part-2-cracking-the-chicken
- Lenny Rachitsky, how to know whether you are supply- or demand-constrained: https://www.lennysnewsletter.com/p/how-to-know-if-youre-supply-or-demand
- Lenny Rachitsky, 28 ways to grow supply (ratings of Airbnb's levers; meetups): https://www.lennysnewsletter.com/p/28-ways-to-grow-supply-in-a-marketplace
- Brian Chesky on the 2011-12 international expansion: https://sequoiacap.com/podcast/crucible-moments-airbnb
- The January 2012 office announcement: https://techcrunch.com/2012/01/26/airbnb-5-million-nights-booked-opening-6-new-international-offices-in-q1-2012
