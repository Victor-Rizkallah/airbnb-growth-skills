---
name: eleven-star-journey
description: Engineer word of mouth by storyboarding the whole customer journey frame by frame, finding the neglected frames, and running Brian Chesky's 11-star exercise on them to design an experience people tell others about, then walking it back to something shippable and testing it by hand. Combines Airbnb's "Snow White" storyboard project (2011-12) with the 11-star framework. Use this whenever the user says the product is fine but nobody talks about it, organic or referral growth is weak, NPS or reviews are lukewarm, they want to improve onboarding, activation, retention or "delight", need a journey map, want to prioritise a backlog by customer impact, or mention the 11-star experience or Airbnb's storyboards.
---

# Eleven-star journey

Word of mouth comes from specific moments that exceeded what the customer expected. Find where those moments could be, design the absurdly good version, then pull it back to what you can deliver next week.

## What Airbnb actually did

**The storyboard (2011-12).** Over the 2011 holidays Chesky read a Walt Disney biography and borrowed the studio's storyboarding method. Airbnb hired a Pixar animator and storyboarded the guest journey and the host journey, about 15 frames each (Fast Company's account mentions a third board, for hiring). The method as Nathan Blecharczyk has described it, broken into steps here:

1. List every moment in the customer's experience, on and off the product.
2. Group them down to about fifteen key frames.
3. Illustrate each frame.
4. Pin every past and proposed idea under the frame it serves.
5. Look for frames with nothing under them.
6. For each frame, write down what the customer expects, what happens today, and what would be remarkable.
7. Assign owners by frame.

What they found: ideas were piled up under the frames that happen on the website, and the frames that happen offline, during the trip itself, were nearly empty. Gebbia has tied this to the company's push into mobile, the one thing that travels with the customer between online and offline.

**The 11-star exercise.** Chesky's description, for the moment a guest arrives:

| Stars | The experience |
|---|---|
| 5 | You knock, the host lets you in. Fine. Nothing you would tell a friend. |
| 6 | The host greets you, shows you around, there is a welcome gift. |
| 7 | The host knows what you like: a surfboard is waiting, lessons booked, a table reserved. |
| 10 | You arrive like the Beatles in 1964, with a cheering crowd. |
| 11 | Elon Musk meets you at the airport and takes you to space. |

The upper rungs are impossible on purpose. The method is to design the extreme and then work backwards to a point above five stars that you can actually deliver. Chesky's argument is that five stars is what people expect, so nobody talks about it.

## What the legend gets wrong

- **There is no canonical ladder.** Chesky tells it differently each time; in a later version seven is a limousine and nine is the Beatles. It is a prompt for stretching, not a scoring system.
- **Neither exercise has a published result.** No metric, no before and after. They are tools for generating and placing ideas. Whether an idea works is settled by trying it on real customers, which is why this skill ends with a test.

## The mechanism

- People recommend what surprised them. Meeting expectations is the price of entry and earns silence.
- Teams improve the parts of the journey they can see, which are the screens. The moments customers remember are often elsewhere: waiting, arriving, the first real use, the first problem, the end.
- Designing the impossible version breaks the habit of proposing a slightly better version of what exists. Walking it back makes it practical. The useful answer usually sits around six or seven stars.

## Fit check

| Question | If no |
|---|---|
| Does the product deliver its basic promise reliably once the customer reaches it? | Fix reliability first. Delight on top of a broken core is wasted. Customers leaving before they reach first value is a different thing: that is a journey problem and belongs here (see the activation variant in step 1). |
| Is growth meant to come largely from recommendation or repeat use? | Then this is a nice-to-have. Use an acquisition skill. |
| Can the team hand-deliver a better version to about ten customers? | Shrink the idea until they can. |

## What to get from the user

- The product, the customer, and the other party if two-sided.
- The journey as they understand it, including what happens before signup and outside the product.
- The backlog or list of recent and planned improvements, however rough.
- Reviews, support tickets, churn reasons or interview notes, if any.
- What "telling a friend" looks like here and how it could be observed.

Most requests arrive with only part of this. If the journey itself is unknown to you, ask these four questions once, because the answers cannot be inferred: where does the customer's time go between signing up and getting the result; at what point do the ones who leave, leave; what is on the backlog; and what do support tickets or reviews complain about. If the answers do not come, do not stall. Produce a shorter draft: the storyboard with every *Today* line marked "assumed", the backlog map left as a table for the user to fill in, and ladders for the two frames most likely to be neglected. Say plainly that the draft's main finding, which frames are neglected, is unverified until the backlog is pinned.

## Procedure

1. **List every moment, then cut to about fifteen frames.** Start before the customer has heard of the product and end after the outcome they hired it for, including what happens between sessions and off-screen: the wait for a reply, the handover, the first time it matters, the first thing that goes wrong, renewal, telling someone. Use the prompts in `references/frames.md`. For a two-sided product make one storyboard per side. Where one person buys and others use (an owner, an administrator, staff, an outside adviser), storyboard the person whose experience decides whether the account survives, and mark the frames where someone else is the one acting.

   **Activation variant.** When the problem is customers leaving before they get their first result (onboarding, set-up, a first run), storyboard only the stretch from purchase to first value, in finer frames: each hand-off, each wait, each thing they must fetch from somewhere else. The measure of success is then the share who reach first value and how long it takes. Word of mouth is secondary until that is fixed.

