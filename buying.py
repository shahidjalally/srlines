"""Public buying guides and illustrative calls. No customer records belong here."""
from html import escape

from site_identity import PHONE, WHATSAPP, PBX
from voice_content import ACTIVATE, PRICING, CONSULT, AGENT, RECEPTION, plans

DEMO = ACTIVATE.replace("#", "&intent=demo#")
GUIDE = "/receptionist-guide.html"
COMPARE = "/compare-business-calling.html"
# Sector, recurring problem, caller, response, staff responsibility, benefit
CALLS = {
    "hospital-ai-calling": ("Clinics and hospitals", "Appointment calls interrupt patient check-in.", "Can I see a skin specialist tomorrow?", "Which branch would you prefer for a dermatology appointment?", "Reception checks the diary and confirms the slot. Direct emergencies to emergency services immediately. Never give medical advice.", "Keep front desk staff available for patients in the waiting room."),
    "restaurant-ai-calling": ("Restaurants", "Table requests compete with takeaway calls during dinner.", "Can six of us eat there tonight?", "Which branch and what time should I send to the host?", "The host checks seating and confirms. Send allergy questions to the kitchen.", "Give hosts the party size and time before they call back."),
    "school-ai-calling": ("Schools and colleges", "Admissions deadlines bring repeated calls about documents.", "What do I need for Class 5 admission?", "Which campus are you applying to? I can read its published checklist.", "Admissions staff handle eligibility and individual student records.", "Help families arrive with the right paperwork."),
    "diagnostic-labs": ("Diagnostic laboratories", "Report collection calls tie up the sample desk.", "Can I collect my report on Friday?", "Which collection centre? I can check its published opening hours.", "Lab staff verify identity and report readiness. Keep results and medical advice out of the call.", "Avoid unnecessary trips to a closed collection point."),
    "ecommerce": ("E-commerce and Shopify", "Delivery questions pile up after a sale.", "Can I exchange a shirt in Lahore?", "Was it bought online? I can explain the store’s exchange policy.", "A store agent verifies the order before authorising an exchange or refund.", "Separate policy questions from orders that need investigation."),
    "real-estate": ("Real estate", "Agents miss viewing requests while showing properties.", "Can I see a flat in DHA?", "Which phase and budget range should I send to the agent?", "An agent verifies the listing and agrees a viewing time.", "Prioritise callbacks by location and budget."),
    "hospitality": ("Hotels and guest houses", "Late arrivals call while the desk handles check-ins.", "Can I arrive after midnight?", "Which property? I can explain the late arrival policy.", "The night desk verifies the booking and confirms access.", "Give travellers arrival instructions while protecting guest details."),
    "professional-services": ("Professional services", "Consultants cannot answer during appointments.", "Can someone help with my tax return?", "Is this a personal or company filing enquiry?", "A qualified adviser handles advice and confidential documents.", "Route callers to the right specialist on the first callback."),
    "isp": ("Internet service providers", "Outages can flood the support line.", "Is broadband down in my area?", "Which neighbourhood? I can check the latest approved outage notice.", "Network support investigates unknown faults and provides repair estimates.", "Reserve troubleshooting time for faults outside known incidents."),
    "small-business": ("Small and medium businesses", "Owners miss quotation requests while on site.", "Do you install solar panels in Multan?", "What area is the property in and when can our installer call?", "The installer checks coverage and quotes after a survey.", "Collect a usable callback brief even during site visits."),
}

def scenario(slug):
    sector, problem, caller, reply, handoff, benefit = map(escape, CALLS[slug])
    return f"""<section class="section split tinted"><div><span class="eyebrow">Illustrative call · {sector}</span>
    <h2>{problem}</h2><p>{benefit}</p><p>Ask us to demonstrate this call with your own instructions.</p>
    <a class="button" href="{escape(DEMO)}">Request a tailored demo</a></div>
    <div class="conversation"><p><b>Caller</b> {caller}</p><p><b>AI Receptionist</b> {reply}</p>
    <details><summary>Who handles the next step?</summary><p>{handoff}</p></details>
    <details><summary>Which plan fits these calls?</summary><p>Count routine enquiries and time a typical exchange.
    <a href="{PRICING}#estimate">Estimate inbound minutes</a> or
    <a href="{PRICING}#plans">compare PBX plans</a> if AI will call back.</p></details></div></section>"""

def pathway():
    return f"""<section class="section tinted voice-resources"><h2>Which calls need attention?</h2>
    <ul><li><a href="{RECEPTION}">Answer incoming enquiries</a></li>
    <li><a href="{PBX}">Route calls across teams</a></li>
    <li><a href="{AGENT}">Plan authorised outbound follow-up</a></li>
    <li><a href="{COMPARE}">Compare AI, IVR and broadcasting</a></li>
    <li><a href="{GUIDE}">Prepare your number and team</a></li>
    <li><a href="{PRICING}#estimate">Estimate my plan</a></li></ul></section>"""

