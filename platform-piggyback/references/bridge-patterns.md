# Bridge patterns

Read the section for the bridge type you are designing. The return-link section applies to all of them.

- [A. Official integrations](#a-official-integrations)
- [B. User-initiated share](#b-user-initiated-share)
- [C. Feeds](#c-feeds)
- [D. Travelling artifacts, profile and directory links](#d-travelling-artifacts-profile-and-directory-links)
- [E. Authorized import](#e-authorized-import)
- [Native fit](#native-fit)
- [Return link](#return-link)

Formats, fields and policies in this file change. Treat every one as a lead to confirm against the venue's current documentation before shipping.

## A. Official integrations

An app, plugin or partner listing built on the venue's API. The most durable type, because the venue has agreed to it, and the listing page is a second place to be found.

- Read the listing requirements and the review criteria before designing. Review can take weeks; that is part of the timeline.
- Request the narrowest permission scopes that do the job. Broad scopes fail review and put users off at the consent screen.
- The first-run experience after install is the whole bridge: get the user to a created unit in their first session, using data the venue already holds.
- Directory ranking usually follows installs, retention and reviews. Ask for a review after the first success, not at install.
- Note the API rate limits and what happens to your users if the venue revokes your key.

## B. User-initiated share

Your product pre-fills; the user publishes. Nothing is posted without them, which is why this pattern is allowed where automation is not.

### Share-intent links

These open the venue's own composer. URL-encode every parameter. Test on mobile, where several open the native app.

| Venue | Format |
|---|---|
| LinkedIn | `https://www.linkedin.com/sharing/share-offsite/?url={url}` (title and image come from the page's Open Graph tags) |
| X | `https://x.com/intent/tweet?text={text}&url={url}` (text and link share one 280-character limit) |
| Facebook (feed) | `https://www.facebook.com/sharer/sharer.php?u={url}` |
| Reddit | `https://www.reddit.com/submit?url={url}&title={title}` |
| WhatsApp | `https://wa.me/?text={text_including_url}` |
| Telegram | `https://t.me/share/url?url={url}&text={text}` |
| Pinterest | `https://pinterest.com/pin/create/button/?url={url}&media={image_url}&description={text}` |
| Hacker News | `https://news.ycombinator.com/submitlink?u={url}&t={title}` |
| Email | `mailto:?subject={subject}&body={body}` |

Where a venue pulls its preview from the shared page, the page's Open Graph tags (`og:title`, `og:description`, `og:image`) are the creative. Generate a per-unit image; a generic logo wastes the placement.

### The system share sheet

`navigator.share({ title, text, url })` opens the device's own share sheet, which reaches apps that have no web share link.

- It works only on HTTPS pages and only in direct response to a user's tap or click.
- Support is broad on mobile and partial on desktop. Feature-detect (`if (navigator.share)`) and fall back to share links or copy.
- You cannot tell which app the user chose, so attribute by the `ref` in the link, not by venue.

### Venues with no share link

Instagram, Facebook groups, Nextdoor, classifieds, forums and most marketplaces have no web share intent. The compliant equivalent is "copy formatted for <venue>": put correctly formatted text (and offer the image for download) on the clipboard, then open the venue's own new-post page in a new tab. The user pastes and posts. Check the venue's rules on links and self-promotion first, since some groups and communities remove posts that carry them.

## C. Feeds

When the venue is built to ingest structured data. Examples of the pattern: job boards and aggregators that accept XML job feeds, shopping surfaces that take product feeds, podcast and news directories that read RSS, property and vehicle portals with listing feeds, and search engines that read sitemaps and structured data.

- Find the venue's feed specification and required fields before writing any code.
- Include your canonical URL with attribution parameters in each item.
- Validate with the venue's own feed checker where one exists.
- Monitor rejected items; silent rejection is the usual failure.
- A feed publishes on the user's behalf, so get their consent per venue and let them exclude units.

## D. Travelling artifacts, profile and directory links

Output that carries your link wherever the user puts it: a file, an embed, a badge, an email signature, or a link the user places in a slot the venue provides.

**Profile and directory link slots.** Many venues give each business or creator a field made for an outbound link: the website, booking or appointment link on a business listing in a maps or local directory, the link in a social bio, the "book" or "contact" button on a professional profile. The user fills it once and it works for as long as the profile exists.

- This is the lowest-risk bridge on most venues, because the field exists for exactly this purpose. Still read the venue's rules for that field: some restrict which destinations are allowed, require the link to lead to the business's own page, or reserve booking buttons for approved partners.
- Walk the user through placing it, step by step, with their link ready to copy. Most will not find the field unaided.
- Expect a lag where the venue verifies the business or reviews edits. That lag belongs in the judging window.

**Embeds, badges and exported files.**

- The attribution line must be useful or at least neutral to the recipient ("Schedule with ...", "Made with ..."), never an interruption.
- Make removing it a paid feature rather than hiding it; a visible, removable mark is accepted far more readily than a forced one.
- The link goes to a page that explains what the recipient just experienced and lets them start their own.

## E. Authorized import

The user brings what they already built on the venue into your product, through the venue's official export, API or OAuth consent. It removes the cost of starting from an empty page, and it is often the first half of a combined bridge: import to create the unit, then place a link back on the venue.

- Use only what the venue offers for this: a data export file, a documented API with user consent, or a paste of the user's own content. Fetching their public page with a scraper is not authorised import, even with their permission, if the venue's terms forbid it.
- Import the user's own content only. Reviews written by other people, and customer contact details, usually belong to someone else and are often barred from reuse by the venue's terms.
- Show a preview and let the user edit before anything is published. Imported content is rarely in good shape.
- Say plainly what was and was not imported.

## Native fit

A syndicated unit that looks foreign gets ignored or removed. For each venue write down, from its own posts:

- Length and markup limits (plain text only? restricted HTML? character cap?).
- What the first line or title must contain for the reader to stop (price, location, role, result).
- Image count and aspect ratio.
- Community rules on self-promotion, link placement and disclosure.
- What a high-performing native post looks like. Collect three and mirror their structure.

Then draft the unit for that venue. Do not reuse your product's own layout.

## Return link

One link per shared unit per placement, so performance can be traced to the unit and the sharer:

```
https://yourproduct.com/<unit-path>?utm_source=<venue>&utm_medium=bridge&utm_campaign=<bridge_name>&utm_content=<placement>&ref=<short_unit_id>
```

- `utm_content` distinguishes placements on the same venue (booking button, website field, post).
- Keep `ref` short and opaque. Never put names, emails or other personal data in the URL.
- Link directly on your own domain. Do not route through a link shortener or a redirect: several venues reject or demote them, and viewers trust them less.
- Check the venue's rules for what a link in that position may point to before settling the landing page.
- Store first-touch attribution (venue, placement, unit, sharer) server-side at first visit, so it survives a later signup on another device or session.
- Land on the unit itself, not the homepage. The viewer clicked for that thing.
- Put the account wall after the viewer has seen the unit and wants to act on it (contact, book, save), not before.
