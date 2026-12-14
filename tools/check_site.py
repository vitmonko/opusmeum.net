"""Check the built site in _site/ before it is deployed.

  python3 tools/build.py && python3 tools/check_site.py

Fails (exit code 1) on: missing local files or assets, links to #fragments that do not
exist, duplicate or broken sitemap entries, XML that does not parse, canonical URLs that
do not point at the page itself, language alternates (hreflang) that do not point back, and
page basics: <html lang>, a title and meta description (titles unique across indexable pages),
exactly one <h1>, alt text on every image, JSON-LD structured data that parses, and an
og:image social preview (with og:image:alt) and an og:locale matching <html lang> on every
indexable page.
Standard library only.
"""
import hashlib
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "_site")
SITE = "https://opusmeum.net"
errors = []


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs, self.canonical, self.alternates = set(), [], None, {}
        self.lang = self.description = self.robots = self.og_image = self.og_image_alt = self.og_locale = None
        self.title, self.h1, self.imgs_no_alt, self.jsonld = "", 0, [], []
        self.assets = []  # stylesheet and script URLs, checked for cache-busting stamps
        self._in = None

    def handle_endtag(self, tag):
        if tag in ("title", "script"):
            self._in = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        elif self._in == "ld":
            self.jsonld[-1] += data

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in = "title"
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img" and a.get("alt") is None:
            self.imgs_no_alt.append(a.get("src"))
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in = "ld"
            self.jsonld.append("")
        elif tag == "meta" and a.get("name") == "description":
            self.description = (a.get("content") or "").strip()
        elif tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content") or ""
        for key in ("id", "name"):
            if a.get(key) and (key == "id" or tag == "a"):
                self.ids.add(a[key])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alternates[a["hreflang"]] = a.get("href")
        if tag == "meta" and a.get("property") == "og:image:alt":
            self.og_image_alt = (a.get("content") or "").strip()
        if tag == "meta" and a.get("property") == "og:locale":
            self.og_locale = a.get("content") or ""
        if tag == "meta" and a.get("property") == "og:image":
            self.og_image = a.get("content")
            self.refs.append(a.get("content"))
        if (tag == "link" and a.get("rel") == "stylesheet" and a.get("href")) or (tag == "script" and a.get("src")):
            self.assets.append(a.get("href") or a.get("src"))
        for key in ("href", "src"):
            if a.get(key) and not (tag == "link" and a.get("rel") in ("preconnect", "dns-prefetch")):
                self.refs.append(a[key])


def url_path(page_file):
    rel = os.path.relpath(page_file, OUT).replace(os.sep, "/")
    return "/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)


def to_file(path):
    path = unquote(path)
    full = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/") or os.path.isdir(full):
        full = os.path.join(full, "index.html")
    return full


def local_target(ref, page_url):
    """Return (url_path, fragment) for a link to this site, or None for external links."""
    if ref.startswith(("mailto:", "tel:", "data:", "javascript:")):
        return None
    parts = urlsplit(ref)
    if parts.scheme in ("http", "https"):
        if parts.netloc not in ("opusmeum.net", "www.opusmeum.net"):
            return None
        path = parts.path or "/"
    elif ref.startswith("#"):
        path = page_url
    elif ref.startswith("/"):
        path = parts.path
    else:  # relative link
        base = page_url if page_url.endswith("/") else page_url.rsplit("/", 1)[0] + "/"
        path = os.path.normpath(base + parts.path).replace(os.sep, "/") + ("/" if parts.path.endswith("/") else "")
    return path, parts.fragment


