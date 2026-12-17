# Cold start, risk reversal, predictable failures and incident response

## Who is the zero-history party?

Cold start is the problem of being asked to trust someone with no track record. Find who that is in this product before doing anything else:

| Product shape | The zero-history party | Seen by |
|---|---|---|
| Marketplace | A new supplier with no reviews | Buyers |
| Marketplace, other direction | A new buyer with no history | Suppliers deciding whether to accept |
| Single-vendor SaaS or service | The company itself | A trial user being asked for data, access or payment |
| Product used on behalf of someone else | The company, again | The customer's client, employee or boss, who never chose it |
| New market or segment | The company, with no local proof | Everyone there |

## Substitutes for reputation

Until history exists, something else has to answer "have they done this well before?":

**For a new supplier in a marketplace**
- Verification by the platform (identity, credentials, an inspection or quality check), shown as a badge with a clear meaning.
- A platform-backed guarantee on first transactions with new suppliers.
- History imported from elsewhere, with the supplier's consent and clearly labelled.
- "New" presented as a positive with a reason to try (introductory price, extra attention), not as an absence.
- Demand routed deliberately: a share of placement reserved for new supply, or a hand-made first match.

Health metrics: days to first transaction, days to third review.

**For the company itself**
- Real counts from paying customers, stated precisely ("412 firms connected 9,300 accounts last month"), shown at the moment of the leap.
- Named customers of the same kind as the reader, with permission.
- Independent attestations in the reader's language: what the audit or licence means for them, not its acronym.
- A staged commitment: a read-only, sandboxed, partial or reversible first step before the full one.
- A named human reachable at that step.

Health metrics: time to first commitment step completed, time to the first result the user would show someone, time to the third repetition (third client connected, third teammate invited, third project).

## Risk-reversal instruments

Match the instrument to the worst case. Consumer marketplaces lean on the first group, B2B and data products on the second.

| Consumer and marketplace | B2B, SaaS and data products |
|---|---|
| Guarantee with a stated amount | Stated response and resolution times, with service credits |
| Escrow or delayed payout | Monitoring and alerting that tells the customer before they find out |
| Refund policy with clear conditions | A fallback path when an integration fails (manual upload, export) |
| Insurance | Data processing agreement, breach notification commitment |
| A human on the phone at any hour | Easy, visible revocation and deletion; a named contact |

## The forwardable answer

When the user has to justify the product to someone who is not in it (a client, a manager, security, legal, a partner), the user's fear is looking uninformed. Give them something to forward:

- One page or one message, in the third party's language, not the buyer's.
- What is accessed, what is not, who can see it, how to revoke it.
- Who stands behind it: regulator, auditor, insurer, in plain words.
- What happens if something goes wrong, and who to contact.
- Available at the exact step where the question arises, with a copy or send button.

Measure how often it is used and whether the step converts better when it is.

## Predictable failures

Some failures are certain to happen eventually: an integration goes down, a payment fails, a delivery is late, a supplier cancels. For each, before it happens:

1. Decide what the user is told, when, and through which channel. Telling them first is the whole point.
2. Decide what they can do meanwhile.
3. Write the message now.
4. State the policy where the user can see it before committing.

A product that has visibly thought about failure is trusted more than one that implies it never fails.

## Incident response sequence

Airbnb's first statement after the 2011 incident listed safety measures and did not apologise. It went badly. The second, five days later, opened with an unqualified admission of failure and attached a concrete commitment. The pattern worth keeping:

1. **Apologise plainly and early.** No "if anyone was affected", no passive voice. Say what the company did wrong.
2. **Say what happened**, as far as it is known, without blaming the customer.
3. **Say what changes today.** Specific measures, already in effect or with dates.
4. **Make one concrete commitment with a number.** A guarantee amount, a response-time promise, a refund policy. By Chesky's account an investor's advice was to add a zero to the number in the draft.
5. **Give a way to reach a human**, at any hour.
6. **Make it retroactive** to the person already harmed.

An assistant should draft this for the user's review and for legal review. It should never publish it, and never draft anything that minimises what happened.
