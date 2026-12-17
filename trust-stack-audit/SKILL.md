---
name: trust-stack-audit
description: Audit a product for the moments where a user has to trust a stranger, a seller, or the company itself, and design the mechanisms that close each gap, using the stack Airbnb built between 2011 and 2014 (reputation, identity verification, disclosure design, risk reversal, simultaneous reviews) and what was actually measured about each. Works for marketplaces and for single-vendor B2B, SaaS, fintech and health products. Use this whenever conversion stalls at a commitment step (payment, booking, first message, sharing data, connecting an account, granting access, inviting a stranger in), when new sellers or listings with no reviews cannot get a first transaction, when a buyer has to justify the product to a client, boss or security team, when the user asks about reviews, ratings, verification, guarantees, safety, fraud fears, trust badges or social proof, or after a public trust incident.
---

# Trust-stack audit

Every product has moments where someone has to take a leap. Find each one, name the specific fear and who holds it, and check whether the thing that answers that fear is present at that moment.

## What Airbnb actually built, and what is known about each

| Layer | What they shipped | What was measured |
|---|---|---|
| **Reputation** | Reviews of both hosts and guests, shown on profiles and listings | A Stanford and Airbnb study (PNAS, 2017) enrolled 8,906 Airbnb users (6,714 completed) in a trust game with fictional profiles. A dissimilar profile with a stronger reputation was trusted more than a similar one with a weaker reputation. The number of reviews drove the effect; the difference between 4 and 5 stars did not matter significantly. |
| **Honest reviews** | From July 2014, reviews are hidden until both sides submit or the window closes; window cut from 30 to 14 days; private-feedback prompt added | Field experiment: review rates rose about 2 points for guests and 7 for hosts, and the five-star share fell 1.6 points. The authors call the effect of strategic behaviour relatively small. Baseline was 74% five-star reviews. |
| **Identity** | Verified ID (April 2013): government ID or personal-history questions, matched to an online account. A random quarter of US users were required to verify before booking. | No effect size published. |
| **Social proof** | Social Connections (May 2011): opt-in Facebook link showing friends who knew or had reviewed a host | No effect size published. |
| **Disclosure design** | The first-message box is sized, and prompted, to draw out the right amount of information from a guest | Joe Gebbia's claim is that both too little and too much disclosure reduce acceptance. No numbers have ever been published. |
| **Risk reversal** | After a host's home was ransacked in June 2011: a public apology on August 1 and a $50,000 Host Guarantee, retroactive; raised to $1,000,000 in May 2012, underwritten by Lloyd's, free to hosts. A 24-hour support line. | Chesky says the apology letter drove growth and admits he cannot separate cause from correlation. By his account the draft said $5,000 and an investor added a zero. |

## What the legend gets wrong

- **"More than 10 reviews and everything changes."** Gebbia's talk says this; the paper's high-reputation condition was "11 or more reviews", tested in a game with hypothetical profiles, not real bookings. The direction is solid. The threshold is not a law.
- **The guarantee came second.** Airbnb's first public response to the incident listed safety measures and did not apologise. The apology and guarantee came five days later. The sequence is the lesson: say sorry plainly, then put a number behind it.
- **Half the stack was never measured publicly.** Verified ID, Social Connections and the message box are plausible and unproven. Do not promise a lift from copying them. Label each recommendation "measured" or "plausible" and test.

## The mechanism

Trust is not one thing. Someone at a commitment step holds a specific fear. A mechanism works only if it answers that fear, at that moment, for that person.

| The fear | What answers it |
|---|---|
| Is this person or company real? | Identity verification; legal entity, licence or regulator named |
| Have they done this well before? | Reputation: a count of completed, reviewed transactions; real usage counts; named customers like me |
| Is that reputation honest? | Review design that removes retaliation and reciprocity; independent audit or attestation |
| Are they like the people I know? | Mutual connections, affiliation, customers in my field |
| What will this actually be like? | Disclosure: photos, specifics, a preview, a sandbox, exactly what is accessed and what is not |
| What if it goes wrong? | Risk reversal: guarantee, refund, service credits, alerting, a fallback, a human to call |
| Will the company stand behind it? | How it has behaved in public when something went wrong; a stated policy for the predictable failures |
| How do I explain this to the person I answer to? | A forwardable answer in that person's language, available at the step where the question comes up |

