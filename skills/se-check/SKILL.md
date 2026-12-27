---
name: se-check
description: >-
  Check product posts before anything is scheduled: text length, title, photos or
  video, and whether the link to the shop is there and can be clicked. Use when the
  user asks "will this fit", "check the limits", "why was my post refused", or runs
  /se-check. The other se- skills run it before they show drafts.
---

# se-check

## Steps

1. Put the drafts in a JSON file, one entry per app. Keys: `instagram`, `tiktok`,
   `youtube`, `linkedin`, `facebook`, `pinterest`, `threads`, `x`, `discord`,
   `wordpress`, `google`. Fields: `text`, `title`, `images` (a number), `video`
   (true or false), `link` (the product page, when the app has a place for it).
2. Run `python3 check.py drafts.json` from this folder. No Python? Read
   `networks.json` and compare by hand.
3. **LIVE:** for an app that is close to a limit, call `post_options` on the
   account. If it disagrees with `networks.json`, the live answer wins.
4. Lines with `-` block the post. Lines with `~` are advice: a missing link, a link
   nobody can click, the same text twice.
5. Fix by **rewriting**, never by cutting a sentence in the middle. Run it again.

Then check by eye what a script can't see: the price is today's price, the product
is in stock, and every claim is on the product page.
