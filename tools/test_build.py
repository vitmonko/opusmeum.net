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


class BritishSpelling(unittest.TestCase):
    """English pages declare og:locale en_GB, so hand-written English copy uses British
    spelling (organisation, licence, summarising). News posts are not checked here."""

    US = r"\b\w*(?:iz|yz)(?:e|es|ed|ing|ation|ations)\b|\blicenses\b"

    def test_english_copy_uses_british_spelling(self):
        import re
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        texts = {"build.L10N['en']": " ".join(build.L10N["en"].values())}
        for rel in ("index.html", os.path.join("projects", "governance-monitor", "index.html")):
            with open(os.path.join(root, rel), encoding="utf-8") as f:
                page = re.sub(r"<script.*?</script>|<style.*?</style>", " ", f.read(), flags=re.S)
            texts[rel] = re.sub(r"<[^>]+>", " ", page)
        for name, text in texts.items():
            found = sorted(set(m.group(0) for m in re.finditer(self.US, text, re.I)))
            self.assertEqual(found, [], f"{name}: US spelling {found}")


class HeroActions(unittest.TestCase):
    """The Governance Monitor hero buttons follow the lede directly. A paragraph between
    them pushed the buttons below the fold on 1280-1536 px laptops and on phones."""

    def test_governance_monitor_actions_follow_lede(self):
        import re
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(root, "projects", "governance-monitor", "index.html"), encoding="utf-8") as f:
            page = f.read()
        hero = re.search(r'<div class="hero-copy">(.*?)<div class="actions">', page, re.S)
        self.assertIsNotNone(hero, "hero-copy with actions not found")
        last = re.findall(r'<(?:p|div|h1)\b[^>]*>', hero.group(1))[-1]
        self.assertIn('class="lede"', last, f"hero actions must follow the lede, not {last}")

    def test_governance_monitor_headline_scales_on_short_laptops(self):
        # On 1280x650 / 1366x657 the 5-line headline pushed the hero actions below the fold.
        import re
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(root, "projects", "assets", "product.css"), encoding="utf-8") as f:
            css = f.read()
        block = re.search(r'@media \(min-width: 961px\) and \(max-height: 760px\) \{(.*?)\n\}', css, re.S)
        self.assertIsNotNone(block, "short-laptop media query for the hero is missing")
        self.assertRegex(block.group(1), r'\.hero h1 \{[^}]*font-size:[^;]*vh',
                         "hero h1 must be sized by viewport height on short laptop screens")



class TouchTargets(unittest.TestCase):
    """Standalone links keep a 44 px touch target. The back-to-Insights link on every post
    was 22 px tall on phones."""

    def test_post_crumb_link_is_44px(self):
        import re
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.assertIn('class="post-crumb"', open(os.path.join(root, "tools", "build.py"), encoding="utf-8").read())
        with open(os.path.join(root, "styles.css"), encoding="utf-8") as f:
            css = f.read()
        rules = " ".join(re.findall(r'\.post-crumb a \{([^}]*)\}', css))
        self.assertRegex(rules, r'min-height:\s*44px', ".post-crumb a needs min-height: 44px")
        self.assertRegex(rules, r'display:\s*inline-(?:flex|block)', ".post-crumb a must be inline-flex/inline-block for min-height to apply")


class ProductNames(unittest.TestCase):
    """Microsoft product names follow current Microsoft Learn titles. "Azure AI Document
    Intelligence" is now "Azure Document Intelligence in Foundry Tools" (checked 14 Dec 2026)."""

    RETIRED = ["Azure AI Document Intelligence", "Form Recognizer"]

    def test_hand_written_pages_use_current_names(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        pages = ["index.html", "lt/index.html", "de/index.html", "projects/governance-monitor/index.html",
                 "tools/build.py"]
        for page in pages:
            with open(os.path.join(root, page), encoding="utf-8") as f:
                text = f.read()
            for name in self.RETIRED:
                self.assertFalse(name in text, f"{page} uses the retired product name '{name}'")

if __name__ == "__main__":
    unittest.main()


class CacheBusting(unittest.TestCase):
    """Every local stylesheet and script gets a content stamp, not only styles.css and main.js."""

    def test_all_local_css_and_js_are_stamped(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "projects", "x"))
            for rel, body in (("styles.css", "a{}"), ("projects/x/x.css", "b{}"), ("projects/x/x.js", "1")):
                with open(os.path.join(d, rel), "w") as f:
                    f.write(body)
            page = os.path.join(d, "projects", "x", "index.html")
            with open(page, "w") as f:
                f.write('<link rel="stylesheet" href="/styles.css"><link rel="stylesheet" href="/projects/x/x.css">'
                        '<script src="/projects/x/x.js" defer></script><a href="https://example.com/y.css">y</a>')
            build.stamp_assets(d)
            build.stamp_assets(d)  # running twice must not stamp twice
            out = open(page).read()
            for ref in ("/styles.css", "/projects/x/x.css", "/projects/x/x.js"):
                self.assertRegex(out, '"' + ref.replace(".", r"\.") + r'\?v=[0-9a-f]{10}"')
            self.assertIn('href="https://example.com/y.css"', out)
