"""Only publication-safe customer data belongs in this Pages repository."""
from dataclasses import dataclass
from html import escape
from pathlib import Path
import re

from buying import testimonial


@dataclass(frozen=True)
class Customer:
    key: str
    name: str
    domain: str
    reference: bool = False  # management-confirmed relationship and name release
    verified_on: str = ""
    industry: str = ""
    description: str = ""
    logo_approved: bool = False
    rating: int | None = None
    scale: int = 5
    feedback_confirmed: bool = False
    rating_approved: bool = False
    quote: str = ""
    quote_approved: bool = False
    product: str = ""
    product_approved: bool = False

    @property
    def url(self):
        if not re.fullmatch(r"(?:[a-z0-9]+(?:-[a-z0-9]+)*\.)+[a-z]{2,63}", self.domain):
            raise ValueError("Expected a public domain")
        return f"https://{self.domain}/"


CUSTOMERS = (
    Customer("properties", "Hanif Rajput Properties", "hanifrajputproperties.com", reference=True),
    Customer("caterers", "Hanif Rajput Caterers", "hanifrajputcaterers.com", reference=True),
    Customer("clopal", "Clopal", "clopal.com", reference=True),
    Customer("blxck", "BLXCK", "blxck.pk", reference=True),
    Customer("imlaak", "Imlaak", "imlaak.com", reference=True),
    Customer("hk", "HK Imports", "hkimports.pk", reference=True),
    Customer("baraka", "Al Baraka Enterprises", "albarakaent.com", reference=True),
    Customer("rebc", "REBC", "rebc.com.pk", reference=True),
)


def rating(customer):
    value, scale = customer.rating, customer.scale
    if not (customer.reference and customer.feedback_confirmed and customer.rating_approved):
        return ""
    if type(value) is not int or type(scale) is not int or not 1 <= value <= scale <= 10:
        raise ValueError("Invalid rating or scale")
    stars = "★" * value + "☆" * (scale - value)
    return (f'<p><span aria-hidden="true">{stars}</span> {value}/{scale} '
            '· Direct customer feedback reported by SRLINES</p>')


def brand(customer):
    if not customer.reference:
        return ""
    name = escape(customer.name)
    if not re.fullmatch("[a-z0-9-]+", customer.key):
        raise ValueError("Invalid customer key")
    path = f"assets/customers/{customer.key}.webp"
    if customer.logo_approved and (Path(__file__).parent / path).is_file():
        return f'<img src="/{path}" alt="{name}" width="160" height="64" loading="lazy">'
    return name


def card(customer, detailed):
    if not customer.reference:
        return ""
    link = (f'<a href="{customer.url}" target="_blank" rel="noopener noreferrer">'
            f'{brand(customer)} <span aria-hidden="true">→</span></a>')
    if not detailed:
        return link
    fields = []
    if customer.verified_on:
        fields.extend([customer.industry, customer.description])
    if customer.product_approved and customer.product:
        fields.append("SRLINES product · " + customer.product)
    profile = "".join(f"<p>{escape(field)}</p>" for field in fields if field)
    quote = (testimonial(customer.quote, customer.name)
             if customer.quote and customer.feedback_confirmed and customer.quote_approved else "")
    return (f'<article><h2>{link}</h2><small>{customer.domain}</small>'
            f'{profile}{rating(customer)}{quote}</article>')


def directory(detailed=False):
    cards = "".join(card(c, detailed) for c in CUSTOMERS)
    if not cards:
        return ""
    heading = ('<h1>Our customers</h1>' if detailed else
               '<h2>Businesses we work with</h2>')
    action = ('' if detailed else '<a class="directory-link" href="/customers.html">Explore our customers →</a>')
    return f"""<section class="section customers">
    <span class="eyebrow">SRLINES customer directory</span>{heading}
    <p>Selected customers across our software, communications and automation services.
    Each business chooses its own mix of services. Links open customer websites.</p>
    <div class="brands">{cards}</div>{action}</section>"""


def context(path):
    if path == "portfolio/index.html":
        return """<section class="section tinted"><h2>Explore our work</h2>
        <p>The projects above were commissioned by clients. Our <a href="/customers.html">customer directory</a>
        lists businesses we serve across SRLINES. For our own technology, watch the
        <a href="/products/srlines-pbx.html#demo">platform demonstration</a> or explore an
        <a href="/industries/restaurant-ai-calling.html">illustrative restaurant call</a>.</p></section>"""
    if path in ("contact.html", "about.html", "credentials.html", "ai-receptionist-pakistan.html",
                "ai-pbx-pricing-pakistan.html") or path.startswith(("products/", "industries/")):
        return ('<aside class="customer-link"><a href="/customers.html">Meet our customers across SRLINES</a>'
                ' · <a href="/credentials.html">Company credentials</a></aside>')
    return ""