def calculator():
    fields = (("calls","Incoming calls per day",10,1,1000000,"1"),
              ("duration","Average AI call (minutes)",1.5,0.01,1440,"0.01"),
              ("days","Operating days in 30 days",25,1,30,"1"),
              ("share","Calls answered by AI (%)",80,0,100,"0.1"))
    inputs = "".join(f'<label>{label}<input type="number" name="{key}" value="{value}" min="{lo}" max="{hi}" step="{step}" required></label>'
                     for key,label,value,lo,hi,step in fields)
    options = "".join(f'<a hidden data-limit="{minutes}" href="#inbound-{name.lower()}">{name} · {minutes:,} minutes · PKR {total:,}</a>'
                      for name,minutes,_,_,_,total in plans(True))
    return f"""<section id="estimate" class="section tinted"><h2>Estimate your inbound plan</h2>
    <p>We round the average call up to a whole minute. Actual usage depends on each call’s length and rounding. This estimate excludes taxes and optional services.</p>
    <noscript>Round each call up to a whole minute and compare your 30-day total with the plans below.</noscript><form hidden>{inputs}<button class="button">Estimate 30 days</button></form>
    <div role="status"><output></output> {options}<a hidden href="{escape(CONSULT)}" data-volume>Discuss higher volume</a></div></section>"""

COMPARISON = [
    ("Human reception", "Choose a person for sensitive complaints, judgement calls and exceptions. Plan cover for breaks and busy periods."),
    ("Conventional IVR", "An incoming caller presses a key to select a department. A short menu works well when most callers already know where to go."),
    ("Bulk robocalling", "Dial a list for an authorised outbound campaign. Reaching many numbers does not solve a backlog of incoming enquiries."),
    ("Voice broadcasting", "Play a recorded notice such as a closure announcement. Everyone hears the same message. Individual questions need another route."),
    ("Automated outbound conversations", "With permission, initiate a reminder and ask whether an appointment still works. Define opt-outs, calling hours and escalation before launch."),
    ("Inbound AI Receptionist", "A caller asks for a booking in their own words. The assistant collects preferences and passes exceptions to staff. Choose this for repeated incoming questions."),
    ("AI Cloud PBX", "Combine answering with staff extensions, keypad menus and outbound workflows. Both directions share AI minutes. Budget separately for setup and carrier costs."),
]
GUIDANCE = [
    ("1. Size your plan", "Count calls for a typical week and include busy days. A 65-second AI call consumes two minutes. Starter covers 100 such calls per prepaid cycle. Review peak simultaneous calls separately."),
    ("2. Check the number", "Share your business number and carrier. Confirm SIP compatibility, approvals, forwarding fees and fallback routing before switching. A shared destination alone cannot reliably identify the business originally dialled."),
    ("3. Write the greeting", "Introduce the assistant as AI. Provide branch hours, approved answers, languages, topics to decline and the minimum callback information. Agree what happens when the caller asks for a person."),
    ("4. Test before switching", "Try a routine question, an unknown request and an unavailable extension in Urdu and English where configured. Confirm the transfer reaches staff or a callback request reaches the agreed queue. Approve a fallback number."),
    ("5. Review billing", "Unused minutes expire after 30 days. Ask about prepaid top-ups before you run low. Confirm renewal, upgrade timing, cancellation, refunds, support hours and any custom charges in writing before paying."),
    ("6. Resolve a missed transfer", "Check business hours, remaining minutes and whether the destination extension answers directly. Report the time, time zone and failed step to support. Omit caller details and recordings."),
]
TRUST = [
    ("Recording and privacy", "Before enabling recording, agree the notice and consent process, who can replay calls, storage location, retention and deletion. Ask which providers process audio and how to request access or removal."),
    ("Human review", "AI can mishear names, dates and amounts. Repeat key details and have staff approve bookings, payments and sensitive decisions. Never request passwords, PINs or one-time codes."),
    ("Technical checklist", "For Cloud PBX, verify SIP registration, concurrent channels, IVR routes and busy or offline behaviour. For wCRM, agree field mapping, staff permissions and failed handoff alerts. Confirm custom integration costs separately."),
]

def front():
    return f"""<div class="conversation">
    <span class="eyebrow">Sample call · Dental clinic</span>
    <p><b>Caller</b> Do you have an evening appointment?</p>
    <p><b>AI Receptionist</b> Which evening works for you? I can ask reception to confirm a time.</p>
    <p><b>Next step</b> Staff check availability and call back.</p>
    <a href="#demo">▶ Watch the platform walkthrough</a></div>"""


def sales():
    return f"""<section class="cta"><h2>Try a call from your business</h2>
    <p>Bring one common question and one that needs a person. Ask our team to demonstrate both.</p>
    <div class="actions"><a class="button light" href="{escape(DEMO)}">Request a live AI Receptionist demo</a>
    <a class="button light" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Chat on WhatsApp</a>
    <a class="button light" href="tel:{PHONE}">Call sales</a></div></section>"""


def testimonial(quote, attribution):
    return f'<blockquote><p>{escape(quote)}</p><footer>{escape(attribution)}</footer></blockquote>'


def customer_stories(records=()):
    """Pass only publication-cleared fields. Keep consent and evidence off the public site."""
    from datetime import date
    stories = []
    for record in records:
        if record.get("approved") is not True:
            continue
        fields = ("context", "problem", "solution", "deployment", "results", "product")
        if not all(record[key].strip() for key in (*fields, "quote", "attribution")):
            raise ValueError("Incomplete customer story")
        published = date.fromisoformat(record["published"])
        details = "".join(f"<dt>{key.title()}</dt><dd>{escape(record[key])}</dd>" for key in fields)
        stories.append(f'<article><h3>{escape(record["product"])}</h3><time>{published}</time>'
                       f'<dl>{details}</dl>{testimonial(record["quote"], record["attribution"])}</article>')
    if not stories:
        return ""
    return '<section class="section"><h2>Customer deployments</h2>' + "".join(stories) + '</section>'