def main():
    if not os.path.isdir(OUT):
        sys.exit("check_site: _site/ not found, run tools/build.py first")
    pages = {}
    for folder, _, files in os.walk(OUT):
        for name in files:
            if name.endswith(".html"):
                f = os.path.join(folder, name)
                parser = Page()
                parser.feed(open(f, encoding="utf-8").read())
                pages[url_path(f)] = parser

    for url, page in pages.items():
        for ref in page.refs:
            target = local_target(ref, url)
            if not target:
                continue
            path, frag = target
            if not os.path.isfile(to_file(path)):
                errors.append(f"{url}: link to missing file {ref}")
                continue
            if frag:
                dest = pages.get(path if path.endswith("/") or path.endswith(".html") else path + "/")
                if dest is not None and frag not in dest.ids:
                    errors.append(f"{url}: link to missing #{frag} in {path}")
        # Browsers may cache CSS/JS for ~10 minutes: every local stylesheet and script must carry
        # the ?v= content stamp from build.py, or a new page can load with an old file.
        for ref in page.assets:
            target = local_target(ref, url)
            if not target or not os.path.isfile(to_file(target[0])):
                continue
            with open(to_file(target[0]), "rb") as f:
                want = hashlib.sha256(f.read()).hexdigest()[:10]
            if urlsplit(ref).query != f"v={want}":
                errors.append(f"{url}: {ref} needs the cache-busting stamp ?v={want}")
        if page.canonical and page.canonical != SITE + url:
            errors.append(f"{url}: canonical is {page.canonical}, expected {SITE + url}")
        if page.alternates and page.canonical:
            for lang, href in page.alternates.items():
                if lang == "x-default":
                    continue
                other = pages.get(urlsplit(href).path)
                if other is None:
                    errors.append(f"{url}: hreflang {lang} points to missing page {href}")
                elif page.canonical not in other.alternates.values():
                    errors.append(f"{url}: hreflang {lang} page {href} does not link back")

    titles = {}
    for url, page in sorted(pages.items()):
        if not page.lang:
            errors.append(f"{url}: <html> has no lang attribute")
        if not page.title.strip():
            errors.append(f"{url}: missing <title>")
        if not page.description:
            errors.append(f"{url}: missing meta description")
        if page.h1 != 1:
            errors.append(f"{url}: has {page.h1} <h1> elements, expected exactly 1")
        for src in page.imgs_no_alt:
            errors.append(f"{url}: image {src} has no alt attribute (use alt=\"\" if decorative)")
        types = {}
        for block in page.jsonld:
            try:
                data = json.loads(block)
            except ValueError as e:
                errors.append(f"{url}: JSON-LD does not parse ({e})")
                continue
            if isinstance(data, dict):
                types[data.get("@type")] = data
        if "BlogPosting" in types:
            crumbs = types.get("BreadcrumbList")
            if not crumbs:
                errors.append(f"{url}: post has no BreadcrumbList JSON-LD")
            else:
                items = crumbs.get("itemListElement") or []
                if [i.get("position") for i in items] != list(range(1, len(items) + 1)):
                    errors.append(f"{url}: BreadcrumbList positions are not 1..{len(items)}")
                if not items or items[-1].get("item") != page.canonical:
                    errors.append(f"{url}: BreadcrumbList does not end at the page's canonical URL")
                for i in items:
                    href = i.get("item", "")
                    if not href.startswith(SITE) or urlsplit(href).path not in pages:
                        errors.append(f"{url}: BreadcrumbList item {href} is not a page on the site")
        if "noindex" not in (page.robots or "") and page.canonical and not page.og_image:
            errors.append(f"{url}: indexable page has no og:image social preview")
        if page.og_image and not page.og_image_alt:
            errors.append(f"{url}: og:image has no og:image:alt text")
        if "noindex" not in (page.robots or "") and page.canonical and page.lang:
            if not page.og_locale:
                errors.append(f"{url}: indexable page has no og:locale")
            elif page.og_locale.split("_")[0].lower() != page.lang.split("-")[0].lower():
                errors.append(f"{url}: og:locale {page.og_locale} does not match <html lang=\"{page.lang}\">")
        if "noindex" not in (page.robots or "") and page.title.strip():
            titles.setdefault(page.title.strip(), []).append(url)
    for title, urls in titles.items():
        if len(urls) > 1:
            errors.append(f"same <title> \"{title}\" on {', '.join(urls)}")

    for folder, _, files in os.walk(OUT):
        for name in files:
            f = os.path.join(folder, name)
            if name.endswith(".xml"):
                try:
                    ET.parse(f)
                except ET.ParseError as e:
                    errors.append(f"{os.path.relpath(f, OUT)}: XML does not parse ({e})")
            if name.endswith(".css"):
                for ref in re.findall(r"url\(['\"]?([^'\")]+)", open(f, encoding="utf-8").read()):
                    if ref.startswith("/") and not os.path.isfile(to_file(ref)):
                        errors.append(f"{os.path.relpath(f, OUT)}: missing asset {ref}")

    sm = os.path.join(OUT, "sitemap.xml")
    if os.path.isfile(sm):
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [e.text for e in ET.parse(sm).getroot().findall("s:url/s:loc", ns)]
        dupes = sorted({u for u in locs if locs.count(u) > 1})
        for u in dupes:
            errors.append(f"sitemap.xml: duplicate entry {u}")
        for u in set(locs):
            if not os.path.isfile(to_file(urlsplit(u).path)):
                errors.append(f"sitemap.xml: {u} has no page")
    else:
        errors.append("sitemap.xml is missing")

    if errors:
        print(f"check_site: {len(errors)} problem(s)")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print(f"check_site: OK ({len(pages)} pages)")


if __name__ == "__main__":
    main()
