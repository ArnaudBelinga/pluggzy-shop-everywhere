import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SE = os.path.join(ROOT, "skills", "se-check")
ROTATE = os.path.join(ROOT, "skills", "se-rotate")
sys.path[:0] = [SE, ROTATE]
import check as c  # noqa: E402
import rotate  # noqa: E402

NETS = c.load_networks()


class Limits(unittest.TestCase):
    def one(self, app, **draft):
        return c.check_one(NETS[app], draft)

    def test_exact_limit_passes_and_one_more_fails(self):
        for app, rule in NETS.items():
            base = dict(title="t", video=rule["video"], images=0 if rule["video"] else 1)
            self.assertEqual(self.one(app, text="a" * rule["text"], **base), [], app)
            self.assertIn("cut 1", self.one(app, text="a" * (rule["text"] + 1), **base)[0], app)

    def test_media_rules(self):
        self.assertTrue(self.one("instagram", text="hi"))
        self.assertTrue(self.one("youtube", text="hi", title="t", images=1))
        self.assertTrue(self.one("google", text="hi", video=True))
        self.assertTrue(self.one("instagram", text="hi", images=2, video=True))
        self.assertTrue(self.one("pinterest", text="hi", images=2))
        self.assertEqual(self.one("tiktok", text="hi", images=35), [])
        self.assertEqual(self.one("linkedin", text="hi"), [])

    def test_titles(self):
        self.assertIn("needs a title", self.one("youtube", text="hi", video=True))
        self.assertTrue(self.one("youtube", text="hi", title="t" * 101, video=True))
        self.assertEqual(self.one("pinterest", text="hi", images=1), [])

    def test_empty_unknown_and_same_text(self):
        self.assertTrue(self.one("threads", text="  "))
        problems, warnings = c.check({"myspace": {"text": "hi"}, "threads": {"text": "Hello  there"}, "linkedin": {"text": "hello there"}})
        self.assertEqual(list(problems), ["myspace"])
        self.assertTrue(any("same text" in w for w in warnings["linkedin"]))
        self.assertFalse(any("same text" in w for w in warnings["threads"]))


class Links(unittest.TestCase):
    def test_each_app_and_its_link(self):
        url = "https://example.com/mug"
        drafts = {"instagram": {"text": url, "images": 1}, "tiktok": {"text": "mug", "images": 1},
                  "pinterest": {"text": url, "images": 1}, "google": {"text": "new mug", "link": url},
                  "facebook": {"text": "our mug"}, "threads": {"text": "mug " + url}}
        problems, warnings = c.check(drafts)
        self.assertEqual(problems, {})
        self.assertEqual(sorted(warnings), ["facebook", "instagram", "pinterest"])

    def test_x_counts_a_link_as_23(self):
        long_link = "https://example.com/" + "a" * 300
        self.assertEqual(c.check_one(NETS["x"], {"text": "a" * 256 + " " + long_link}), [])
        self.assertIn("cut 1", c.check_one(NETS["x"], {"text": "a" * 257 + " " + long_link})[0])


class Rotation(unittest.TestCase):
    TODAY = dt.date(2027, 1, 11)

    def pick(self, products, history=(), **k):
        chosen, out = rotate.pick(products, history, self.TODAY, **k)
        return [p["id"] for p, _ in chosen], {p["id"]: why for p, why in out}

    def test_order_and_what_is_left_out(self):
        with open(os.path.join(ROOT, "examples", "catalogue.json")) as f:
            data = json.load(f)
        chosen, out = self.pick(data["products"], data["history"])
        self.assertEqual(chosen, ["2", "5", "8", "9", "10", "7", "1"])
        self.assertEqual(out, {"3": "no stock", "4": "posted 6 days ago", "6": "not active"})

    def test_edges(self):
        one = [{"id": 1, "name": "Mug"}]
        self.assertEqual(self.pick(one, [{"id": "1", "date": "2026-12-12"}])[0], [1])
        self.assertEqual(self.pick(one, [{"id": "1", "date": "2026-12-13"}])[0], [])
        self.assertIn("planned", self.pick(one, [{"id": 1, "date": "2027-01-15T10:00:00Z"}])[1][1])
        self.assertEqual(self.pick(one * 3, count=2)[0], [1, 1])

    def test_exit_codes(self):
        def run(*args):
            return subprocess.run([sys.executable, os.path.join(ROTATE, "rotate.py"), *args], capture_output=True, text=True).returncode
        example = os.path.join(ROOT, "examples", "catalogue.json")
        self.assertEqual(run(example, "--today", "2027-01-11"), 0)
        self.assertEqual(run(example, "--today", "2027-01-11", "--count", "8"), 1)
        self.assertEqual(run(os.path.join(ROOT, "README.md")), 2)


class CommandLine(unittest.TestCase):
    def run_on(self, content):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            f.write(content)
        try:
            return subprocess.run([sys.executable, os.path.join(SE, "check.py"), f.name], capture_output=True, text=True)
        finally:
            os.unlink(f.name)

    def test_exit_codes(self):
        with open(os.path.join(ROOT, "examples", "drafts.json")) as f:
            self.assertEqual(self.run_on(f.read()).returncode, 0)
        self.assertEqual(self.run_on('{"google": {"text": "hi", "video": true}}').returncode, 1)
        for bad in ("not json", "[]", '{"google": "hi"}'):
            self.assertEqual(self.run_on(bad).returncode, 2)


class Pack(unittest.TestCase):
    def test_every_skill_is_valid_and_links_resolve(self):
        base = os.path.join(ROOT, "skills")
        with open(os.path.join(ROOT, "README.md")) as f:
            readme = f.read()
        for name in os.listdir(base):
            with open(os.path.join(base, name, "SKILL.md")) as f:
                text = f.read()
            self.assertTrue(text.startswith(f"---\nname: {name}\n"), name)
            self.assertIn(f"/{name}", readme)
            for path in re.findall(r"`(\.\./[^`\s]+)`", text):
                self.assertTrue(os.path.exists(os.path.join(base, name, path)), f"{name}: {path}")

    def test_json_files(self):
        for path in (".mcp.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
            with open(os.path.join(ROOT, path)) as f:
                json.load(f)


if __name__ == "__main__":
    unittest.main()
