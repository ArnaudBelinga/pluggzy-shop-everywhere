---
name: se-connect
description: >-
  Connect the user's social accounts, and their online store if they want, through
  Pluggzy so the other se- skills can read products and schedule posts. Use when
  the user says "connect my shop", "connect my accounts", "set up Pluggzy", or
  runs /se-connect.
---

# se-connect

Read `pluggzy.md` in this folder first.

1. **Check.** Pluggzy tools already here? Call `list_accounts` and go to step 3.
2. **Add it to the app they are in.**

   | app | how |
   | --- | --- |
   | Claude (web, desktop, mobile) | Customize, Connectors, Add custom connector, URL `https://pluggzy.com/mcp` |
   | ChatGPT | Plugins, search Pluggzy, install |
   | Claude Code | installed as a plugin: `/mcp`, pick pluggzy, Authenticate. Otherwise `claude mcp add --transport http pluggzy https://pluggzy.com/mcp` first |
   | Other apps | remote MCP server at `https://pluggzy.com/mcp` |

   Something looks different? Follow https://pluggzy.com/docs. Publishing needs
   the **Send messages & posts** permission.
3. **Connect the apps.** `connect_account` gives one link per app. For a shop,
   start with Pinterest, Instagram and Google Business Profile.
4. **The store is optional.** A product link is enough to start. If they want the
   whole catalogue, `connect_shop` gives a link for their platform. Shopify can't
   be connected yet: they paste product links.
5. **Prove it.** List what is connected and what is missing:

```
APPS     Instagram, Pinterest, Facebook
SHOP     none, we work with product links
NOT YET  TikTok, Google, YouTube

Paste a product link and say "post this product everywhere".
```

To disconnect: https://pluggzy.com/apps
