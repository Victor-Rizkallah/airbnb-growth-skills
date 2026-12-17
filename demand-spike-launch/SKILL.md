---
name: demand-spike-launch
description: Launch (or enter a new market) on a date when demand will exceed what incumbents can serve, the pattern behind Airbnb's 2007 design-conference, SXSW and 2008 Democratic National Convention launches. Finds and scores candidate spikes, sizes the gap, builds a supply-first countdown plan, and plans for the traffic collapse afterwards. Use this whenever the user is planning a launch, a relaunch, a new city or vertical, asks when or where to launch, wants a launch that generates press, mentions conferences, events, seasonal peaks, deadlines or a competitor's outage or price rise, or brings up the Airbnb DNC story. Also use it to sanity-check an event-based launch idea someone already has.
---

# Demand-spike launch

Pick a moment when the existing options run out, have supply ready, and be the answer to a shortage people are already talking about.

## What Airbnb actually did

Four attempts, with very different results:

| When | Spike | What happened |
|---|---|---|
| Oct 2007 | Design conference in San Francisco; hotels sold out | Three guests on air mattresses at $80 a night. The idea. |
| Mar 2008 | SXSW, Austin | Two bookings, one of them Chesky's own. Paying the host in cash was awkward, which led to on-site payments. |
| Aug 2008 | Democratic National Convention, Denver: about 80,000 visitors, roughly 27,000 hotel rooms | Relaunched Aug 11. About 800 listings signed up and 80 bookings made. National TV coverage. |
| Jan 2009 | Obama inauguration, Washington | A housing guide with 200+ listings. No verified booking figure. |

After Denver the traffic collapsed within about a week. By the founders' account the Republican convention that followed produced roughly one booking. Gebbia describes what came next as the "trough of sorrow" (Paul Graham's phrase for the slump after a launch). The inauguration in January 2009 was the last event launch; from then on the company concentrated on New York.

## What the legend gets wrong

- **The spike did not create the business.** It created 80 bookings, a press record and proof that strangers would do this. Retention came later, from the unglamorous work in New York.
- **Not every event is a spike.** SXSW had the right crowd and almost no result. Denver worked because of arithmetic: three visitors for every hotel room, on fixed dates, with journalists already writing about the shortage.

## The mechanism

A spike qualifies only when all four hold:

1. **Known date.** You can plan backwards from it.
2. **Demand exceeds incumbent capacity.** Not "lots of people", but more people than the existing options can physically serve. This is what removes the buyer's default choice and makes them willing to try something unproven.
3. **A concentrated audience that talks.** Attendees, journalists and locals are all discussing the same problem that week.
4. **Supply you can stand up in time.** Chesky's rule from Denver: win supply first, then aim press at demand.

"Event" is only the most obvious kind. The same four conditions describe tax and filing deadlines, enrolment windows, seasonal peaks, regulatory changes with a compliance date, a competitor shutting down a product, and platform migrations with a cut-off. For these, "capacity" is what the existing options can serve on acceptable terms before the date: accountants with free hours before the deadline, customers a vendor's migration team can move before the cut-off. A competitor's price rise only counts when it comes with a date and leaves a countable group with nowhere to go at the old price.

## Fit check

| Question | If no |
|---|---|
| Can the product be tried once, with value delivered inside the spike window? | Spikes suit transactional and quick-to-value products. Long-onboarding products need a different launch. |
| Can you name at least one spike where incumbents will be visibly oversubscribed? | Without a gap you are one more option on a busy day. |
| Do you have a plan for what the user does with you the week after? | You will repeat Airbnb's trough. Build that plan first (step 6). |
| If you already have supply, is there a spike that supply can serve where it is? | A spike elsewhere means recruiting from zero. If supply sits idle in a market you are already in, read `market-tipping-launch` first: a spike is one way to bring demand to it, and only spikes near that supply are candidates. |

## What to get from the user

- The product, the unit of supply or capacity, how fast more can be added, and where existing supply is.
- Target user and geography or vertical.
- Launch window they are considering and the team available.
- Any spikes they already have in mind.

Most requests arrive with only part of this. Do not stall on it: proceed with what you have, state each assumption as you make it, and list them in the output so the user can correct them.

## Procedure

1. **Build the candidate list.** Aim for eight to fifteen spikes in the next twelve months across all the types above, not only conferences. If you can search the web, find dates and attendance from organisers and local tourism or industry bodies, and cite each. For each, record the date, expected demand in units your product serves, and incumbent capacity in the same units. For a spike that recurs (home fixtures, monthly deadlines), enter one row dated at the next occurrence you could be ready for and rate `repeatable` high; the recurrence is the point, since it gives repeat use that a one-off cannot.

2. **Size the gap from sources, not from enthusiasm.** Both numbers must be in the same unit, the one your product serves (people needing a bed, cars needing a space), not visitors on one side and rooms on the other.
   - Demand: attendance, times the share who need what you offer, converted to units (people per room, people per car).
   - Capacity: start from a published total (tourism-board room counts, operator and council space counts, licensed providers, appointment slots). Subtract what is normally taken on an ordinary day, since only the spare part is available to the spike. Add the substitutes people will accept within the distance or delay they tolerate. Give a low and a high figure and enter the high one, because the script's verdict should survive your being wrong in the unhelpful direction.
   - Cite the source for each number. Where you had to estimate, show the arithmetic and mark it. A spike with demand below capacity is not a spike.

