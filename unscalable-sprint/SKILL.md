---
name: unscalable-sprint
description: Plan and run a 30-day "do things that don't scale" sprint, the method Paul Graham gave Airbnb in 2009. Finds where existing users are densest, designs a hands-on service that earns time inside their real workflow, turns what is observed into product changes, and tracks one weekly number. Use this whenever a product has some users but flat growth, when the user says they don't know why people churn or don't convert, asks how to get from 10 to 100 users, asks about user interviews or customer development, wants to do concierge or white-glove onboarding, or mentions "do things that don't scale". Prefer it over generic user-research advice whenever there are real users to go and sit with.
---

# Unscalable sprint

Go to where your users are concentrated, do part of their job for them by hand, and write down everything they do that your product does not expect.

## What Airbnb actually did

- January 2009, Y Combinator. Paul Graham asked where their users were. The answer was New York. They were at YC in Mountain View. He told them to go, and to win users one at a time while they were small enough to meet them all.
- For the rest of the batch they attended the Tuesday YC dinner, flew to New York on Wednesday, and repeated it weekly.
- They knocked on hosts' doors. The offer to photograph the listing was the way in. Chesky later said they needed an excuse to get into the home.
- What they saw changed the product: richer host profiles, the review system, customer support, and the move from airbeds in a shared room to whole homes after a touring musician listed his entire apartment. One host handed over a binder of notes, which Chesky has described as becoming the roadmap.
- The goal was "ramen profitability", $4,000 a month, taped to the bathroom mirror. Weekly fees in the first three weeks of February 2009 went $460, $897, $1,428. Graham later estimated that about 30 days of this in-person work decided whether the company survived.

## What the legend gets wrong

The phrase is usually quoted as permission for scrappy tactics in general. The specific instruction was narrower and more useful: **go where your users are densest and be physically present in their use of the product.** The photography fixed a real problem (see `supply-quality-concierge`), and by Chesky's account it was also the excuse that got them through the door. The larger value was the hour of observation it bought.

## The mechanism

- **Density.** Thirty users in one city or one profession teach more than thirty scattered ones, because their problems repeat and they know each other.
- **The excuse.** People will not give you an hour to "learn about their needs". They will give you an hour if you arrive to do something they value. The service is the price of admission.
- **Observation over interview.** Users cannot tell you what they work around; they stopped noticing. You have to watch.
- **Manual first.** Do the task by hand until the steps stop changing. Then build it. The thing you would have built in week one is wrong in ways you can only see in week three.
- **One number, weekly.** A sprint without a scoreboard turns into pleasant conversations.

## Fit check

| Question | If no |
|---|---|
| Do you have at least a handful of real users or paying customers? | Use `demand-spike-launch` or `platform-piggyback` to get them first. |
| Is growth flat or slow, and you cannot say exactly why? | If you know why, fix that instead. |
| Can the team reach a cluster of users in person or on live video within a week? | Pick a different cluster. |
| Will whoever decides the roadmap attend the sessions personally? | Second-hand notes lose most of the value. Airbnb sent its founders. |

## What to get from the user

- A list of users or customers with whatever is known about each: location, segment, plan, activity, revenue. A CSV export is ideal.
- The one weekly number that defines survival or success right now.
- Who can spend time with users, and how many hours a week. A solo founder can run this: plan for five to eight sessions a week, record each one with permission instead of bringing a note-taker, and write the log within the hour.

Most requests arrive with only part of this. Do not stall on it: proceed with what you have, state each assumption as you make it, and list them in the output so the user can correct them.

## Procedure

1. **Find the densest cluster.** Group the user list by geography and by segment (industry, role, use case, acquisition source). For each group compute count, share of total activity or revenue, and activity per user. If you have the CSV and can run code, compute it; otherwise reason from what the user tells you. Choose the cluster that is both dense and engaged, and name it specifically ("design agencies of 5 to 20 people in Berlin", not "SMBs"). Airbnb's was hosts in New York.

   **When most users have lapsed**, there are two groups and they answer different questions. The few who stayed show what the product is for; the many who left show where it breaks. See the active ones first (all of them, if there are fewer than ten) and write down what they have in common: that description is the cluster. Then go to lapsed users who match it, most recent first, because they still remember what happened. Lapsed users who do not match the description mostly tell you the product was not for them, which is worth one or two sessions and no more.

