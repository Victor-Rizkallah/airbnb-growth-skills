---
name: referral-loop-engineer
description: Design, instrument, model and optimise a referral programme the way Airbnb's growth team rebuilt theirs in 2014 (Referrals 2.0). Covers the funnel metrics, good/better/best forecasts set before build, the event taxonomy, entry-point placement, invite and landing-page anatomy, attribution that survives an app install, reward sizing against real unit economics, incrementality and fraud. Includes a calculator script. Use this whenever the user wants to add, fix, audit or scale a referral, invite, refer-a-friend, give-get or ambassador programme, asks about K-factor or viral coefficient, word-of-mouth growth, reward amounts, why nobody uses their referral feature, or mentions Airbnb's or Dropbox's referral programme.
---

# Referral loop engineer

A referral programme is a funnel with a cost. Most fail because nobody defined the steps, nobody can find the feature, and nobody checked whether the referred customers would have come anyway.

## What Airbnb actually did

- **Version 1 (2011)** existed but was neglected: hard to find on the web and absent from mobile.
- **Referrals 2.0 launched in January 2014** on web, iOS and Android simultaneously, for both sending and accepting invites. Roughly five people for three months.
- **Reward:** $25 of travel credit to both sender and recipient, paid when the invited friend completed a first trip.
- **Metrics came first.** Before writing code the team defined five funnel metrics and wrote good, better and best forecasts for each, using other companies' published referral numbers as reference points:
  1. Monthly active users sending invites
  2. Invitees per inviter
  3. Conversion rate to new user
  4. Conversion rate to new guest
  5. Conversion rate to new host
- **Instrumentation came with the launch.** A taxonomy of more than twenty events, from invite-page impression to referred booking, logged identically on all three platforms, with dashboards live on day one.
- **Entry points were placed at moments of satisfaction:** just after booking and just after leaving a positive review. Performance was segmented by entry point. A large homepage banner did not work for them.
- **Each lever was mapped to a metric:** address-book import to raise invitees per inviter, discoverability to raise the share of users inviting, reminders about unused credit to raise conversion to guest.
- **Invites were personal.** Referral codes and links were tied to the referrer; the invite and landing page showed the referrer's name and photo.
- **Attribution survived the app install.** A click on an invite link was matched to the first app open afterwards so the friend saw a personalised first screen. A manual referral-code field was the fallback.
- **The framing test.** In emails asking existing users to refer, "invite friends and earn $25" (self-interested) was tested against "share $25 with a friend" (altruistic). The altruistic framing won globally. No magnitude was published.

## What the legend gets wrong

- **"300% increase in bookings."** The engineering post says the new referral programme produced over 300% more signups and bookings per day *than the old referral programme*. It is not a company-wide lift.
- **"25% of growth."** The post says bookings rose by over 25% *in some markets*.
- **"$25 / $75."** The $75 was version 1's reward when a referred friend hosted. The 2.0 post describes $25 each way.
- **Nobody published an incrementality figure.** How many referred users would have joined anyway decides whether a programme makes money, and it is missing from every case study, including this one. There is no benchmark to borrow. Measure your own.

## The mechanism

Word of mouth was already Airbnb's largest source of users. The programme did not create the behaviour; it removed friction from a recommendation people were already making and gave it a reason to happen today. That is the test for whether a referral programme will work at all: are people already recommending the product without being asked?

## Fit check

| Question | If no |
|---|---|
| Do existing users already recommend the product unprompted (people finding a buried invite page, "a friend told me" in signup surveys, direct and branded traffic)? | A reward will not manufacture word of mouth. Fix the product first. |
| Is there a qualifying action that proves a real new customer (first purchase, first paid month, first completed job)? | Without one you will pay for fake signups. |
| Does lifetime margin per customer leave room for a reward? | Run the calculator; if the ceiling is tiny, use non-cash rewards or status. |
| Can you attribute a new customer to the inviter across devices and through an app install? | Solve attribution first, or the programme under-reports and under-pays. |

## What to get from the user

- Current state: no programme, a neglected one, or a live one with numbers.
- Funnel numbers: active users, share who send, invites per sender, and either the invite-to-customer rate or the click, signup and purchase rates.
- Contribution margin on a first order and over a customer's life; blended paid CAC.
- Business model (one-off purchases, subscription, marketplace) and the markets served.
- Platforms, and whether you are working in their codebase or writing a specification.

Most requests arrive with only part of this. Do not stall on it: proceed with what you have, state each assumption as you make it, and list them in the output so the user can correct them. In particular, do not invent a click/signup/purchase split to fill a gap; use the overall invite-to-customer rate and say the middle is unmeasured.

