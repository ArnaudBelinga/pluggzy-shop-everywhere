---
name: se-report
description: >-
  Say which products and which apps worked for the user's shop this week or month,
  and what to post next. Use when the user says "what sold", "which product should I
  push", "how did my shop posts do", or runs /se-report.
---

# se-report

Shared rules: `../se-connect/pluggzy.md`.

1. **Posts.** LIVE: `get_insights` with `report: top_posts`, `list_posts` where
   there are no insights, and `list_scheduled_posts` with status `failed`. PASTE:
   ask for screenshots.
2. **Visits.** Pluggzy doesn't see the shop's traffic. Ask for the visits by
   `utm_source` and `utm_campaign` from their analytics.
3. **Sales.** `list_orders` gives the number of orders and the totals, not which
   post they came from, and not the products. On Square, `shop_performance` with
   `report: top_products` gives the best sellers. Elsewhere, ask.
4. Compare each post with the usual result **on the same app**. Under ten posts,
   there is no pattern yet. Say so.
5. Three things only:

```
JANUARY   22 posts   9 products

PUSH AGAIN   Teal mug, your two best posts on Pinterest
STOP         price in the first line on Instagram, under your usual reach
TRY          Oak tray as a video, it was only ever a photo

NEVER POSTED   14 products, /se-rotate can plan them
I CAN'T SEE    which post brought which order
```

Never say that a post made a sale because both happened the same day. Never fill a
missing number with an estimate.
