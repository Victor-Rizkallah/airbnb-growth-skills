# Special cases

Read this when the ordinary "randomise users, compare conversion" design does not fit.

## SEO and other page-level changes

Search engines, not users, are the audience, so you cannot randomise by user. Airbnb's published method:

- Randomise at the URL level. They split over 100,000 canonical city pages into treatment and control.
- Compare organic traffic before and after, treatment against control (difference-in-differences), on log traffic, with a fixed effect per page so each page is compared with itself.
- Cluster errors by URL.
- Size it by simulation on historical traffic. They reported 80% power to detect about a 2% change.
- Their example: a new landing-page design on half the pages for three weeks produced +3.52% organic traffic.

For a smaller site: pair pages by prior traffic and template, flip a coin within each pair, change one element (title pattern, internal links, structured data), and wait long enough for re-crawling before reading. Expect weeks.

## Marketplaces and anything with interference

When users in different arms compete for the same supply, the arms contaminate each other. A treatment that helps buyers book faster takes inventory from the control, which makes the treatment look better than it would if everyone had it.

- Signs: the change affects supply availability, pricing, ranking or matching.
- Options: randomise by market or by time period instead of by user; or randomise on the side that is not constrained.
- Fewer units means less power. Accept longer runs and larger minimum effects.

## Long conversion windows

When the outcome arrives days after exposure (bookings confirmed later, trials converting at day 14):

- Early in the test, fast converters dominate and the effect is biased. Airbnb named this as a reason early results mislead.
- Fix the attribution window (for example, conversion within 14 days of first exposure) and only count users whose window has closed.
- The run length is the time to reach the sample plus one full window.

## Logged-out visitors and multiple devices

- Assign by a first-party visitor ID while logged out and reconcile to the user at login. Decide in advance which assignment wins when they conflict, and exclude or separately report users who saw both.
- A/A test this path specifically. Airbnb's assignment bug lived exactly here and only appeared under an uneven split.

## More than one treatment

- Each extra arm is another comparison. Divide alpha by the number of treatments (`sample_size.py --arms` does this).
- If arms differ in several ways at once, you learn which package won, not which element mattered. Prefer fewer, bolder arms.

## Novelty and primacy

- A new element attracts clicks because it is new; a changed layout loses conversions because it is unfamiliar. Both fade.
- Check whether the effect differs between users new during the test and users who had prior exposure to the old version. If the lift lives only among existing users and shrinks week by week, it is novelty.

## Ratio and revenue metrics

The bundled scripts handle conversion rates. For revenue per user or other continuous metrics the same logic applies, but variance is driven by a few large values. Cap extreme values at a high percentile chosen before the test, report the capped and uncapped results, and size the test from the metric's historical standard deviation.