3. **Score.** Put the list in a CSV like `assets/example_spikes.csv` and run:

   ```
   python scripts/spike_score.py spikes.csv --today <YYYY-MM-DD> --supply-target <units you plan to fill>
   ```

   - Pressure (demand over capacity) gates everything. Below 1.25x a row is not scored, however attractive the crowd, because an estimating error could erase the gap. Pressure counts up to 2x; beyond that, extra shortage adds nothing.
   - Audience fit, amplification, supply reachability and repeatability are ratings from 1 to 5, where 5 is always the favourable end. Rate them yourself and justify each in a sentence.
   - `--min-lead-days` defaults to 42, which leaves three weeks to recruit supply before the proof and press phases of the countdown. Use 21 only when the supply already exists.
   - With `--supply-target`, spikes with fewer than ten times that many unserved units are marked too small.
   - The **capacity margin** column says how wrong the capacity estimate can be before the gap disappears. Capacity is usually the weakest number; when the margin on the pick is small, verifying it comes before anything else.

   The ranking is an input, not a ruling. When the top rows are within a few points the script says so, and the choice turns on what it cannot see: which the team can staff, which comes first, which recurs. Override it when you have a reason and state the reason.

4. **Set a supply target you can fill completely.** Unserved demand is the ceiling, not the goal. Airbnb took 80 bookings in a city with about 80,000 visitors and 27,000 hotel rooms, and that was enough. A small launch that sells out is a story; a large one that sits empty is not. State the target and how each unit will be recruited by hand.

5. **Plan backwards.** Produce a dated plan with an owner for each line:

   | Phase | When | What |
   |---|---|---|
   | Supply | From now to T-4 weeks | Hand-recruit supply to target. Do not announce anything publicly until supply exists. |
   | Capture | Ready by T-4 weeks | Spike-specific landing page, tracking, and the step that turns a one-time user into an account you can reach again. It has to exist before the first transaction and the first article. |
   | Proof | T-4 to T-3 weeks | First real transactions, even with friendly users, so there is something true to show. |
   | Story | T-3 weeks to T-0 | Pitch the shortage story bottom-up (see the `story-ladder-pr` skill). |
   | Operate | T-0 | Someone watches every transaction. Fix by hand what breaks. Note every failure. |
   | Keep | T+1 to T+14 days | Step 6. |

6. **Plan the trough before launch.** Answer in writing: what does a spike user do with the product next month when there is no shortage? Options: a home market where usage is habitual (Airbnb chose New York), the next spike for the same crowd, or a steady-state use the spike revealed. Define the follow-up sequence, and put a number on the two metrics that say the spike left something behind: the share of spike users who transact again within 30 days, and the share of recruited supply still active at 30 days. Airbnb's own result after Denver was close to zero on both, which is the outcome this step exists to avoid. A recurring spike makes this far easier than a one-off, because the reason to come back is already on the calendar.

7. **Set the decision rule.** Before launch, write down what result makes this a playbook to repeat and what result means stop. SXSW 2008 gave Airbnb two bookings and one product insight. That was worth one attempt, not a strategy.

## Output

```
# Demand-spike launch plan: <product>
## Verdict           the chosen spike, the gap in numbers, why now; if you overrode the script's ranking, why
## Candidates        scored table (script output) with sources for demand and capacity
## Supply target     number, why it is fillable, recruiting method
## Countdown         dated table with owners
## Trough plan       where spike users go next, 30-day retention metric
## Decision rule     repeat / stop thresholds, written before launch
## Assumptions       every estimated number, flagged
```

## Guardrails

- Do not present an estimated demand or capacity figure as a fact. Show the arithmetic.
- No fabricated scarcity. The shortage has to be real and checkable, because the press plan depends on journalists verifying it.
- Check local rules for the supply you are recruiting (licensing, short-term letting, professional regulation) before recruiting it.

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `story-ladder-pr`: attach to a story already being covered, pitch the writers who covered it, smallest outlets first, and use each piece as proof for the next tier.
- `unscalable-sprint`: go to the densest cluster of users, offer a hands-on service that gets you into their real workflow, watch what they work around, and build only what repeats.
- `market-tipping-launch`: judge liquidity market by market, concentrate on one until reviewed supply crosses the tipping threshold, then balance whichever side is short.

## Sources

- Airbnb's official timeline (IDSA 2007, SXSW 2008, DNC relaunch, 80 bookings): https://news.airbnb.com/wp-content/uploads/sites/4/2018/08/The-Airbnb-Story-Timeline-EN-GLOBAL.pdf
- Brian Chesky, Startup School 2010 (supply first, then press; the Denver sequence): https://jacquesmattheij.com/startup-school-2010/brian-chesky/
- Joe Gebbia on SXSW, the Republican convention and the trough: https://zurb.com/soapbox/joe-gebbia-s-soapbox
- DNC attendance and hotel capacity: https://www.huffpost.com/entry/airbnb-democratic-national-convention-2008_n_1858754
