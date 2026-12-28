# One product, every app

Eight skills that take a product from your shop and turn it into a post for each
of your apps: Instagram, TikTok, YouTube, Pinterest, Facebook, Threads, LinkedIn,
X, Discord, WordPress and your Google Business Profile.

You paste a product link. Claude or ChatGPT writes the versions and checks that
each one fits. [Pluggzy](https://pluggzy.com?utm_source=github&utm_medium=readme&utm_campaign=shop-everywhere)
puts them out, **after you say yes**, with a link back to your product page.

```
You     post this product everywhere  https://your-shop.com/teal-mug  [3 photos]
Claude  7 versions ready. YouTube needs a video, so I left it out.
        PINTEREST  Tue 20:00   "Handmade teal mug, a gift for tea lovers"
        INSTAGRAM  Wed 18:30   "It took us {{how many?}} tries to get this blue"
        GOOGLE     Thu 10:00   "New in the shop this week"  [Shop button]
        ...
        How many glazes did you test? I need the real number.
You     14
Claude  Done, here's the full Instagram text: ...
        Say "yes to all", or tell me what to change.
You     yes to all
```

## Start in 3 steps

1. Connect your accounts once on [pluggzy.com](https://pluggzy.com?utm_source=github&utm_medium=readme&utm_campaign=shop-everywhere).
2. Plug Pluggzy into your assistant:
   - **Claude:** Customize, Connectors, Add custom connector, `https://pluggzy.com/mcp`
   - **ChatGPT:** Plugins, search Pluggzy, install
   - [Every other app](https://pluggzy.com/docs)
3. Paste a product link with its photos and say **"post this product everywhere"**.

## Which shops

| your shop | what you do |
| --- | --- |
| **Any shop with a public product page**, Shopify included | Paste the link and add the photos |
| WooCommerce, Etsy, Amazon, eBay, PrestaShop, Squarespace, Square, BigCommerce, Magento and [others](https://pluggzy.com/connectors) | The same, or connect the store, so it can read your products, prices and stock |

Connecting a Shopify store isn't available yet. Pasting the link works today.

## Add the skills

**Claude Code**, skills and connection together:

```
/plugin marketplace add ArnaudBelinga/pluggzy-shop-everywhere
/plugin install pluggzy-shop-everywhere@pluggzy-shop-everywhere
```

Then `/mcp`, pick **pluggzy**, sign in.

**Or copy them:**

```bash
git clone https://github.com/ArnaudBelinga/pluggzy-shop-everywhere.git
mkdir -p ~/.claude/skills && cp -r pluggzy-shop-everywhere/skills/se-* ~/.claude/skills/
```

**No terminal?** Open the `SKILL.md` you want in the [skills](skills) folder, copy
it, and paste it at the start of a chat.

## The eight

| name | command | what it does |
| --- | --- | --- |
| Product Posts | [`/se-product`](skills/se-product/SKILL.md) | One product into a version per app, then schedules what you approve |
| Shop Scanner | [`/se-find`](skills/se-find/SKILL.md) | Says which products to post first, and why |
| New Arrivals | [`/se-new`](skills/se-new/SKILL.md) | Announces what just arrived in the shop |
| Product Picker | [`/se-rotate`](skills/se-rotate/SKILL.md) | Picks the products of the week, so the whole shop gets seen |
| Shop Report | [`/se-report`](skills/se-report/SKILL.md) | Which products and which apps to push next |
| Humanizer | [`/se-human`](skills/se-human/SKILL.md) | Takes the AI out of a text |
| Robot Check | [`/se-check`](skills/se-check/SKILL.md) | Says if a draft fits, and if a link is missing |
| Final Say | [`/se-connect`](skills/se-connect/SKILL.md) | Connects your apps, and waits for your yes |

## Sentences to copy

- "Post this product everywhere, and send people to this page."
- "These five things arrived this morning. One post for all of them, and one for the best one."
- "Pick a product a day for next week. Nothing that is out of stock."
- "Write the Pinterest version like somebody looking for a gift."
- "Which products did I never post?"

## What each app does with a link

| app | text | media | the link |
| --- | --- | --- | --- |
| Pinterest | 800, title 100 | 1 image or 1 video | the pin opens your page |
| Google Business Profile | 1,500 | 1 image, no video | a Shop button |
| Facebook Page | 63,206 | up to 20 images or 1 video | in the text |
| LinkedIn (personal) | 3,000 | 1 image or 1 video | in the text |
| Threads | 500 | up to 20 images or 1 video | in the text |
| X | 280 | up to 20 images or 1 video | in the text |
| Discord | 2,000 | up to 10 images or 1 video | in the text |
| WordPress | 100,000, title 200 | 1 image | in the article |
| YouTube | 5,000, title 100 | 1 video | in the description |
| Instagram (Business) | 2,200 | up to 20 images or 1 video | not clickable in a caption: use your bio |
| TikTok | 2,200 | up to 35 images or 1 video | not clickable in a caption: use your bio |

These are the limits through Pluggzy, checked in December 2026. They live in
[networks.json](skills/se-check/networks.json).

```bash
python3 skills/se-check/check.py examples/drafts.json
python3 skills/se-rotate/rotate.py examples/catalogue.json --today 2027-01-11
```

## Good to know

- **Nothing goes out until you approve that exact post.** You can take the
  permission back at any time on [pluggzy.com/apps](https://pluggzy.com/apps).
- **The skills only read your store.** They never change a price, a stock or an
  order.
- **They never invent** a review, a discount, a material or "only 3 left". If the
  product page doesn't say it, they ask you or leave `{{your detail}}`.
- **Pluggzy is a separate hosted service**, made by the people who maintain this
  repo. [Pricing](https://pluggzy.com/pricing), [privacy](https://pluggzy.com/privacy).
  Without it, the skills still write and check, and you paste the posts yourself.
- **LinkedIn restricts third-party automation** in its
  [User Agreement](https://www.linkedin.com/legal/user-agreement). Pluggzy spaces
  actions out, which lowers the risk and doesn't remove it.

Not selling products? See [pluggzy-post-everywhere](https://github.com/ArnaudBelinga/pluggzy-post-everywhere).
Customers writing to you on every app? See [pluggzy-all-inboxes](https://github.com/ArnaudBelinga/pluggzy-all-inboxes).

## License

[MIT](LICENSE). The humanizer started in
[linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) by Jake
Schincariol. Not affiliated with any of the apps or shops above, OpenAI or Anthropic.