Three practical consequences:

- **Count beats score.** Getting a new seller from zero to a handful of reviews matters more than moving anyone from 4.6 to 4.8. The same holds for a company's own proof: "412 firms like yours" outweighs a polished testimonial.
- **Every party has its own fear, including parties who are not users.** The guest and the host fear different things. So do the buyer and the buyer's client, employee, manager, security reviewer or lawyer, any of whom can veto from outside the product. The last row of the table is the one most often missing in B2B.
- **The usual gap is placement, not existence.** The answer is typically somewhere in the product or on a security page. It is not at the step where the fear arises, or it is written for a different reader.

## Fit check

| Question | If no |
|---|---|
| Does someone commit money, data, access, time, reputation or safety before they can verify what they get? | Trust is not the constraint. Look at value or price. |
| Is there a measurable drop at one or more commitment steps? | Instrument the funnel first; the audit needs a place to aim. |
| Has the drop been separated from technical failure at that step (errors, unsupported options, timeouts, failed redirects)? | Split it before attributing it to trust. A blended number hides which problem you have. |

## What to get from the user

- The product and every party to a transaction, including people outside the product whose consent or approval is needed.
- The funnel with drop-off at each commitment step, split by new and returning if possible.
- What trust mechanisms exist now and where they appear. Screenshots, URLs or a walkthrough.
- Support tickets, reviews, refund reasons or sales objections at those steps, verbatim.
- For marketplaces: share of supply with zero reviews and how long a new supplier takes to get a first transaction.

Most requests arrive with a third of this. Do not stall on it: proceed with what you have, state each assumption you make, and list them in the output so the user can correct them.

## Procedure

1. **Identify every party, then walk each one's journey and mark the leaps.** Parties include both sides of a marketplace, the company, and anyone who must agree without being a user: the customer's own client, an employee whose data is involved, a manager, IT or security, legal, a partner or parent. A leap is any step where someone gives something up before they can check what they get: entering payment details, sending a first message, accepting a stranger, sharing a document, connecting an account, asking a client for access, putting their name to a recommendation. If you can browse the product or have screenshots, work from the real screens and cite what you saw.

2. **Name the fear at each leap in that person's words.** Not "security concerns". Write it as they would think it: "What if the place is not like the photos?", "What if this buyer disputes the charge after I ship?", "My client will ask if this is safe and I won't know what to say", "If this breaks at month-end, is it my problem?". Quote tickets, reviews, refund reasons and objections where they exist. Where they do not, say the fear is inferred.

3. **For each drop, check it is a trust problem.** Ask what else explains it: technical failure, unclear value (they do not yet see why to bother), effort, price, or timing. A drop after the first success, such as never repeating an action, is more often about value or effort than trust. Say which you think it is and what observation would tell them apart.

4. **Build the trust ledger.** One row per leap: party, the fear, the mechanism from the table that answers it, what the product does today at that exact moment, and the gap.

5. **Check the cold start.** Read `references/cold-start-and-incidents.md`. Work out who the zero-history party is: a new supplier in a marketplace, or the company itself in the eyes of a new customer or of that customer's client. Then ask what stands in for a track record until one exists, and measure how long the first commitment and the first few repetitions take.

6. **If the product has user-to-user ratings or reviews, check their honesty.** Read `references/review-system-design.md` and test the product against the checklist. If nearly everything is the top score, the system carries little information and the fix is in the design. If the product has no ratings, skip this step and say so in one line; do carry over one idea from it, which is that the people who abandon silently are not represented in your tickets, so add a one-question private prompt at the point of abandonment.

