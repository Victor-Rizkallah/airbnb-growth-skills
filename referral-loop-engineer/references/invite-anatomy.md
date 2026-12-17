# The ask, the invite and the landing page

Three separate pieces of copy, read by two different people. Keep them apart: the framing test applies to the first only.

| Piece | Read by | Versions to draft |
|---|---|---|
| The ask | The existing customer | Two: give framing and get framing |
| The invite | The friend | One |
| The landing page | The friend | One |

## Choose the sending model first

| Model | How it works | Use when |
|---|---|---|
| **User-sent share** | The customer taps share and sends the link from their own messaging app, email or social account. The company sends nothing to the friend. | Default. Required wherever contacting non-customers needs their prior consent (commonly the EU and UK; confirm locally). |
| **Company-sent invite** | The customer enters or imports addresses; the company emails the friend in the customer's name. | Only where lawful, with explicit opt-in from the customer and an opt-out for the friend. |

With user-sent shares you supply the pre-filled message text and the link; the rest of this file still applies to that text and to the landing page.

## The ask (customer side)

Shown right after the customer has received value. Draft both:

- **Give:** "Give a friend <reward>. You'll get <reward> when they <qualifying action>."
- **Get:** "Get <reward> for every friend who <qualifying action>."

Airbnb tested these two framings in emails asking existing users to refer, and the altruistic one won globally. Lead with give unless the user's own test says otherwise.

Show: what the friend gets, what the sender gets, when each is paid, and the cap. One primary button. Channel choices on the next step, not here.

## The invite (friend side)

| Element | Rule | Why |
|---|---|---|
| Sender | The friend's name. In a company-sent email, "<Friend> via <Company>" | The recipient opens it because of who it is from |
| Subject or first line | "<Friend's first name> sent you <reward> for <product>" | Name and concrete value up front |
| Who | The friend's name, a photo if the product has profile photos, and how long they have been a customer. With no photos, use the name and tenure alone | A real person with a history is the endorsement |
| The gift | Reward stated as a specific amount or benefit | "A discount" is ignored; a number is not |
| Deadline | An honest expiry date | A reason to act this week |
| Button or link text | "Accept invitation" or "Claim your <reward>" | Accepting a gift from a friend is a different act from signing up for a service |
| One line on the product | What it is, in plain words | The recipient may never have heard of it |
| Footer (company-sent only) | Who sent this and why, opt-out, company identity | Required in most markets, and it builds trust |

Keep it short enough to read on a phone without scrolling. Alströmer's talk notes record that about half of Airbnb's invite emails were opened on mobile.

### Company-sent email skeleton

```
Subject: Dana sent you $25 for <Product>

[Dana's photo]  Dana Kim has been using <Product> since 2023
                and thinks you'd like it.

Dana gave you $25 off your first <order/booking/month>.
Offer ends <date>.

            [ Accept invitation ]

<Product> is <one plain sentence>.

You received this because Dana Kim entered your address. Don't want these? <opt out>
<Company name and address>
```

### User-sent share text

```
I've been using <Product> for <my meal kits / invoicing / ...>. Here's <reward> off your first <order>: <link>
```

One or two sentences in the customer's voice, editable before sending. No company boilerplate; it is their message.

## The landing page

The click must land on a page that continues the same conversation:

- Headline with the friend's name: "<Friend> gave you <reward>".
- The friend's photo if there is one.
- The reward shown as already applied or reserved, with its expiry.
- The shortest possible signup, with the referral code pre-filled and visible.
- No navigation that leads away before signup.
- On mobile, signup completes on the web page if at all possible. If the app is required, the code is carried through the install and the first app screen repeats the personalised message.

## Reminders

- To the sender when a friend joins: "<Friend> just joined, your <reward> arrives when they <action>". This also prompts the next invite.
- To a friend who has signed up and holds unused credit, shortly before it expires. Airbnb mapped credit reminders to the conversion-to-first-booking metric. By this point they are your customer and normal lifecycle-messaging rules apply.
- To a friend who clicked but did not sign up: only in a company-sent model, only where lawful, and once.

Never more than one reminder of each kind.

## Share sheet

On mobile, test a custom share sheet that puts the two or three best-converting channels first against the system default. A recap of Alströmer's 2018 growth talk reports a custom sheet outperforming the native one on shares at Airbnb; treat that as a hypothesis to test, not a constant.

## Sources

- Notes on the Airbnb referrals tech talk (mobile share of opens, photo on invite and landing page): https://www.referralcandy.com/blog/airbnb-referral-program
- Recap of Gustaf Alströmer's talk on getting users (invite anatomy, share sheet): https://medium.com/fastrecap/how-to-get-users-and-grow-by-airbnb-product-lead-gustaf-alstromer-7043600f0b83
- The framing test: https://medium.com/airbnb-engineering/hacking-word-of-mouth-making-referrals-work-for-airbnb-46468e7790a6
