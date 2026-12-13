"""Regression tests for tools/build.py.  Run:  python3 -m unittest discover -s tools -p 'test_*.py'"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402

POST = "---\ntitle: {title}\nsummary: A summary.\n---\nBody text.\n"


def write(folder, name, title="T"):
    with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
        f.write(POST.format(title=title))


class DuplicateRoutes(unittest.TestCase):
    def test_same_language_and_slug_on_two_dates_fails(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "2026-11-01-copilot-update.en.md", "Older")
            write(d, "2026-12-01-copilot-update.en.md", "Newer")
            with self.assertRaises(SystemExit) as ctx:
                build.load_posts(d)
            msg = str(ctx.exception)
            self.assertIn("2026-11-01-copilot-update.en.md", msg)
            self.assertIn("2026-12-01-copilot-update.en.md", msg)

    def test_translations_of_one_post_build(self):
        with tempfile.TemporaryDirectory() as d:
            for lang in ("en", "lt", "de"):
                write(d, f"2026-12-01-copilot-update.{lang}.md")
            posts = build.load_posts(d)
            self.assertEqual(sorted(p["lang"] for p in posts), ["de", "en", "lt"])

    def test_documentation_files_are_ignored(self):
        with tempfile.TemporaryDirectory() as d:
            write(d, "2026-12-01-copilot-update.en.md")
            write(d, "README.md")
            self.assertEqual(len(build.load_posts(d)), 1)


class ArchiveIntro(unittest.TestCase):
    """The insights archive intro (also its meta and RSS description) must match the
    hand-edited Insights intro on that language's homepage, so the two never drift apart."""

    def test_archive_intro_matches_homepage(self):
        import re
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for lang, folder in (("en", ""), ("lt", "lt"), ("de", "de")):
            with open(os.path.join(root, folder, "index.html"), encoding="utf-8") as f:
                page = f.read()
            m = re.search(r'id="news".*?<div class="section-head">.*?<p>(.*?)</p>', page, re.S)
            self.assertIsNotNone(m, f"{lang}: Insights intro not found on homepage")
            self.assertEqual(build.L10N[lang]["archive_intro"], m.group(1).strip(), lang)


if __name__ == "__main__":
    unittest.main()