7. **Check risk reversal.** For each party, write the three worst realistic outcomes and, for each, exactly what happens and who bears the cost today. Is that stated where the person sees it before committing? Is a human reachable? If the honest answer is "it depends" or "case by case", that is the gap. Choose instruments from the reference file to suit the product: guarantees and refunds for consumer transactions; alerting, fallbacks, response times, service credits and data agreements for B2B and data products. For failures that are certain to happen eventually, such as an integration outage, draft the message now.

8. **Rank the fixes.** For each gap give the smallest change that puts the right answer in front of the right person at the right moment. Prefer moving or rewording an existing signal over building a new system. Estimate impact as users lost at that step, times the share of that loss you attribute to this fear, and weigh it against cost. Label each fix "measured" (there is published evidence for the mechanism) or "plausible" (there is not). Often the user's own tickets are better evidence than any Airbnb precedent; say so when that is true.

9. **Turn the top three into tests.** Each with a hypothesis, the step conversion it should move, and guardrails suited to the product (fraud, refunds and support contacts for a marketplace; access revocations, failed authorisations, security questions to support for a data product). Size them with the `experiment-guardrails` skill; if it is not installed, use a two-sided two-proportion test at 5% significance and 80% power and state the users needed per arm. If volume is too low to test, say so and propose a before-and-after comparison with a clear caveat, or a hand-run pilot with a dozen accounts.

10. **If there has been an incident, draft the response** using the sequence in `references/cold-start-and-incidents.md`. Draft it for the user's and counsel's review; do not publish anything.

## Output

```
# Trust-stack audit: <product>
## Verdict            the leap that costs the most and the fix; a second one if the causes differ
## Assumptions        everything assumed for lack of data, so it can be corrected
## Parties            who is involved, including those outside the product
## Trust ledger       party | leap | the fear (their words) | what answers it | today | gap
## Trust or not       for each drop: trust, technical, value or effort, and how to tell
## Cold start         who has no track record, in whose eyes; what stands in for one
## Review honesty     findings against the checklist, or "not applicable: no ratings"
## Risk reversal      three worst cases per party: what happens now, what should; drafted messages
## Ranked fixes       fix | leap | measured or plausible | cost | users recovered (estimate)
## Tests              top three, sized, with guardrails
## Drafts             the actual copy: reassurance at the step, the forwardable answer, the failure message
```

Write the drafts. A ledger without the words that go on the screen leaves the hard part to someone else.

## Guardrails

- Never recommend fake reviews, invented testimonials, unearned badges, inflated counts, or a guarantee the company does not intend to honour. They work until the first public failure and then destroy the thing they imitated.
- Claims about compliance must be exact. "We use a regulated provider" and "we are regulated" are different statements, and so are "audited" and "certified". Use the one that is true.
- Identity verification collects sensitive data. Flag data-protection obligations and recommend collecting the minimum, through a specialist provider.
- Any social-connection feature must be opt-in and must not expose a user's contacts or affiliations without consent.
- Guarantee, service-credit and insurance wording is a legal commitment. Draft it as a proposal for counsel.

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `experiment-guardrails`: fix sample size and stop date in advance (two-sided two-proportion test, 5% significance, 80% power, whole weeks), check the split is the size it should be, and look for a broken segment before calling a result.

## Sources

- Joe Gebbia, "How Airbnb designs for trust" (TED 2016), transcript: https://singjupost.com/transcript-joe-gebbia-on-how-airbnb-designs-for-trust-at-ted-talk/
- Abrahao, Parigi, Gupta and Cook, "Reputation offsets trust judgments based on social biases among Airbnb users", PNAS 2017: https://pmc.ncbi.nlm.nih.gov/articles/PMC5603987
- Fradkin, Grewal, Holtz and Pearson on the simultaneous-reveal experiment (2015 version): https://conference.nber.org/conf_papers/f81348/f81348.pdf
- The 2011 apology and $50,000 guarantee: https://techcrunch.com/2011/08/01/airbnb-offers-unconditional-apology-and-50000-insurance-guarantee
- Brian Chesky on that period: https://sequoiacap.com/podcast/crucible-moments-airbnb
- Verified ID launch: https://techcrunch.com/2013/04/30/airbnb-verified-id/amp/
