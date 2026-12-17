# Review-system design

## Why most rating systems inflate

When one side can see the other's review before writing their own, two things happen: people retaliate against a bad review, and people trade good reviews for good reviews. Knowing this, most write something pleasant or nothing. The people with the worst experiences are also the least likely to review at all. Airbnb's own baseline before its redesign was 74% five-star reviews.

The researchers who studied Airbnb's change found that who chooses to review at all was a bigger source of bias than strategic behaviour between the two sides. So the design goal is two things: make honesty safe, and get more of the unhappy and the indifferent to respond.

## Design checklist

| Check | What good looks like | Airbnb's version |
|---|---|---|
| Simultaneous reveal | Neither side sees the other's review until both submit or the window closes | Introduced July 2014 |
| Short window | Long enough to reflect, short enough that the experience is fresh and reviews arrive while useful | Cut from 30 days to 14; they reported 90% of reviews already arrived within two weeks |
| Private channel | A separate field for feedback only the other party or only the platform sees | Private-feedback prompt added in the same change |
| Count shown prominently | Number of completed, reviewed transactions next to the score | The research finding is that count carries more weight than small score differences |
| Verified transactions only | Only parties to a completed transaction can review | Standard on Airbnb |
| Specific prompts | Ask about concrete dimensions (accuracy, communication, cleanliness) as well as an overall score | Sub-ratings |
| Prompt at the right moment | Ask soon after the experience ends, with one reminder | |
| Response right | The reviewed party can reply publicly, once | |
| Private recommend question | "Would you recommend this?" asked privately, used for ranking and quality control, not shown | In Airbnb's data 97% privately recommended, against 74% public five-star, showing the private signal behaves differently |

## Measured effect of simultaneous reveal

From the field experiment: review rates up about 2 percentage points for guests and 7 for hosts; five-star share down 1.6 points. Modest, real, and in the right direction. Do not promise more than that.

## Diagnosing a product's reviews

Ask for or compute:

- Distribution of scores. If the top score is above roughly three quarters of all ratings, the score is carrying little information.
- Review rate per completed transaction, by side.
- Whether review rate differs between transactions that later had a complaint or refund and those that did not. A large gap means the unhappy are silent.
- Share of supply with zero, one to three, and more than ten reviews.
- Median days from a new supplier's first listing to first review.