## Procedure

1. **Check the precondition.** Look for evidence of organic recommendation before designing anything. If there is none, say so and stop here.

2. **Define the funnel and write forecasts before building.** A one-sided product has four metrics: share of active users sending, invites per sender, invite to signup, and signup to first qualifying action. A two-sided product adds a fifth, conversion to the second side, which is what Airbnb's "new host" metric was. Write good, better and best values for each.

   There are no trustworthy public benchmarks, so anchor each forecast to something the user already measures and say which:
   - share of actives sending: the share who use any other optional feature placed at the same moment (leaving a review, sharing, rating);
   - invites per sender: what senders do today, and what the channel mix implies (a link pasted to a group chat is one share action reaching several people);
   - invite to click: click rate on the user's own lifecycle emails to engaged users;
   - click to signup: conversion of their best existing landing page;
   - signup to qualifying action: conversion of organic signups, or of any existing friend-link signups.

   Where no anchor exists, give a range and label it a guess. A forecast with a stated basis, even a weak one, is what makes the launch dashboard readable.

3. **Model it.** One run covers the current state and all forecasts:

   ```
   python scripts/referral_model.py --active-users 40000 --sender-rate 0.015 --invites-per-sender 3 \
       --invite-to-customer 0.05 \
       --referrer-reward 20 --referee-reward 20 \
       --first-order-margin 29 --ltv-margin 160 --paid-cac 70 \
       --incrementality 0.7 --fraud-rate 0.03 --currency EUR \
       --scenario "good,0.03,3.5,0.055" --scenario "better,0.05,4,0.06" --scenario "best,0.08,4.5,0.065"
   ```

   The numbers above are placeholders showing the format; replace every one. Rates are fractions. Use `--click-rate --signup-rate --purchase-rate` instead of `--invite-to-customer` when the middle of the funnel is known. Other flags: `--referrer-redemption` (share of referrer credit that is a real cost; keep at 1.0 for subscriptions, where credit is spent on something they would have bought anyway), `--paid-incrementality`, `--lifetime-cycles`, `--target-ratio`.

   Read the output in this order:
   - **Cost per incremental customer**, against the dashboard figure. The gap is what fraud and cannibalisation hide.
   - **"How incremental does it have to be?"** This table shows the incrementality at which the programme stops beating paid, stops clearing the target ratio, and stops breaking even. If incrementality is unmeasured, this table is the finding: tell the user which threshold their conclusion depends on. Do not present an assumed incrementality as a result.
   - **Reward ceiling**, and whether the current reward is under it.
   - **Scenarios**: volume and payout under each forecast. Unit cost does not change with funnel improvements, only with reward, fraud and incrementality.
   - **Changing the reward**: the volume change a bigger or smaller reward needs to pay for itself.

4. **Size and shape the reward.**
   - Combined reward (both sides) must sit under the ceiling, with margin for error.
   - Pay on a qualifying action that cannot be cheaply faked or reversed, never on signup. For subscriptions, a trigger after the refund window or on the second billing protects against one-box churners; consider splitting the friend's discount across the first two orders.
   - Two-sided by default. The friend's reward is what lets the sender feel generous rather than mercenary, which is what the framing test showed.
   - Credit in the product's own currency brings the referrer back and attracts less fraud than cash. It is cheaper only if some of it would otherwise go unspent.
   - Cap rewards per referrer per period, limit to new households or payment instruments, and state both publicly.

5. **Place the entry points.** List every moment in the product where the user has just received value: completed purchase, delivery, positive review left, goal reached, problem solved. Put the ask there. For physical products, include the package itself. Add a permanent, findable home for the programme in navigation on every platform. Treat a homepage banner as low priority; Airbnb's failed, which is one data point. Tag every entry point so performance can be split by it.

6. **Write the ask, the invite and the landing page.** Use `references/invite-anatomy.md`. Draft:
   - the sender-facing ask in two framings (give and get), because that is the test worth running first;
   - the message the friend receives, in one version: from the friend by name, stating the gift, with a deadline, asking them to accept an invitation rather than sign up;
   - the landing page, which repeats the friend's name and shows the credit as already theirs.

   Choose the sending model for the user's markets before drafting. Where messages to non-customers need prior consent (the EU and UK are the common cases; confirm locally), default to **user-sent shares**: the customer sends the link from their own messaging app or email, and the company sends nothing to the friend until they sign up. Company-sent invite emails, reminders to people who have not signed up, and contact import belong only where they are lawful.