2. **Describe each frame as a scene.** One or two sentences: where the customer is, what they are doing, what they feel, what they are worried about. Write it concretely enough that it could be drawn. If you can generate images and the user wants them, produce a simple panel per frame; the words matter more than the pictures.

3. **Fill in three lines per frame.** *Expects:* what the customer assumes will happen, from experience with alternatives. *Today:* what actually happens, honestly. *Evidence:* a quote, a ticket, a metric, or "none".

4. **Pin the backlog to the frames.** Take every item from the user's backlog and recent releases and place it under the frame it improves. With no backlog to hand, give the user the empty table to fill in and say which frames you expect to be empty and why; do not invent items. Count per frame. Show the table. Frames with many items are where the team's attention already goes; frames with none are the finding. This is the step that produced Airbnb's insight, and it works the same way on any backlog.

5. **Choose two or three frames to work on.** Prefer frames that are empty in the backlog, emotionally loaded for the customer (arrival, first result, something going wrong, the end), and where today falls short of expectation or merely meets it.

6. **Run the ladder on each chosen frame.** Write the five-star version first: exactly what the customer expects, nothing more. Then six, seven, eight, nine, ten, eleven, each a clear step beyond the last, specific to this product and this frame. Make ten and eleven impossible. Do not reuse Chesky's examples; a ladder about limousines tells a B2B analytics team nothing. See the worked example in `references/frames.md`.

7. **Walk it back.** Do this in full for the one frame you will test first; for the other chosen frames, name the candidate rung and stop. For each rung from eleven down, ask what makes it remarkable (being known, being anticipated, zero effort, a human appearing, speed, generosity, status) and whether that quality can be delivered more cheaply. Mark the highest rung that could be delivered by hand to about ten customers. That is the candidate.

   Cost it: minutes of human time per customer at a loaded hourly rate, plus any direct cost. Compare that with the first-year gross margin on one customer. By hand, for a test, almost any cost is acceptable. To keep doing it, it has to fall to a small share of that margin, so say what would have to become product for that to happen.

8. **Design the hand-delivered test.** About ten customers get the candidate experience, delivered manually, with the next ten who do not as the comparison. It runs for as long as the frame lasts plus a week to hear back: two weeks for a moment, longer for a stretch such as an onboarding. Decide in advance what to measure. For the activation variant: the share reaching first value and the days it took. Otherwise: unprompted mentions, referrals or invites sent, reviews and what they mention, repeat use, and one follow-up question ("did anything about this surprise you?"). Ten customers will not give statistical proof. A large difference in reaching first value is visible at that size; for word of mouth you are looking for customers who bring it up unasked. If nobody mentions it, it was not remarkable, whatever the team thinks.

9. **After the test, decide what to build.** Keep what moved the measure or what customers talked about. For each, write how it would be delivered at ten times the volume: by people, by product, or by the other side of the marketplace with guidance from you. Give each chosen frame an owner; Airbnb assigned ownership by frame so that the offline frames stopped being nobody's job.

## Output

```
# Eleven-star journey: <product>
## Verdict            the neglected frames and the one experience to test first
## Assumptions        everything assumed for lack of data, so it can be corrected
## Storyboard         about 15 frames: scene | expects | today (marked "assumed" where it is) | evidence
## Backlog map        frame | items pinned | count   (empty frames highlighted)
## Chosen frames      which, and why
## Ladders            5 to 11 stars for each chosen frame
## Walk-back          for the first frame to test: the deliverable rung, what makes it remarkable, cost per customer
## Hand-delivered test  who, what, comparison, the measure, how long, when to decide
## After the test     what would be built if it works, and who would own each chosen frame
```

## Guardrails

- The candidate experience must be something the company could keep doing. A one-off stunt that sets an expectation the product will never meet again produces disappointment later.
- Personalisation should use only what the customer has knowingly shared. Being anticipated is delightful; being surveilled is not.
- Do not claim the exercise itself has measured results. It has none. The test in step 8 is the evidence.

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `experiment-guardrails`: fix sample size and stop date in advance (two-sided two-proportion test, 5% significance, 80% power, whole weeks), check the split is the size it should be, and look for a broken segment before calling a result.
- `referral-loop-engineer`: two-sided reward paid on a qualifying action, asked for at moments of satisfaction, with the funnel instrumented and incrementality measured by holdout.

## Sources

- Brian Chesky describing the 11-star exercise (Masters of Scale, transcript): https://tim.blog/2018/07/13/the-tim-ferriss-show-transcripts-reid-hoffman-brian-chesky-how-to-scale-to-100m-users/
- Nathan Blecharczyk on the Snow White storyboard method: https://articles.sequoiacap.com/visualizing-customer-experience
- Fast Company on the storyboards and mobile: https://www.fastcompany.com/3002813/how-snow-white-helped-airbnbs-mobile-mission
