---
name: airbnb-growth-playbook
description: Diagnose which growth constraint a product has and choose the right play from the Airbnb early-growth skill set (platform-piggyback, supply-quality-concierge, unscalable-sprint, demand-spike-launch, story-ladder-pr, referral-loop-engineer, experiment-guardrails, trust-stack-audit, eleven-star-journey, market-tipping-launch). Use this first whenever the user asks an open growth question such as "how do we grow", "growth is flat", "what should the growth team work on next", "which growth hacks should we try", "what would Airbnb do", or describes a growth problem and it is not yet obvious which single skill applies.
---

# Airbnb growth playbook: pick the play

Ten plays, each rebuilt from what Airbnb did between 2007 and 2014 and checked against primary sources. This skill chooses one. Running several at once is the usual mistake; Airbnb ran them roughly in sequence, each when its precondition was met.

## Diagnose first

Get answers to these, from the user or from their data. Ask only what you cannot infer, and at most once: if the answers are not available, choose on what you have, say which assumption the choice rests on, and name the answer that would change it.

1. How many active users or customers are there, and is the number growing week over week?
2. Is the product one-sided or two-sided, and if two-sided which side is short?
3. Where in the funnel is the biggest drop: reaching people, signup, first use, a commitment step, repeat use, or recommendation?
4. Do users recommend it unprompted today?
5. What can the team actually do this month: write code, spend time with users, spend money?

## Choose

| What you find | Play | Why this one |
|---|---|---|
| Almost no users; the target users gather on a larger platform | `platform-piggyback` | Borrow an audience that already exists |
| Almost no users; a dated shortage is coming that incumbents cannot serve | `demand-spike-launch` | Buyers try unproven options when the default is sold out |
| Something real to show, and a news story it belongs in | `story-ladder-pr` | Proof and a first burst; not a growth loop |
| Some users, flat growth, and nobody can say exactly why | `unscalable-sprint` | You need to watch, not guess |
| Traffic is fine; conversion differs widely between listings, profiles or pages that users create | `supply-quality-concierge` | Quality of user-made content is the cap |
| Users stall at a step where they must commit money, data, access or safety | `trust-stack-audit` | A specific fear is unanswered at that moment |
| Two-sided or local product spread across markets, none clearly working | `market-tipping-launch` | Liquidity is local; concentrate until one tips |
| Product works, people are satisfied, nobody talks about it | `eleven-star-journey` | Meeting expectations earns silence |
| People already recommend it; the referral feature is weak or absent | `referral-loop-engineer` | Remove friction from behaviour that already exists |
| The team is shipping changes and arguing about whether they worked | `experiment-guardrails` | Stop shipping false wins and missing real ones |

If two rows fit, take the one higher in the table. The plays near the top create the conditions the lower ones need: a referral programme with nothing worth recommending, or an A/B test with no traffic, wastes a quarter.

## The order Airbnb ran them in

Useful as a sanity check on sequencing, not as a rule.

| Period | What they did | Play |
|---|---|---|
| 2007-08 | Launched at a sold-out conference, SXSW, then the Denver convention; got press by joining the housing-shortage story; sold cereal to survive | `demand-spike-launch`, `story-ladder-pr` |
| Early 2009 | Went to New York weekly, met hosts, photographed listings by hand; revenue doubled from $200 to $400 a week | `unscalable-sprint`, `supply-quality-concierge` |
| 2010 | One-click cross-posting to Craigslist; photography pilot with freelancers | `platform-piggyback`, `supply-quality-concierge` at scale |
| 2011-12 | Host Guarantee after a public incident; social connections; city-by-city and international expansion with a launch kit | `trust-stack-audit`, `market-tipping-launch` |
| 2012 | Storyboarded the whole guest and host journey; found the offline trip neglected | `eleven-star-journey` |
| 2013-14 | Verified ID; rebuilt referrals with metrics defined first; published how their experiments went wrong; simultaneous reviews | `referral-loop-engineer`, `experiment-guardrails`, `trust-stack-audit` |

## How to proceed

1. State the diagnosis in two or three sentences, with the evidence.
2. Name the one play and the reason the runner-up lost.
3. Load that skill and run its fit check. If the fit check fails, come back here and take the next row.
4. Tell the user what the play will not do. Each skill has a section on what the legend gets wrong; use it to set expectations before work starts.

If the other skills are not installed, say which one is needed and give the user the diagnosis and the first three steps from memory of this table, clearly marked as a summary.
