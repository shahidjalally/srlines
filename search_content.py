"""Landing page copy for distinct commercial and navigational search intents."""

LOGIN = "products/wcrm-login.html"
LOCAL = "services/software-house-sadiqabad.html"
JHELUM = "whatsapp-chatbot-services-jhelum.html"
ECOMMERCE = "whatsapp-crm-for-ecommerce.html"

PAGES = {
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
