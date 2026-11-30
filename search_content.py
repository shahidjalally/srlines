"""Landing page copy for distinct commercial and navigational search intents."""

LOGIN = "products/wcrm-login.html"
LOCAL = "services/software-house-sadiqabad.html"
JHELUM = "whatsapp-chatbot-services-jhelum.html"
ECOMMERCE = "whatsapp-crm-for-ecommerce.html"

INBOX = "products/unified-inbox.html"
WIDGET = "services/website-chat-widget.html"
AUTOMOTIVE = "industries/automotive.html"

PAGES = {
    INBOX: (
        "Unified Inbox for WhatsApp, Instagram and Messenger",
        "Evaluate wCRM for managing WhatsApp, Instagram and Messenger conversations in one team inbox with lead capture and assignment.",
        [
            ("What a unified inbox gives managers", "Use one queue to see incoming customer chats, their owners and what still needs a reply. Preserve the source channel and conversation context when assigning work. Agree which teams and supervisors can view each inbox."),
            ("From a course enquiry to an enrolment follow-up", "Capture the course, preferred intake and callback details with consent, route the enquiry to admissions and create a follow-up task. Keep a lead record that staff can update after a call or booking."),
            ("How to compare inbox platforms", "Trial the same enquiry on WhatsApp, Instagram and Messenger. Test replies, duplicate contacts, manager visibility, role-based access and transfer to a specialist. Check channel permissions, pricing and data export on the plan you would buy."),
        ],
        [("Can one team reply to WhatsApp, Instagram and Messenger?", "An omnichannel inbox can connect these channels subject to account permissions and channel rules. Test connections and replies on each account before switching the team over.")],
        [("Discuss a wCRM demo", "/contact.html?service=wcrm-demo"), ("Explore wCRM", "/products/wcrm.html"), ("WhatsApp lead assignment", "https://blog.srlines.net/posts/whatsapp-lead-assignment/")],
        "/products/wcrm.html#software",
    ),
    WIDGET: (
        "Website Chat Widget and Lead Capture Integration",
        "Plan an embedded website chat widget, WhatsApp button or lead form connected to your team’s CRM.",
        [
            ("Choose an embedded chat widget or a WhatsApp button", "An embedded widget lets visitors message from the page. A WhatsApp button opens WhatsApp through a click-to-chat link. Choose based on where your team replies, what visitors need to install and how you handle after-hours enquiries."),
            ("Add chat to your website", "Place the approved widget snippet in the site template or use your CMS integration. Check mobile layouts, keyboard controls, loading time and behavior if the script cannot load. Publish a contact fallback and review what data the widget sends before going live."),
            ("Capture useful lead details", "Start with a clear request and only the fields needed for follow-up. Map the source page and campaign parameters into the CRM where consent and configuration allow. Use AI to suggest a summary or route, and let staff correct uncertain classifications."),
        ],
        [("Can a chatbot button send a visitor to a person?", "Configure a clear handoff to an agent and pass along the conversation context. Test both business-hours and after-hours behavior.")],
        [("Discuss website chat integration", "/contact.html"), ("Unified team inbox", "/" + INBOX), ("Custom website development", "/services/website-development.html")],
        "/#organization",
    ),
    AUTOMOTIVE: (
        "WhatsApp for Dealerships and Automotive Aftersales",
        "Plan WhatsApp booking, service reminders and workshop follow-up with CRM routing for dealerships and automotive service teams.",
        [
            ("Use WhatsApp from booking to vehicle pickup", "Route service enquiries by branch. Collect a service reason and preferred time, then confirm only after the booking system accepts it. Send a reminder from the confirmed job and route rescheduling replies to a service adviser."),
            ("Try an AI-assisted dealership flow", "Ask whether a customer needs sales, a test drive, parts or service. Let the assistant collect basic context and hand over warranty, pricing and technical questions to staff. Keep personal and vehicle details proportionate to the task."),
            ("Measure the aftersales pilot", "Test a missed reply, an unavailable slot, a cancelled appointment and a reminder retry. Track confirmations, changes completed by staff and time to first useful reply. Keep service notifications and marketing offers on separate permission rules."),
        ],
        [("Can WhatsApp remind drivers about automotive service appointments?", "Yes. An opted-in customer can receive an eligible reminder from a confirmed workshop booking. Use an appropriate approved template where required and route cancellation or rescheduling to the workshop team.")],
        [("Discuss an automotive workflow", "/contact.html?service=wcrm-demo"), ("Appointment and service reminder guide", "https://blog.srlines.net/posts/whatsapp-appointment-reminders/"), ("Unified team inbox", "/" + INBOX)],
        "/products/wcrm.html#software",
    ),
    LOGIN: (
        "wCRM Login and Workspace Access",
        "Open the official SRLINES wCRM portal and find the right next step if you need an invitation or help signing in.",
        [
            ("Open your wCRM workspace", "Go to the official wCRM portal at crm.srlines.net. If your company provided a workspace link or invitation, use that link and the email address your administrator invited."),
            ("Check your account access", "If you cannot see your inbox or pipeline after signing in, ask your workspace administrator to check your team membership and permissions. If an invitation has expired, ask for a fresh one."),
            ("Find the mobile app", "Use the official Google Play listing for the Android app. Contact SRLINES if your organization needs a new workspace, onboarding or a product demonstration."),
        ],
        [
            ("Where do I log in to wCRM?", "Open crm.srlines.net in your browser or follow the workspace link your organization provided."),
            ("Can I send my password to support?", "Keep passwords and one-time codes private. Share the workspace address and a description of the error with your administrator or SRLINES support."),
        ],
        [("Open official wCRM portal", "https://crm.srlines.net/"), ("Explore wCRM", "/products/wcrm.html"), ("Official Android listing", "https://play.google.com/store/apps/details?id=net.srlines.wcrm")],
        "/products/wcrm.html#software",
    ),
    LOCAL: (
        "Software House and Developers in Sadiqabad",
        "Find SRLINES in Sadiqabad, Punjab, for custom business software, web and mobile development, and CRM integration.",
        [
            ("Where to find SRLINES", "SRLINES is based in Umer Town, Sadiqabad, District Rahim Yar Khan, Punjab 64350. Call +92 311 110 1966 before visiting to confirm availability or arrange a remote consultation."),
            ("Business software we can scope", "Bring a workflow such as retail order handling, customer support, stock reconciliation or field data entry. We can assess whether it fits an existing CRM integration, a web application or a dedicated mobile app."),
            ("What to bring to a developer consultation", "Describe who uses the system, where the data lives, what the current process costs in time, and which reports or approvals matter. For a retail project, include a sample product and order lifecycle."),
        ],
        [
            ("Is SRLINES an SMC private limited company?", "The legal name is SRLINES SOFTWARE HOUSE (SMC-PRIVATE) LIMITED. SMC means single-member company. The credentials page links to the SECP incorporation verification for UCIN 0226235."),
            ("Can we start a project remotely?", "Yes. Share the workflow, platforms and goals through the contact page so the team can review the scope and arrange a discussion."),
        ],
        [("Contact the Sadiqabad team", "/contact.html"), ("Explore software development services", "/services/index.html"), ("Verify company credentials", "/credentials.html")],
        "/#organization",
    ),
    JHELUM: (
        "WhatsApp Chatbot Services for Businesses in Jhelum",
        "Plan a WhatsApp chatbot for a Jhelum business with official Cloud API onboarding, team routing and a human handoff from SRLINES.",
        [
            ("Start with one local enquiry workflow", "A Jhelum retailer can collect a product enquiry and send it to the sales queue. A workshop can gather the preferred appointment day and let staff confirm the booking. Define a human handoff for exceptions before automating responses."),
            ("Connect the official WhatsApp Business Platform", "Bring your business portfolio, phone-number ownership details and the CRM or inbox your team already uses. Scope number onboarding, approved outbound templates, customer opt-in and the handoff before a rollout."),
            ("Test bilingual and after-hours enquiries", "Test Urdu, Roman Urdu and English wording, unanswered enquiries, duplicate messages and a request for a person. Record whether each test reached the right queue and kept the original conversation context."),
        ],
        [
            ("Does SRLINES serve businesses in Jhelum?", "SRLINES can discuss remote WhatsApp chatbot setup and integration for Jhelum businesses from its Sadiqabad base."),
            ("Can the chatbot assign leads to staff?", "The implementation can route enquiries to a shared inbox or queue using agreed signals, such as the enquiry type or the team on duty. Confirm the routing rules and escalation path during scoping."),
        ],
        [("Discuss a chatbot workflow", "/contact.html?service=wcrm-demo"), ("WhatsApp API onboarding in Pakistan", "/best-whatsapp-api-provider-pakistan.html"), ("Explore the wCRM shared inbox", "/products/wcrm.html")],
        "/products/wcrm.html#software",
    ),
    ECOMMERCE: (
        "WhatsApp CRM for Ecommerce and Cart Recovery",
        "Connect ecommerce events to a WhatsApp team inbox for cart recovery, order updates and two-way customer support.",
        [
            ("What a WhatsApp ecommerce CRM connects", "A store event starts an agreed workflow, the messaging platform sends an eligible update, and the shared inbox gives staff the order context when the customer replies. Shopify, WooCommerce and a custom storefront can have different event and permission requirements."),
            ("Recover a cart after checkout starts", "Use a checkout event tied to a known, opted-in customer. Wait for a defined period, check whether the order completed, and suppress the reminder if it did. Deduplicate retries and add an opt-out route. Use the appropriate approved template when required."),
            ("Handle order changes and replies", "Separate order confirmations, dispatch notices and support conversations from promotions. Route address corrections and payment problems to staff with an order reference. Keep payment details out of chat and direct customers to your normal checkout."),
            ("Confirm cash on delivery and handle returns", "For a Pakistan COD store, show the final payable amount, shipping window and return terms before dispatch. Confirm the order and address with the opted-in buyer and give staff a clear queue for exceptions. Record the return reference and status in the store rather than asking customers to repeat their story."),
            ("Pilot before scaling", "Test order completion before reminder time, two devices on the same account, repeat events and customer replies. Compare completed orders with a holdout group and review opt-outs alongside recovered revenue."),
        ],
        [
            ("Can viewing a product trigger a WhatsApp message?", "A view can become a workflow event when the storefront can associate it with an eligible, opted-in contact. Anonymous views lack a recipient, and outbound messaging must follow the applicable template rules."),
            ("Which platforms can handle cart recovery and order updates together?", "Evaluate a WhatsApp CRM with a shared inbox and store connector, or combine the WhatsApp Cloud API with an event integration and your existing CRM. Test both outbound triggers and assignment of customer replies."),
        ],
        [("Discuss an ecommerce integration", "/contact.html?service=wcrm-demo"), ("Shopify and WhatsApp integration", "/shopify-whatsapp-integration-pakistan.html"), ("WooCommerce WhatsApp plugin", "/products/wcrm-woocommerce.html"), ("Branded Shopify mobile app", "/products/shopify-mobile-app.html")],
        "/products/wcrm.html#software",
    ),
}
