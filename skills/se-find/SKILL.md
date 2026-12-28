---
name: se-find
description: >-
  Scan the user's shop and say which products deserve a post first, and why. Use
  when the user says "scan my shop", "what should I post first", "which products
  are ready", or runs /se-find.
---

# se-find

Shared rules: `../se-connect/pluggzy.md`.

1. **Read the shop.** Connected store: `list_products`, then `get_product` for the
   ones you keep. Any other shop: ask for the links, or read the public collection
   page if you can open it.
2. **Leave out** what can't be bought: inactive, or no stock. Say how many.
3. **Sort the rest** in three groups, with one reason per product:
   - **Post now:** in stock, a clear photo, and a detail worth telling.
   - **Needs something:** no good photo, no price, or a description of one line.
     Say exactly what is missing.
   - **Later:** a season that isn't here yet, or a product posted this month.
4. **Never guess sales.** Say "best seller" only if `list_orders` or the user says so.
5. Offer the next step: `/se-product` for one, `/se-rotate` for the week.

```
SCANNED        38 products   4 skipped (no stock)
POST NOW       Teal mug      5 photos, 14 glaze tests to tell
               Linen apron   new colour since Monday
NEEDS          Oak board     one dark photo, take another by a window
LATER          Candle set    wait for autumn

Start with the teal mug?
```
