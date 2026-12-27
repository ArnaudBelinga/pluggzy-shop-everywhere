#!/usr/bin/env python3
"""Pick the next products to post. No dependencies, nothing leaves your machine.

    python3 rotate.py list.json [--count 7] [--rest 30] [--today 2027-01-11]

list.json: {"products": [{"id": "12", "name": "Teal mug", "status": "active", "stock": 14}],
            "history": [{"id": "12", "date": "2026-12-02"}]}
Left out: not active, no stock, posted (or planned) less than --rest days ago.
Order: never posted first, then the one that has waited the longest.
Exit code 0 when there are enough products, 1 when there are fewer than asked, 2 when the file can't be read.
"""
import argparse
import datetime as dt
import json
import sys


def pick(products, history, today, count=7, rest=30):
    """Return (chosen, left_out), two lists of (product, reason)."""
    last = {}
    for h in history:
        day = dt.date.fromisoformat(str(h["date"])[:10])
        key = str(h["id"])
        last[key] = max(day, last.get(key, day))
    ready, out = [], []
    for order, p in enumerate(products):
        seen, stock = last.get(str(p["id"])), p.get("stock")
        if (p.get("status") or "active") != "active":
            out.append((p, "not active"))
        elif stock is not None and stock <= 0:
            out.append((p, "no stock"))
        elif seen and seen > today:
            out.append((p, f"already planned on {seen}"))
        elif seen and (today - seen).days < rest:
            out.append((p, f"posted {(today - seen).days} days ago"))
        else:
            ready.append((seen or dt.date.min, order, p, f"last posted {seen}" if seen else "never posted"))
    ready.sort(key=lambda r: r[:2])
    return [(p, why) for _, _, p, why in ready[:count]], out


def main(argv=None):
    a = argparse.ArgumentParser(description="Pick the next products to post.")
    a.add_argument("file")
    a.add_argument("--count", type=int, default=7)
    a.add_argument("--rest", type=int, default=30, help="days before a product can come back")
    a.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = a.parse_args(argv)
    try:
        with open(args.file, encoding="utf-8") as f:
            data = json.load(f)
        chosen, out = pick(data["products"], data.get("history", []), args.today, args.count, args.rest)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"Can't read {args.file}: {type(e).__name__} {e}")
        return 2
    for i, (p, why) in enumerate(chosen, 1):
        print(f"{i:>2}  {p['name']:<28} {why}" + (f", {p['stock']} in stock" if p.get("stock") is not None else ""))
    for p, why in out:
        print(f" -  {p['name']:<28} left out: {why}")
    if len(chosen) < args.count:
        print(f"\nOnly {len(chosen)} of {args.count}: lower --rest or post fewer days")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