7. **Specify the events.** Use `references/event-taxonomy.md` and adapt names to the user's conventions. Every event carries the referrer ID, entry point, channel and platform. Define the dashboard as the funnel metrics by week and by entry point with the forecasts drawn on it. Instrumentation ships with the feature, not after. In a codebase, implement behind a flag; otherwise write the specification.

8. **Make attribution survive.** Web: referral code in the link, stored server-side at first visit. Mobile: let the friend finish signup on mobile web without installing if at all possible, since every extra step loses people. Where an install is required, carry the code through it with the platform's install-attribution mechanism (deterministic on some platforms, probabilistic on others; check current platform documentation rather than assuming), and always keep a visible "enter a referral code" field for some weeks after signup as the fallback. Test the full path on a clean device before launch.

9. **Plan the tests, in this order.** Framing of the ask (give versus get). Entry-point placement. Ways to raise invites per share (suggested recipients, better share sheet). Reminder to friends holding unused credit. Reward size last, because it is the most expensive lever and the model usually shows it cannot pay for itself. For each test state the metric and the sample needed; size with a two-sided two-proportion test at 5% significance and 80% power.

10. **Measure incrementality and fraud from day one.** Pick the design the user's volume can support and say honestly what it can detect:
    - **Market or cohort holdout** (best for most): withhold or delay the programme in comparable markets, cohorts or signup weeks, and compare total new customers, not referred signups, before and after against the exposed group.
    - **User-level holdout:** hide the programme from a random 5 to 10% of users. Attributing new customers back to holdout users needs a signup question ("who told you about us?") or matching on shared attributes, so it only works with volume and a good survey response rate.
    - **Signup survey calibration:** ask every new customer how they heard. The share saying "a friend" among those who arrived without a code, before and after launch, bounds how much the programme is relabelling existing word of mouth.
    - **Fraud flags:** same device, payment instrument, address or household between referrer and friend; referrers with improbable volumes; friends who never return after the rewarded action.
    - Compare referred customers' retention and value with others. Airbnb reported theirs were better than average; check rather than assume.

## Output

```
# Referral programme plan: <product>
## Verdict            precondition evidence; the weakest funnel step; what the conclusion depends on
## Assumptions        everything assumed for lack of data, so it can be corrected
## Funnel and forecasts   each metric x current/good/better/best, with the anchor for each
## Model              script output; cost per incremental customer; incrementality thresholds; reward ceiling
## Reward design      amounts, trigger, currency, caps, and why
## Entry points       ranked list with the trigger moment for each
## Copy               the ask in two framings; the friend's message; the landing page
## Event spec         table of events and properties; dashboard definition
## Attribution        web and mobile paths, fallback, test script
## Test roadmap       ordered experiments with metric and required sample
## Integrity          incrementality design and what it can detect; fraud rules; review cadence
## Build order        what ships first, second, third
```

For a live programme that never had forecasts, the forecasts you write now are the baseline; say so.

## Guardrails

- Contact import must be explicit opt-in, show the user who will be contacted, and send only to the people they select. Never message a user's contacts automatically.
- Invites are commercial messages in most jurisdictions even when a friend triggers them. Identify the sender, include an opt-out, send one reminder at most, and have counsel confirm the rules for each market before anything company-sent goes out.
- State reward terms, caps and expiry where the user sees them before they invite.
- Do not present a per-cycle referral rate as a viral coefficient, or reported volume as incremental growth.

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `experiment-guardrails`: fix sample size and stop date in advance (two-sided two-proportion test, 5% significance, 80% power, whole weeks), check the split is the size it should be, and look for a broken segment before calling a result.
- `eleven-star-journey`: when nobody recommends the product unprompted, storyboard the whole journey, find the moments nobody is working on, and design one that people would talk about.

## Sources

- Airbnb Engineering, "Hacking Word-of-Mouth: Making Referrals Work for Airbnb" (metrics, forecasts, instrumentation, framing test, results): https://medium.com/airbnb-engineering/hacking-word-of-mouth-making-referrals-work-for-airbnb-46468e7790a6
- Notes on the Airbnb referrals tech talk by Tang and Alströmer (v1 reward, launch details, entry points): https://www.referralcandy.com/blog/airbnb-referral-program
- Gustaf Alströmer on growth teams and acquisition mix: https://www.ycombinator.com/blog/advice-on-organizing-and-running-growth-teams-from-dan-hockenmaier-and-gustaf-alstromer/
