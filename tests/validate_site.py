#!/usr/bin/env python3
"""Validate canonical public HTML, its crawl files and shared SRLINES identity."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree as ET

from structured_data import objects, schema_issues

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from site_identity import DOMAIN, PBX, PHONE, company_graph  # noqa: E402
from voice_content import LANDINGS, PRICING, RECEPTION, VIDEO_EMBED, VIDEO_UPLOAD_DATE  # noqa: E402

OBSOLETE = re.compile(r"(?<!\d)(?:(?:\+?92|0092)[\s().-]*|0)311[\s().-]*110[\s().-]*1996(?!\d)")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.assets = []
        self.ids = set()
        self.title = ""
        self.meta = {}
        self.canonical = ""
        self.h1 = 0
        self.generated = False
        self.schema = []
        self.capture = ""
        self.in_body = False
        self.skip_text = None
        self.visible_text = []
        self.embeds = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "body":
            self.in_body = True
            self.generated = "data-path" in attrs
        if tag in ("script", "style", "template"):
            self.skip_text = tag
        if tag == "iframe" and attrs.get("src"):
            self.embeds.add(attrs["src"])
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs)
        if tag in ("img", "script", "iframe", "source") and attrs.get("src"):
            self.assets.append(attrs["src"])
        if tag == "title":
            self.capture = "title"
        if tag == "meta":
            self.meta[attrs.get("name") or attrs.get("property")] = attrs.get("content", "")
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs.get("href", "")
        if tag == "h1":
            self.h1 += 1
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.capture = "schema"

    def handle_data(self, data):
        if self.capture == "title":
            self.title += data
        if self.capture == "schema":
            self.schema.append(data)
        if self.in_body and not self.skip_text:
            self.visible_text.append(data)

    def handle_endtag(self, tag):
        if tag in ("script", "title"):
            self.capture = ""
        if tag == "body":
            self.in_body = False
        if tag == self.skip_text:
            self.skip_text = None


def path_for(url):
    path = unquote(urlsplit(url).path)
    file = ROOT / path.lstrip("/")
    return file / "index.html" if path.endswith("/") else file


def sitemap_urls(file):
    return [entry.text for entry in ET.parse(file).findall("{*}url/{*}loc")]


def validate_pricing(html, graph):
    """Check published cells and offers against independent commercial fixtures."""
    tables = re.findall(r'<table\b.*?</table>', html, re.S)
    catalogs = [item for item in graph if item["@type"] == "OfferCatalog"]
    assert len(tables) == len(catalogs) == 2
    assert "Zong" not in tables[0] and "Zong" in tables[1]
    assert "Standard setup and SRLINES inbound airtime cost PKR 0" in html
    assert "Combined Cloud PBX implementation and setup:</strong> PKR 12,000" in html
    names = ["Starter", "Essential", "Growth", "Business", "Scale"]
    minutes = [200, 400, 750, 1400, 2500]
    for table, catalog, service_path, totals, airtime in [
        (tables[0], catalogs[0], RECEPTION, [2160, 3920, 6600, 10920, 17000], 0),
        (tables[1], catalogs[1], PBX, [5525, 7185, 9690, 13685, 19215], 3465),
    ]:
        rows = re.findall(r'<tr id="([^"]+)">(.*?)</tr>', table, re.S)
        offers = catalog["itemListElement"]
        assert len(rows) == len(offers) == 5
        for i, ((slug, row), offer) in enumerate(zip(rows, offers)):
            rate = (6 if airtime else 6.5) - i
            ai = minutes[i] * 430 // 100
            fee = int(minutes[i] * rate)
            assert ai + fee + airtime == totals[i]
            cells = re.findall(r'<t[hd][^>]*>([^<]*)', row.replace('<strong>', ''))
            expected = [names[i], f"{minutes[i]:,}"] + (["3,465"] if airtime else [])
            assert cells == expected + [f"{ai:,}", f"{rate:.2f}", f"{fee:,}", f"{totals[i]:,}"], cells
            assert offer["url"] == offer["@id"] == DOMAIN + PRICING + "#" + slug
            assert offer["itemOffered"]["@id"] == DOMAIN + service_path + "#service"
            spec = offer["priceSpecification"]
            assert offer["price"] == spec["price"] == totals[i]
            assert offer["priceCurrency"] == spec["priceCurrency"] == "PKR"
            assert spec["referenceQuantity"] == {"@type": "QuantitativeValue", "value": 30, "unitCode": "DAY"}


def main():
    failures = []
    pages = {}
    public = set()
    definitions = {}
    references = set()
    for file in ROOT.rglob("*.html"):
        parts = file.relative_to(ROOT).parts
        if any(part.startswith(".") for part in parts) or parts[0] in {
            "docs", "tests", "content", "contact-form-widget",
        }:
            continue
        raw = file.read_text(encoding="utf-8")
        page = PageParser()
        page.feed(raw)
        if parts[0] != "meet-our-partners":
            assert all(number == PHONE[1:] for number in re.findall(r"wa\.me/(\d+)", raw)), file
        if OBSOLETE.search(raw):
            failures.append(f"Obsolete UAN: {file}")
        if "noindex" in page.meta.get("robots", ""):
            assert file.name == "404.html" and not page.schema, file
            continue
        assert page.canonical.startswith(DOMAIN + "/"), file
        url = page.canonical
        assert path_for(url) == file and url not in pages, url
        pages[url] = page
        public.add(url)
        if not page.title.strip() or not page.meta.get("description") or page.h1 != 1:
            failures.append(f"Missing metadata or incorrect H1 count: {url}")
        for link in page.links:
            href = link["href"]
            if page.generated and href.startswith(("http://", "https://")):
                assert link.get("target") == "_blank" and {"noopener", "noreferrer"} <= set(link.get("rel", "").split()), (url, href)
            if link["href"].startswith("tel:") and link["href"].startswith(("tel:+92311110", "tel:0311110")):
                assert link["href"] == "tel:" + PHONE, (url, link)
        try:
            assert len(page.schema) == 1
            payload = json.loads(page.schema[0])
            assert payload["@context"] == "https://schema.org"
            graph = payload["@graph"]
            if url == DOMAIN + PRICING:
                validate_pricing(raw, graph)
            ids = [node["@id"] for node in graph if "@id" in node]
            assert len(ids) == len(set(ids))
            assert graph[:4] == company_graph()
            webpage = next(node for node in graph if node.get("@id") == url + "#webpage")
            assert webpage["publisher"] == {"@id": DOMAIN + "/#organization"}
            assert webpage["url"] == url and webpage["isPartOf"] == {"@id": DOMAIN + "/#website"}
            failures.extend(f"{url}: {issue}" for issue in schema_issues(graph, page, url))
            if url in (DOMAIN + "/", DOMAIN + PBX):
                assert VIDEO_EMBED in page.embeds, "Missing official demo player"
                demo = [entity for entity in graph if entity.get("@id") == DOMAIN + PBX + "#demo-video"]
                if VIDEO_UPLOAD_DATE:
                    assert len(demo) == 1 and demo[0].get("uploadDate") == VIDEO_UPLOAD_DATE
                    assert webpage["video"] == [{"@id": demo[0]["@id"]}]
                else:
                    assert not demo and "video" not in webpage
            for entity in objects(graph):
                identity = entity.get("@id", "")
                if not identity.startswith(DOMAIN + "/"):
                    continue
                if entity.keys() == {"@id"}:
                    references.add(identity)
                elif definitions.setdefault(identity, entity) != entity:
                    failures.append(f"{url}: conflicting definitions of {identity}")
        except (AssertionError, KeyError, ValueError, StopIteration):
            failures.append(f"Invalid structured data: {url}")

    failures.extend(f"Unresolved local JSON-LD reference: {identity}"
                    for identity in sorted(references - definitions.keys()))

    sitemap = sitemap_urls(ROOT / "sitemap.xml")
    assert set(sitemap) == public and len(sitemap) == len(public), "Sitemap coverage mismatch"
    for file in ROOT.glob("*-sitemap.xml"):
        urls = sitemap_urls(file)
        assert len(urls) == len(set(urls)) and set(urls) <= public, file
    duplicates = [title for title, count in Counter(p.title for p in pages.values()).items() if count > 1]
    assert not duplicates, duplicates

    crawler = RobotFileParser()
    crawler.parse((ROOT / "robots.txt").read_text().splitlines())
    for url in [DOMAIN + "/", DOMAIN + PBX, DOMAIN + PRICING, *(DOMAIN + path for path in LANDINGS)]:
        assert url in public, url
        assert pages[url].meta["og:url"] == url
        for agent in ("OAI-SearchBot", "ChatGPT-User", "Googlebot", "Bingbot"):
            assert crawler.can_fetch(agent, url), (agent, url)

    navigation = {url: set() for url in pages}
    for url, page in pages.items():
        for href in [*(link["href"] for link in page.links), *page.assets]:
            target = urlsplit(urljoin(url, href))
            if target.scheme not in {"http", "https"} or target.netloc != urlsplit(DOMAIN).netloc:
                continue
            target_url = DOMAIN + (target.path or "/")
            if target_url in pages and any(link["href"] == href for link in page.links):
                navigation[url].add(target_url)
            if not path_for(target_url).is_file():
                failures.append(f"Broken internal reference: {url} → {href}")
            if target.fragment and target_url in pages and unquote(target.fragment) not in pages[target_url].ids:
                failures.append(f"Broken internal anchor: {url} → {href}")

    reachable = set()
    pending = [DOMAIN + "/"]
    while pending:
        url = pending.pop()
        if url not in reachable:
            reachable.add(url)
            pending.extend(navigation[url] - reachable)
    assert reachable == public, f"Orphan pages: {sorted(public - reachable)}"

    for path in ("site_identity.py", "site_legacy.py", "build_site.py", "assets/redesign.js", "llms.txt"):
        assert not OBSOLETE.search((ROOT / path).read_text()), path
    for path in ("index.html", "contact.html", "products/srlines-pbx.html"):
        page = pages[DOMAIN + "/" + path] if path != "index.html" else pages[DOMAIN + "/"]
        assert any(link["href"] == "tel:" + PHONE for link in page.links)

    # Retain the deployment checks for the existing app and team pages.
    team = (ROOT / "team.html").read_text()
    assert all(name in team for name in ("Shahid Rasool", "Muhammad Saim", "Rubab Javed", "Muhammad Sarim"))
    assert "Chief Executive Officer &amp; Head of Technical Operations" in team
    assert '<ol class="org-managers">' in team
    app = (ROOT / "products/shopify-mobile-app.html").read_text()
    assert "id=net.srlines.ecommerce" in app and "https://ecommerce.srlines.net/" in app
    for slug in ("signsyncer", "formsyncer", "whatsell"):
        profile = (ROOT / f"portfolio/{slug}.html").read_text().lower()
        assert "client project" in profile and "developed for a client" in profile

    assert not failures, "\n" + "\n".join(failures)
    print(f"Validated {len(public)} canonical pages and five sitemaps, metadata, headings, "
          "JSON-LD identity, rich-result fields, internal links and assets, crawler access, and UAN.")


if __name__ == "__main__":
    main()
