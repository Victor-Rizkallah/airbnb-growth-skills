# Referral event taxonomy

Airbnb's Referrals 2.0 logged more than twenty events, from the first impression of the invite page to a referred booking, identically across web, iOS and Android. Their exact event names were not published. The taxonomy below is a reconstruction of that coverage for a generic product. Rename to match the user's conventions; keep the coverage.

## Properties on every event

| Property | Notes |
|---|---|
| `referrer_id` | The inviting user. Present on recipient-side events too. |
| `referral_code` | The code or link ID. |
| `entry_point` | Where the sender started: `post_purchase`, `post_review`, `nav_menu`, `email_prompt`, ... |
| `channel` | `email`, `sms`, `link_copy`, `whatsapp`, `native_share`, ... |
| `platform` | `web`, `ios`, `android` |
| `experiment` / `variant` | When a test is running. |
| `invite_id` | One per recipient per send, to join sender and recipient events. |

Never put names, emails or phone numbers in event properties. Use IDs.

## Sender side

| Event | Fires when |
|---|---|
| `referral_entry_shown` | An entry point is rendered. One event per impression, with `entry_point`. |
| `referral_entry_clicked` | The user taps or clicks it. |
| `referral_page_viewed` | The invite page or sheet opens. |
| `referral_contacts_import_started` | User starts a contact import. |
| `referral_contacts_import_completed` | Import succeeds; include `contacts_count`. |
| `referral_recipients_selected` | Include `recipient_count`. |
| `referral_channel_selected` | Include `channel`. |
| `referral_invite_sent` | Company-sent invites: one per recipient, with `recipient_count`. |
| `referral_share_action` | User-sent shares (native share sheet, messaging app): one per share, with `channel`. The number of people reached is unknowable; count the action. |
| `referral_link_copied` | |
| `referral_reminder_sent` | A reminder goes to a recipient who has not acted. |
| `referral_reward_earned` | Sender's reward is granted; include `reward_value`. |
| `referral_reward_redeemed` | Sender spends the reward. |

## Recipient side

| Event | Fires when |
|---|---|
| `referral_invite_delivered` | Where the channel reports it. |
| `referral_invite_opened` | Email open or message view, where measurable. |
| `referral_invite_clicked` | Link click. |
| `referral_landing_viewed` | Personalised landing page renders; include whether referrer name and photo loaded. |
| `referral_app_install_attributed` | First app open is matched to a prior link click; include `match_method` (`deferred_link`, `manual_code`). |
| `referral_code_entered_manually` | Fallback field used. |
| `referral_signup_started` | |
| `referral_signup_completed` | New account created with a referral attached. |
| `referral_credit_granted` | Recipient's reward appears on their account. |
| `referral_credit_reminder_sent` | Reminder about unused credit. |
| `referral_qualifying_action_completed` | First purchase, booking or equivalent. This triggers the sender's reward. |
| `referral_second_action_completed` | The repeat action, for comparing referred and non-referred retention. |

## Integrity

| Event | Fires when |
|---|---|
| `referral_flagged` | A fraud rule matches; include `rule`. |
| `referral_reward_withheld` | A reward is blocked pending review. |
| `referral_reward_reversed` | A granted reward is clawed back (refund, chargeback). |

## The five funnel metrics, computed from these

| Metric | Definition |
|---|---|
| Share of actives sending | distinct `referrer_id` with `referral_invite_sent`, `referral_share_action` or `referral_link_copied` in period / active users in period |
| Invites per sender | (sum of `recipient_count` + count of `referral_share_action` and `referral_link_copied`) / distinct senders. Share actions undercount people reached, so this is a floor; track it consistently rather than trying to correct it |
| Invite to signup | `referral_signup_completed` / (recipients + share actions + link copies) |
| Signup to qualifying action | `referral_qualifying_action_completed` / `referral_signup_completed` |
| Second-side conversion (two-sided products) | the equivalent for the other side, e.g. referred users who become suppliers |

Dashboard: these five by week, split by `entry_point` and `platform`, with the good, better and best forecast lines drawn on each chart.

## Pre-launch test script

On a clean device with no account and no app installed:

1. Sender generates a link from each entry point.
2. Recipient taps it on a phone and completes signup on mobile web. Confirm attribution. Then repeat with a fresh recipient who installs the app from the link and opens it: confirm the personalised first screen and that `referral_app_install_attributed` fired with the right `referrer_id`.
3. Recipient signs up and completes the qualifying action. Confirm both rewards.
4. Repeat on desktop web, and once with the manual code.
5. Confirm every event on the path you walked appeared exactly once with all properties set. Reminder, flag, withhold and reversal events do not fire on a clean path; trigger each separately (let a credit near expiry, refer yourself from the same device, refund the qualifying order) and confirm those too.
