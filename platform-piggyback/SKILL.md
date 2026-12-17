---
name: platform-piggyback
description: Design and build a compliant distribution bridge onto a larger platform where the target users already are, the legitimate descendant of Airbnb's "Post to Craigslist" integration. Use this whenever the user has a cold-start or distribution problem, asks where to get first users or first suppliers, cannot afford paid acquisition, or mentions integrations, cross-posting, syndication, share buttons, app marketplaces, embeds, "powered by" loops, feeds, profile or directory links, import-from-competitor tools, or wants to copy the Airbnb/Craigslist hack. Also use it when they ask whether a scraping or auto-posting growth idea is safe.
---

# Platform piggyback

Borrow an incumbent platform's audience by making your product the best place to create a thing, then letting the user publish that thing on the incumbent with a path back to you.

## What Airbnb actually did

- By late 2010 a host who published a listing on Airbnb was offered one click to post it on Craigslist too. The feature was still live in April 2012.
- Craigslist had no API. According to Andrew Chen's 2012 reverse-engineering (Airbnb never documented it), a bot opened a Craigslist draft, filled in category, region and listing body, and handed the pre-filled draft to the host, who pressed publish. Region alone required a scraped table of hundreds of Craigslist city sites. The body was built to fit Craigslist's restricted HTML, and replies were routed to the Airbnb listing.
- Separately, in 2009 a contracted sales team emailed people advertising vacation rentals on Craigslist and invited them to list on Airbnb. A blogger caught it in 2011 by planting dummy ads marked no commercial contact. Airbnb said it was against policy, had stopped, and that 2.9% of listings came from sales efforts.

## What the legend gets wrong

- **No number exists.** Airbnb never published what Craigslist contributed. "Tens of thousands of listings" is unsourced. Lenny Rachitsky, who worked there, rates piggybacking as a large early supply lever, which is a judgement, not a measurement.
- **It broke the rules.** Craigslist's terms prohibited automated posting. Craigslist has won court judgments against sellers of automated posting tools, and in 2012 it sent cease-and-desist letters to, and then sued, companies that reused its listings (PadMapper and 3taps). The emailing ignored posters' stated wishes. Doing it the 2010 way today risks a lawsuit and a platform ban that erases the channel overnight.

So copy the mechanism, never the method.

## The mechanism

Three parts, and all three have to be present:

1. **Better creation.** Your product is the easiest or best-looking way to make the unit (listing, profile, job post, design, report, booking page). Without this the user has no reason to start with you.
2. **User-initiated syndication.** One click puts that unit where the audience already is. The user sees exactly what gets published and publishes it themselves. This is what keeps it compliant.
3. **Return path.** Whoever responds lands in your product, not the incumbent's inbox. Without this you have built a free tool for the incumbent.

**Who shares and who sees.** The sharer is the side of the market you already have. The venue must hold the side you lack. Airbnb had hosts and lacked guests; Craigslist had people looking for a place to stay. A venue full of people like your existing users is a community, not a bridge.

The user's reason to click is selfish and immediate: more reach for very little extra work. Be honest about "very little": a bridge that asks the user to maintain a second profile, answer in two inboxes or pass a verification step has a cost, and the syndication rate will show it. Your gain is that every syndicated unit is an advert placed in front of people with live intent.

## Fit check

Run this before anything else and say so plainly if it fails. Each "no" is a reason to stop or pick another play.

| Question | Why it matters |
|---|---|
| Is there a venue where the side you lack already does this job, at many times the volume you can reach on your own? | The borrowed audience has to be large enough to justify depending on someone else's platform. If you cannot estimate the multiple, say so and treat reach as unverified. |
| Does your product produce a discrete, publishable unit? | A bridge carries units. Products without one (pure workflow tools) need an artifact invented first. |
| Does the unit look or perform better than what users make natively on the venue? | That advantage is what the viewer notices and clicks through for. |
| Is there a bridge type in the table below that the venue's terms allow? | If none, there is no compliant play. Do not build a non-compliant one. |
| Is a bridge the best first move, or do your existing users already have an audience of their own? | If each supplier arrives with clients, followers or a mailing list, getting them to bring those people (a booking link, an invite, an import) is usually faster and carries no platform risk. Say so, and treat the bridge as the second move. |

## Bridge types, most durable first

| Type | What it is | Examples of the pattern |
|---|---|---|
| A. Official integration | Listed app, plugin or partner integration using the venue's API | App-store and plugin-directory listings; the directory itself is a second distribution surface |
| B. User-initiated share | Your product pre-fills; the user publishes | Share-intent links, the Web Share API, "copy formatted for X" |
| C. Structured feed | A feed the venue is built to ingest | Job XML feeds, product feeds, RSS, aggregator sitemaps |
| D. Travelling artifact | Output that carries your link wherever the user puts it | Embeds, badges, booking links in a profile or directory slot, exported files with attribution, email signatures |
| E. Authorized import | User pulls their existing content from the venue into you via official export or OAuth | "Import your listings / contacts / catalogue" to remove switching cost |
| F. None compliant | Venue forbids all of the above | Do not build. Show up by hand instead (see `unscalable-sprint`) |

Type B is the direct descendant of the Craigslist button. Types combine: an import (E) that sets up the account followed by a link placed in the venue's own profile slot (D) is one bridge, and often the strongest. Read `references/bridge-patterns.md` for each type's design rules, share-link formats and the return-link scheme before designing one.

## What to get from the user

- The product, and the unit a user creates in it.
- Which side is short (supply or demand) and who the ideal early user is.
- Venues they already suspect, and any platform relationships or past bans.
- Whether you are in their codebase (build) or advising (spec).

Most requests arrive with only part of this. Do not stall on it: proceed with what you have, state each assumption as you make it, and list them in the output so the user can correct them.

