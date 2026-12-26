# Receptionist release checks

Build with `python build_site.py`. Run `python tests/validate_site.py` and optionally `python tests/buying_browser.py` with Playwright and Chromium installed. The browser test intercepts requests and serves local files only. Do not submit test leads to sales.

## Acceptance evidence

The starting revision 0a2a82c passed validation with 82 canonical pages. The new build passes with 86. Added the calling comparison, setup guide, diagnostic labs and small business pages. The validator checks five sitemaps, local assets and destinations, crawler access, JSON-LD references and offer totals. The external blog link remains on the homepage. Partner listings retain individual numbers.

The inbound calculator reads generated allowances from voice_content.plans. Its default estimate is 10 calls × 2 rounded minutes × 25 days × 80% = 400 minutes. At zero AI share it recommends no plan. Above 2,500 minutes it directs buyers to a consultation. Actual per-call rounding can differ. Both pricing tables work without the calculator.

The desktop and mobile screenshots show local Chromium with external resources blocked. Check [before](before-1440.webp), [after](after-1440.webp) and [estimate](estimate-1440.webp). Mobile views show [before](before-390.webp), [after](after-390.webp) and [estimate](estimate-390.webp).

The home hero removes a 140 KiB diagram request. Uncompressed HTML changed from 29,425 to 31,193 bytes, JS from 4,938 to 7,197 and CSS from 19,824 to 21,279. These sizes do not establish real-world latency. The calculator uses native numeric fields, visible labels, keyboard submission and a status region. The navigation dropdown scrolls in short windows. Browser checks cover mobile navigation, invalid form focus, demo intent, plan selection and viewport overflow.

NOT TESTED live carrier routing, third-party delivery, WhatsApp account ownership, YouTube playback, pixel receipt, live form submission, external search indexing, assistive technology and Lighthouse. External access was restricted and no live leads were sent. Lighthouse was unavailable.

## Measurement and content maintenance

Existing pixel custom events use fixed names. receptionist_view and pricing_view fire on page load. inbound_estimate fires on valid estimate submission. package_select fires on a recommendation click. demo_open measures walkthrough links, demo_request measures the request link, consultation_click measures consultation links and call_click measures telephone links. Existing click2whatsapp measures WhatsApp links. Only wcrm:form-success triggers lead_created. Link clicks do not establish attendance or sales. There is no approved call audio to track.

Keep the signed release and substantiation outside this publicly served repository. Pass only approved public copy to buying.customer_stories. Required fields are approved (boolean true), product, context, problem, solution, deployment, results, quote, attribution and published (ISO date). Review the customer’s exact attribution and metrics before adding records. Leave empty when no such evidence exists.

## Release and rollback

Review the generated pages alongside their generators. After authorised merge follow [Pages deployment](../pages-deployment.md). Test new routes, phone, pricing, menu, form delivery using an approved test account, video and crawler files on the custom domain. Verify live analytics consent and events without customer data. To roll back, revert the merged PR through a reviewed revert PR, confirm Pages rebuilt and repeat checks on the original routes. No migrations or DNS changes.

## Customer directory

The [desktop directory](directory-1440.webp), [mobile directory](directory-390.webp), [homepage customer section](references-1440.webp) and [mobile customer section](references-390.webp) use the same public records in customers.py. This directory identifies general customers. Product relationships, quotations, ratings and brand assets have separate publication controls. Keep all unreleased information outside this repository, including assets that the renderer would skip. Never put raw feedback, permission forms, contract details or unapproved values in a public record.

Run `python tests/customers_test.py` after generation. The browser suite now checks six widths from 320 to 1440 and the directory's tab order. The validation workflow runs on pull requests and pushes to the commercial transformation branch with read-only contents access and no deployment job. Before release check the directory links and card layout, the unchanged price tables and the existing deployment checklist.
