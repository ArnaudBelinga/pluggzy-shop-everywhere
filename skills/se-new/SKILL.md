---
name: se-new
description: >-
  Announce new products across the user's apps. Use when the user says "new
  arrivals", "this just came in", "I added products to my shop", "announce the
  new collection", or runs /se-new.
---

# se-new

Shared rules: `../se-connect/pluggzy.md`.

1. **Find what is new.** Ask for the links or the photos. With a connected store,
   `list_products` shows the catalogue, but not every shop says when a product was
   added. If it doesn't, show the list and ask which ones are new.
2. **Check they can be bought.** Skip a product that is inactive or has no stock,
   and say which ones you skipped.
3. **Two kinds of posts, never one post per product on the same day:**
   - **The delivery:** all of them together. Instagram, TikTok and Facebook take
     several photos, Google and LinkedIn take one, so pick the best.
   - **The favourite:** one product alone, two days later, with its story. Ask the
     user which one they would keep for themselves.
4. **Pinterest is different.** One pin per product, spread over the week, because
   each pin opens one page.
5. Write with `../se-product/SKILL.md`, check with `../se-check/check.py`, and ask
   for the yes.

```
5 NEW PRODUCTS   1 skipped (no stock)

THE DELIVERY    Tue   Instagram, Facebook, TikTok, Google
THE FAVOURITE   Thu   Instagram, Threads, LinkedIn     which one is yours?
PINS            Tue to Sat, one a day
```

"New" stops being true after two or three weeks. Don't recycle these texts later:
use `/se-rotate`.
