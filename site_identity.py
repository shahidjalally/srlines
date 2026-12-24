"""Shared public SRLINES identity and structured data."""
import json

DOMAIN = "https://srlines.net"
LEGAL_NAME = "SRLINES SOFTWARE HOUSE (SMC-PRIVATE) LIMITED"
EMAIL = "contact@srlines.net"
UAN = "+92 311 110 1966"
PHONE = "+923111101966"
WHATSAPP = "https://wa.me/" + PHONE.lstrip("+")
LOCATION = "Umer Town, Sadiqabad, District Rahim Yar Khan, Punjab, Pakistan 64350"
PBX = "/products/srlines-pbx.html"
AGENTIC_COMMERCE = "/products/wcrm-agentic-commerce.html"
AGENTIC_NAME = "wCRM Agentic Commerce"
AGENTIC_PLAN = "https://crm.srlines.net/v2/agentic-commerce"
AGENTIC_DESCRIPTION = (
    "wCRM Agentic Commerce is a performance-based WhatsApp sales and support solution "
    "for Shopify merchants in Pakistan. It helps shoppers browse products, place and track "
    "orders, and get help through an AI sales assistant."
)
FLAGSHIP = "SRLINES AI Receptionist"
PBX_NAME = "SRLINES AI Calling Agent & AI-Enabled PBX"
DESCRIPTION = "SRLINES provides inbound AI telephone receptionists, AI calling agents, AI-enabled business telephony and wCRM integration for businesses in Pakistan."
SOCIALS = [
    "https://www.linkedin.com/company/srlines-software-house-smc-pvt-limited",
    "https://www.facebook.com/srlinessoftwarehouse",
    "https://www.instagram.com/srlinessoftwarehouse",
]


def ref(fragment):
    return {"@id": DOMAIN + fragment}


def node(kind, fragment, **fields):
    return {"@type": kind, **ref(fragment), **fields}


def company_graph():
    address = {
        "@type": "PostalAddress", "streetAddress": "Umer Town",
        "addressLocality": "Sadiqabad", "addressRegion": "Punjab",
        "postalCode": "64350", "addressCountry": "PK",
    }
    return [
        node("LocalBusiness", "/#organization",
             name="SRLINES", legalName=LEGAL_NAME, alternateName="SRLINES Software House",
             url=DOMAIN + "/", logo=DOMAIN + "/logo.png", image=DOMAIN + "/logo.png",
             description=DESCRIPTION, telephone=PHONE, email=EMAIL, address=address,
             contactPoint=ref("/#contact"), sameAs=SOCIALS, areaServed="Pakistan",
             identifier=[
                 {"@type": "PropertyValue", "propertyID": label, "value": value}
                 for label, value in [("UCIN", "0226235"), ("PSEB IT Company", "Z-25-22334/26"),
                                      ("PSEB Call Center/BPO", "C05/PSEB/2026/8766")]
             ],
             knowsAbout=["AI receptionist", "AI Calling Agents", "AI-enabled PBX", "SIP telephony", "CRM integration"],
             subjectOf=ref("/products/index.html#webpage")),
        node("ContactPoint", "/#contact", contactType="sales", telephone=PHONE, email=EMAIL),
        node("WebSite", "/#website", name="SRLINES", alternateName="SRLINES Software House",
             url=DOMAIN + "/", publisher=ref("/#organization"), inLanguage="en"),
        node("ItemList", "/#catalog", name="SRLINES featured products",
             itemListElement=[
                 {"@type": "ListItem", "position": i, "item": ref(path)}
                 for i, path in enumerate((
                     "/ai-receptionist-pakistan.html#service", PBX + "#software", AGENTIC_COMMERCE + "#software", "/products/wcrm.html#software",
                     "/products/shopify-mobile-app.html#software",
                 ), 1)
             ]),
    ]


def page_schema(path, title, description, crumb=None, *, entities=(), faqs=(), about=None, media=()):
    kind = {"/about.html": "AboutPage", "/contact.html": "ContactPage"}.get(path, "WebPage")
    page = node(kind, path + "#webpage", name=title, url=DOMAIN + path,
                description=description, isPartOf=ref("/#website"),
                publisher=ref("/#organization"), inLanguage="en",
                about=about or ref("/ai-receptionist-pakistan.html#service" if path == "/" else "/#organization"))
    graph = company_graph() + [page, *entities, *media]
    if path in {"/", "/products/index.html"}:
        graph.append(agentic_commerce_entity())
        page["mentions"] = ref(AGENTIC_COMMERCE + "#software")
    if media:
        page["video"] = [{"@id": asset["@id"]} for asset in media]
    if entities:
        page["mainEntity"] = {"@id": entities[0]["@id"]}
    if path == "/products/index.html":
        page["mainEntity"] = ref("/#catalog")
    if crumb:
        page["breadcrumb"] = ref(path + "#breadcrumb")
        graph.append(node("BreadcrumbList", path + "#breadcrumb", itemListElement=[
            {"@type": "ListItem", "position": i, "name": label, "item": DOMAIN + link}
            for i, (label, link) in enumerate([("Home", "/"), (crumb, path)], 1)
        ]))
    if faqs:
        questions = [{"@type": "Question", "name": q,
                      "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]
        page["hasPart"] = ref(path + "#faq")
        graph.append(node("FAQPage", path + "#faq", isPartOf=ref(path + "#webpage"),
                          mainEntity=questions))
    return schema_json(graph)


def schema_json(graph):
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def software(path, name, description, *, genre="Business software", **fields):
    """Describe software with stable IDs when app offers and ratings are unavailable."""
    return node("CreativeWork", path + "#software", name=name, description=description,
                url=DOMAIN + path, publisher=ref("/#organization"), creator=ref("/#organization"),
                genre=genre, **fields)


def service(path, name, description, **fields):
    return node("Service", path + "#service", name=name, description=description,
                url=DOMAIN + path, provider=ref("/#organization"), areaServed="Pakistan",
                serviceType=name, **fields)


def agentic_commerce_entity():
    return software(
        AGENTIC_COMMERCE, AGENTIC_NAME, AGENTIC_DESCRIPTION,
        genre="WhatsApp commerce software for Shopify",
        spatialCoverage={"@type": "Country", "name": "Pakistan"},
        isPartOf=ref("/products/wcrm.html#software"),
        sameAs=AGENTIC_PLAN,
    )
