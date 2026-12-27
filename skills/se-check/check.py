#!/usr/bin/env python3
"""Check a set of product posts against each app's limits, and look for the link to the shop. No dependencies, nothing leaves your machine.

    python3 check.py drafts.json

drafts.json: {"instagram": {"text": "...", "images": 3}, "pinterest": {"text": "...", "title": "...", "images": 1, "link": "https://..."}}
Exit code 0 when everything can be posted, 1 when something can't, 2 when the file can't be read.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
URL = re.compile(r"https?://\S+")


def load_networks():
    with open(os.path.join(HERE, "networks.json"), encoding="utf-8") as f:
        return {k: v for k, v in json.load(f).items() if not k.startswith("_")}


def length(rule, text):
    """Characters as the app counts them: X counts every link as 23."""
    if "url_length" in rule:
        text = URL.sub("u" * rule["url_length"], text)
    return len(text)


def link_advice(rule, draft):
    """Return advice about the link to the shop. It never blocks a post."""
    in_text, place = bool(URL.search(draft.get("text") or "")), rule.get("link", "text")
    if place == "dead":
        return ["the link in the caption can't be clicked here: put it in the bio"] if in_text else []
    if place == "field":
        return [] if draft.get("link") else ["no link to the product: add it in the link field"]
    return [] if in_text or draft.get("link") else ["no link to the product"]


def check_one(rule, draft):
    """Return the list of reasons this draft would be refused."""
    out = []
    text, title = draft.get("text") or "", draft.get("title") or ""
    images, video = int(draft.get("images") or 0), bool(draft.get("video"))
    size = length(rule, text)
    if size > rule["text"]:
        out.append(f"text is {size:,} characters, the limit is {rule['text']:,}: cut {size - rule['text']:,}")
    if rule.get("title_required") and not title.strip():
        out.append("needs a title")
    if "title" in rule and len(title) > rule["title"]:
        out.append(f"title is {len(title)} characters, the limit is {rule['title']}")
    if images and video:
        out.append("images and a video in the same post: pick one")
    if video and not rule["video"]:
        out.append("doesn't take a video here: use a photo or a frame of the video")
    if images > rule["images"]:
        out.append("takes a video, not images" if rule["images"] == 0 else f"{images} images, the limit is {rule['images']}")
    if rule["media"] == "required" and not images and not video:
        out.append("needs a video" if rule["images"] == 0 else "needs a photo or a video")
    if not text.strip() and not images and not video:
        out.append("is empty")
    return out


def check(drafts, networks=None):
    """Return (problems, warnings), two dicts keyed by app."""
    networks = networks or load_networks()
    problems, warnings, seen = {}, {}, {}
    for key, draft in drafts.items():
        if key not in networks:
            problems[key] = [f"unknown app, use one of: {', '.join(networks)}"]
            continue
        found = check_one(networks[key], draft)
        if found:
            problems[key] = found
        advice = link_advice(networks[key], draft)
        same = " ".join((draft.get("text") or "").split()).lower()
        if same and same in seen:
            advice.append(f"same text as {networks[seen[same]]['name']}: rewrite it for this app")
        elif same:
            seen[same] = key
        if advice:
            warnings[key] = advice
    return problems, warnings


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            drafts = json.load(f)
        if not isinstance(drafts, dict) or not all(isinstance(d, dict) for d in drafts.values()):
            raise ValueError("expected one object per app")
    except (OSError, ValueError) as e:
        print(f"Can't read {argv[1]}: {e}")
        return 2
    networks = load_networks()
    problems, warnings = check(drafts, networks)
    for key, draft in drafts.items():
        name = networks.get(key, {}).get("name", key)
        size = f"{length(networks[key], draft.get('text') or ''):,}/{networks[key]['text']:,}" if key in networks else ""
        print(f"{'NO ' if key in problems else 'OK '} {name:<26} {size}")
        for line in problems.get(key, []):
            print(f"      - {line}")
        for line in warnings.get(key, []):
            print(f"      ~ {line}")
    print(f"\n{len(drafts) - len(problems)} of {len(drafts)} ready")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
