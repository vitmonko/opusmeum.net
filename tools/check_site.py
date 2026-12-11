"""Check the built site in _site/ before it is deployed.

  python3 tools/build.py && python3 tools/check_site.py

Fails (exit code 1) on: missing local files or assets, links to #fragments that do not
exist, duplicate or broken sitemap entries, XML that does not parse, canonical URLs that
do not point at the page itself, and language alternates (hreflang) that do not point back.
Standard library only.
"""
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

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("id", "name"):
            if a.get(key) and (key == "id" or tag == "a"):
                self.ids.add(a[key])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alternates[a["hreflang"]] = a.get("href")
        if tag == "meta" and a.get("property") == "og:image":
            self.refs.append(a.get("content"))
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