## Procedure

1. **Map the venues.** List five to ten places where the side you lack already does this job. If you can search the web, find them and estimate size and activity from public signals (member counts, listing counts, posting frequency), citing each. Otherwise ask, or list them from what you know and mark every size "unverified". An uncited venue can still be chosen, as long as the plan says its reach is an assumption and names how to check it.

2. **Shortlist three.** Pick the three with the best rough combination of reach and intent. This is informal; the point is to avoid reading ten sets of terms.

3. **Read the rules for those three.** Open each venue's terms, content policies and developer docs. Quote the clauses on automated posting, scraping, commercial use, links and API limits, with URLs. Then record which bridge types (A to E) each venue permits. Reading the rules before scoring matters because the rules routinely change the design, not only the choice.
   - If a page cannot be fetched, ask the user to paste the relevant section. Failing that, mark the clause "unverified" and list it as a check that must happen before build.
   - If two official pages disagree, mark the clause unverified and design to the stricter reading.

4. **Score and choose one.** Rate each of the three from 1 to 5, where 5 is always the favourable end: reach, intent match (are viewers there to transact?), ease for your user (5 = one click), unit advantage, and independence (5 = the venue cannot easily cut you off and has little reason to). Show the table. Break ties on independence first, then intent. Pick one venue and one bridge (a combination of types is fine), and say why the runner-up lost.

5. **Design the bridge.** Specify:
   - the trigger moment in your product (immediately after the unit is created is when motivation peaks);
   - the unit as it will appear on the venue, rewritten to that venue's format limits and norms, as an actual draft;
   - the return link (see reference file) so every visit and signup is attributable to the unit and the user who shared it;
   - what a responder sees on landing, and how that visit becomes an account you own.

6. **Plan for being cut off.** Assume the venue will eventually restrict you; Craigslist did exactly that to others. State how the first visit converts into a relationship you own (account, email, app install), the share of new users coming through this venue above which losing it would stall growth (name a number and treat crossing it as the trigger to build a second channel), and the feature flag that turns the bridge off.

7. **Build or specify.** In a codebase, implement it behind a flag with the events below. Otherwise write the spec an engineer can build from.

8. **Instrument and judge.** Emit these events, each carrying the unit ID, sharer ID and venue:

   | Event | Fires when |
   |---|---|
   | `bridge_offer_shown` | The user sees the offer to syndicate |
   | `bridge_clicked` | The user starts it |
   | `bridge_published` | Publication is confirmed. Most venues send no confirmation, so use the first of: the user pastes the live URL back, the venue's API reports it, or the first visit arrives carrying that unit's `ref` |
   | `bridge_visit` | Someone arrives through the return link |
   | `bridge_signup` | That visitor creates an account |
   | `bridge_activated` | That account takes its first value action (books, buys, enquires, publishes), defined before launch |

   Judge on three numbers: syndication rate (units shared / units created), new activated users per shared unit, and cost per activated user. Compare the cost with the user's best existing channel. If there is no existing channel, compare it with what an activated user is worth: the bridge has to pay back out of the margin on the first transaction or two.

   The judging window is four weeks **from the first unit going live on the venue**, not from launch. Where the venue has a verification step, a review queue or slow ranking, the clock starts later and the window should be longer; say which applies. If the bridge is not cheaper than the alternative at the end of it, it is a feature, not a channel. Say so.

## Output

```
# Platform piggyback plan: <product>
## Verdict            Build / build as second move / do not build, then why in two sentences
## Assumptions        everything assumed for lack of data, so it can be corrected
## Venue map          table with sources, unverified sizes marked
## Rules read         venue | clause quoted | URL | bridge types allowed | unverified items
## Choice             scored table, pick, why the runner-up lost
## Bridge design      trigger, unit-as-published (actual draft), return link, landing
## Build spec         components, events with firing conditions, flag; what the engineer builds first
## Cut-off plan       owned-relationship step, dependency ceiling, kill switch
## Targets            three judging metrics, when the clock starts, the decision rule
## Not doing          anything rejected for compliance, named explicitly
```

## Guardrails

Refuse the following even if asked, and explain that they are what turned a clever integration into a legal liability: posting on a user's behalf where terms forbid automation, scraping in breach of a venue's terms (whether or not the content sits behind a login), operating fake or persona accounts, and bulk-messaging a venue's users. Offer the nearest compliant bridge type instead.

For recruiting suppliers who currently list elsewhere, read `references/supplier-outreach.md`. It covers how to do one-to-one outreach without repeating what Airbnb's contractors did.

## Related skills

These belong to the same set. If one is not installed, use the one-line version here and carry on.

- `unscalable-sprint`: go to the densest cluster of users, offer a hands-on service that gets you into their real workflow, watch what they work around, and build only what repeats.
- `supply-quality-concierge`: find the visible quality attribute that separates the best units from the worst, fix it by hand for a small group, and compare against untouched matched twins before scaling.
- `referral-loop-engineer`: when existing users already have their own audience, design the ask, the invite and the landing page so they bring those people in.

## Sources

- Andrew Chen, Airbnb/Craigslist case study (reverse-engineering of the integration): https://andrewchen.com/how-to-be-a-growth-hacker-an-airbnbcraigslist-case-study/
- Dave Gooden's 2011 test of the emailing: https://davegooden.com/2011/05/how-airbnb-became-a-billion-dollar-company/
- Fortune, Airbnb's response and the 2.9% figure: https://fortune.com/2011/06/07/1-billion-1-br-amazing-startup-slight-history-of-spam-problem
- Lenny Rachitsky's ratings of Airbnb's supply levers: https://www.lennysnewsletter.com/p/28-ways-to-grow-supply-in-a-marketplace
