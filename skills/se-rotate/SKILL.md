---
name: se-rotate
description: >-
  Pick which products to post this week so the whole shop gets seen, not only the
  bestseller, then plan and write the posts. Use when the user says "a product a
  day", "plan my shop's posts", "what should I post from my shop", "which products
  did I never post", or runs /se-rotate.
---

# se-rotate

Shared rules: `../se-connect/pluggzy.md`.

## 1. Build the list

Write a JSON file:

```json
{
  "products": [{ "id": "12", "name": "Teal mug", "status": "active", "stock": 14 }],
  "history": [{ "id": "12", "date": "2026-12-02" }]
}
```

- `products`: from `list_products` (follow `next_cursor` to the end), or from the
  links the user pastes. Unknown stock: leave `stock` out.
- `history`: the last date each product was posted or is planned. LIVE: match
  `list_posts` and `list_scheduled_posts` with the product names. A match by name
  is a guess, so show it. PASTE: ask what they posted lately.

## 2. Pick

Run `python3 rotate.py list.json --count 7 --rest 30` from this folder. It leaves
out what can't be bought and what was posted in the last 30 days, then takes the
products nobody has seen, and the oldest ones after that.

No Python? Do the same by hand, in that order.

Then look at it with your own eyes. Two similar products in a row? Swap one. A
season or an event that week? Say it and let the user choose.

## 3. Show the week, then write

```
WEEK OF JAN 11   7 products   Paris time

Mon   Oak tray        never posted
Tue   Teal mug        last posted Dec 2
...
LEFT OUT   Linen apron (no stock), Blue bowl (posted 6 days ago)
NEED A PHOTO   Oak tray
```

A yes to the week is not a yes to the posts. Write them with
`../se-product/SKILL.md`, show the full texts, and ask again.

Change the angle every day: the story, a detail, how to use it, a gift idea, a
question a customer really asked. The same "discover our" seven days in a row
makes people leave.