2. **Design the excuse.** Propose three hands-on services the team could offer that cluster for free. Score each from 1 to 5, where 5 is always the favourable end:
   - value to the user in their own terms (5 = they would say yes within a minute);
   - access gained (5 = delivering it requires seeing their real setup, real data, real workflow);
   - cheapness to deliver (5 = under an hour per user; 1 = more than a day).

   Drop any option scoring below 3 on value, since nobody will accept it. Among the rest take the highest access, and use cheapness to break ties. A good excuse is specific and finite: photograph your listing, migrate your data, set up your first workflow, audit your account, rebuild your page. For software sold to teams: configure it against their real system while they watch, move them over from the tool they use now, write the integration for their stack, or review what it caught last month with them. For a lapsed user the excuse is finishing what they started: "you got as far as X; give me 30 minutes and I will set the rest up with you". A bad excuse is "a quick chat".

3. **Write the invitation.** Draft a short personal message per user from a named person on the team. These are existing users, so reference what they have actually done in the product. State the offer, the time it takes, and two concrete slots. Draft them for the user to send; do not send on their behalf without being asked. With no user list, write one message for each group (active, lapsed), mark the three things to personalise (what they did, when, what they were trying to set up), and include one fully worked example so the pattern is clear.

4. **Prepare the session.** Give whoever runs it `references/session-guide.md`. Its core instruction: deliver the service, and while doing so watch for the moments listed there. Ask the money question (why they use the product at all, in terms of their own income, time or status); this is how Airbnb learned that many hosts needed the money to make rent, which changed how they understood their own supply side.

5. **Log each session the same day.** One entry per session in the format in the guide: what they were trying to do, where they hesitated, what they did outside the product (spreadsheet, notes, a competitor, a phone call), what they asked for, what they said about money, what you did for them by hand.

6. **Synthesise after every five sessions.** Paste the logs in and sort every observation into three piles:
   - **Do by hand now**: seen once or twice, cheap to do manually for every user in the cluster this week.
   - **Build**: the same workaround or request seen in three or more sessions, and the manual version has been done enough times that its steps have stopped changing.
   - **Park**: one-off, or contradicts the direction.

   For each "build" item write the manual procedure as it is actually performed. That is the specification. Rank by how directly it moves the weekly number.

7. **Keep the scoreboard.** Each week record the one number, sessions held, and changes shipped. If the user has not named a number, use the count of users who did the product's core action in the last seven days.
   - **Baseline of about 50 or more:** track week-over-week growth. Graham's published benchmark for a startup in this phase is 5 to 7% a week as good and 10% as exceptional. If two consecutive weeks miss with ten or more sessions done, the cluster or the product is wrong, and the logs should say which.
   - **Baseline under about 50:** percentages are noise (7% of six users is less than half a user). Set an absolute target for day 30 instead, such as doubling, count weekly, and judge at the end. With numbers this small, also track a leading count you control: sessions held and manual set-ups completed.

8. **Decide what happens on day 30.** Three exits: the number is compounding and one or two manual services have become product (move to the next cluster and repeat); the number is flat but the logs point clearly at a different user or problem (re-aim); neither (the honest conversation about whether there is a business here).

## Where an AI assistant changes the economics

Much of what did not scale in 2009 is cheap now. When the manual service is rewriting, configuring, migrating, analysing or drafting, do it for each user in the cluster yourself and hand the results to the team to deliver. That frees the humans for the part that cannot be delegated, which is being in the room.

## Output

```
# Unscalable sprint plan: <product>
## Verdict           the cluster, the excuse and the number, in three sentences
## Assumptions        everything assumed for lack of data, so it can be corrected
## Cluster           the named group, the numbers behind the choice, runner-up
## The excuse        three options scored, the pick, what delivering it involves
## Invitations       drafted message for each of the first ten users
## Session guide     adapted checklist for this product
## Calendar          week by week: who is seen, what is delivered, when synthesis happens, what ships
## Scoreboard        the one number, baseline, and the target (weekly rate, or absolute for a small baseline)
## Day-30 exits      what each outcome would look like for this company
```

After sessions begin, the output is the synthesis: the three piles, the specification for each "build" item, and the updated scoreboard.

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `demand-spike-launch`: launch on a known date when demand will exceed what incumbents can serve, with supply recruited first and a plan for the week after.
- `platform-piggyback`: find the larger venue where these users already gather and build a user-initiated, terms-compliant bridge to it; contact suppliers one at a time through channels they published for business, never in bulk.
- `supply-quality-concierge`: find the visible quality attribute that separates the best units from the worst, fix it by hand for a small group, and compare against untouched matched twins before scaling.

## Sources

- Paul Graham, "Do Things that Don't Scale": https://www.paulgraham.com/ds.html
- Paul Graham on Airbnb's February 2009 numbers: https://paulgraham.com/airbnbs.html
- Brian Chesky's account of the New York visits (Masters of Scale transcript): https://tim.blog/2018/07/13/the-tim-ferriss-show-transcripts-reid-hoffman-brian-chesky-how-to-scale-to-100m-users/
- Weekly growth benchmark, Paul Graham, "Startup = Growth": https://paulgraham.com/growth.html
