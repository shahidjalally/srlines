"""Publication boundaries for public references, exercised without customer evidence."""
from dataclasses import replace
from html import escape
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from customers import CUSTOMERS, card

page = (ROOT / "customers.html").read_text()
home = (ROOT / "index.html").read_text()
assert len(CUSTOMERS) == 8
assert {c.domain for c in CUSTOMERS} == set(
    "hanifrajputproperties.com hanifrajputcaterers.com clopal.com blxck.pk "
    "imlaak.com hkimports.pk albarakaent.com rebc.com.pk".split())
for field in ("key", "name", "domain"):
    assert len({getattr(c, field).casefold() for c in CUSTOMERS}) == len(CUSTOMERS)

for c in CUSTOMERS:
    assert c.reference and c.url.startswith("https://")
    assert not any((c.rating, c.product, c.quote, c.logo_approved))
    for html, detailed in [(page, True), (home, False)]:
        rendered = card(c, detailed)
        assert html.count(rendered) == 1 and escape(c.name) in rendered
        assert 'target="_blank" rel="noopener noreferrer"' in rendered
        assert not re.search("★|5/5|<img|PBX|Receptionist|wCRM|quote|approved|pending", rendered, re.I)
        assert not re.search(r'"@type"\s*:\s*"(AggregateRating|Review)"', html, re.I)

sample = replace(CUSTOMERS[0], key="fixture", name="A & <B>", quote="<private>",
                 product="test-product", rating=5, logo_approved=True)
out = card(sample, True)
assert "A &amp; &lt;B&gt;" in out and "private" not in out
assert "test-product" not in out and "<img" not in out and "★" not in out
assert "★" not in card(replace(sample, rating_approved=True), True)
approved = replace(sample, feedback_confirmed=True, rating_approved=True)
assert not card(replace(approved, reference=False), True)
assert "★★★★★" in card(approved, True) and "private" not in card(approved, True)
assert "&lt;private&gt;" in card(replace(approved, quote_approved=True), True)
assert "test-product" in card(replace(sample, product_approved=True), True)
for invalid in [dict(rating=6), dict(rating=0), dict(scale=0), dict(domain="javascript:bad"),
                dict(domain="ok.com/../"), dict(domain='x.com"'), dict(key="../file")]:
    try:
        card(replace(approved, **invalid), True)
    except ValueError:
        continue
    raise AssertionError(invalid)
for path in ["sitemap.xml", "entity-sitemap.xml", "llm-sitemap.xml", ".llms.txt",
             "llm.txt", "llms.txt", "llms-full.txt", "about.html", "portfolio/index.html"]:
    assert "/customers.html" in (ROOT / path).read_text(), path
print("Customer references and approval gates passed")
