---
name: se-product
description: >-
  Turn one product into a post for each connected app, with a link back to the
  product page, then schedule the ones the user approves. Use when the user says
  "post this product everywhere", "promote this product", pastes a product link
  and wants posts, or runs /se-product.
---

# se-product

Shared rules: `../se-connect/pluggzy.md`.

## Read the product

A link, photos, or a product of the connected store. Then write down, for
yourself: what it is, who buys it, the price, what makes it different, and the
page to send people to.

If the page only has a dry description, ask **two** questions and no more:

- What do people say when they hold it for the first time?
- What was hard about making it, or finding it?

The answer is the post. The description isn't.

**LIVE:** read their last ten posts on one app with `list_posts` and copy the way
they write.

## Write one version per app

| app | what works for a product |
| --- | --- |
| Pinterest | what the buyer is searching for: the occasion, the room, the person it is for. Title first, link always |
| Instagram | the story behind it. Several photos: the product, a detail, somebody using it |
| TikTok | one line. Photos one after the other, or the video |
| Google | new or available, where, until when. Shop button |
| Facebook | like telling a neighbour, with the price and the link |
| Threads, X | one honest thought about it, then the link |
| LinkedIn | what making it or selling it taught you. The product is the example |
| YouTube | a title that says what people will see. Link in the first two lines |
| Discord | the news for people who already know you |
| WordPress | the full story in HTML, with a heading people would search |

Say the price where people compare: Pinterest, Google, Facebook. Don't write for
an app that isn't connected unless they ask.

## Check, then show

Run `../se-check/check.py`. Fix what fails, then show everything at once:

```
PINTEREST   3 photos, one pin takes 1: I picked the first
Title: Handmade teal mug, a gift for tea lovers
...the full text...
opens: your-shop.com/teal-mug?utm_source=pinterest...
Tue 20:00, Paris time

YOUTUBE     needs a video: left out

Say "yes to all", or tell me what to change.
```

Suggest times from `get_insights` with `report: timing` when there is enough data.
Otherwise say it is a guess.

After the yes, schedule and give back the list with the real status of each one.
