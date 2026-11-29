# Website review and release notes

**Date:** November 29, 2026  
**Release:** `production-2026-11-29-v13-partners-accessibility`  
**Asset version:** `20261129v13`  
**Delivery status:** Updated source package prepared and validated; this release has not been published by the website review task.

## Outcome

This release refines the existing NGB site, preserving its blue visual identity, dental-focused headline, slogan, service-plan structure, business contacts, and integrations. It adds relevant partner recognition, clearer service boundaries, better inquiry paths, and accessibility improvements without introducing a framework or a new hosting dependency.

The source covers the homepage, booking, privacy, terms, accessibility, and 404 pages. See [DEPLOYMENT.md](DEPLOYMENT.md) for upload and rollback instructions.

## Implemented changes

| Area | What changed and why |
| --- | --- |
| Partner recognition | Added a compact “Technology partners” section with the original Dell Authorized Partner and generic Fortinet Advocate Partner artwork. Each has a practical hardware/security description; NGB remains the primary brand. |
| Audience and marketing | Kept the dental IT headline and added concise support for healthcare offices and small businesses. Updated audience, About, metadata, and shared footer wording to match. No invented customers, testimonials, certifications, or results were added. |
| Plan comparison | Clarified business-hours review and escalation across all plans, with priority as the distinction. Backup management now explicitly covers enrolled systems; sample restore tests are distinguished from a full recovery exercise. Subscription, storage, retention, and major-recovery scope remain explicit. |
| Backup questions | Explained customer-held subscriptions with NGB administration versus an NGB-supplied managed service, with the agreement defining access, costs, export, and offboarding. Added a scoped explanation of local/cloud backup options. No unapproved backup vendor or fixed recovery guarantee is asserted. |
| Quote and contact flow | The booking dialog shows the chosen plan and asks visitors to mention it in their booking notes; it does not silently pass unsupported parameters to Microsoft. The written-inquiry alternative preselects that plan and preserves existing form entries. A visible warning discourages patient records, passwords, and payment details; a Privacy Policy link sits with the form. |
| Accessibility and layout | Improved keyboard focus and menu/dialog behavior, mobile layouts, text enlargement, SVG attributes, and labels. Added an Accessibility page with direct assistance routes and clear third-party limitations. |
| Privacy | Described the actual roles of Formspree, hCaptcha, Microsoft Bookings, hosting providers, and external links. Explained that verification can load before a message is submitted. |
| Search metadata | Preserved the dental search focus, updated descriptions and sitemap, and used `Organization` structured data instead of a local-business/storefront assumption. The address remains a mailing contact; no walk-in office is claimed. |
| Deployment and maintenance | Added `scripts/build_site.py` for an explicit public-file build, retained the pinned GitHub Pages workflow, and refreshed release identifiers. Superseded July/v7/v9 guides and the old compatibility report were removed from this package. |

The business phone **(804) 460-9640**, email **info@nexgenbinary.com**, mailing address, sales hours, and existing form/booking destinations are preserved. Automated monitoring is not described as round-the-clock staffed response. After-hours response remains subject to the service agreement.

## Partner-logo decision

The release uses the supplied original files, copied to descriptive website asset names:

| Supplied artwork | Website asset | Decision |
| --- | --- | --- |
| `DT_AuthorizedPartner_Blue.png` | `assets/partners/dell-authorized-partner-blue.png` | Included, complete and unaltered. |
| `fortinet-engage-partner-program-advop-logo-rgb-black-red.png` | `assets/partners/fortinet-engage-advocate-partner.png` | Included as the generic Advocate Partner badge. |
| `fortinet-engage-partner-program-advop-i-logo-rgb-black-red.png` | None | Omitted because it adds an Integrator business-model designation. |

Keep the badges displayed while NGB holds the corresponding active authorization. Update or remove them when status or permitted artwork changes. No partner-directory verification or executed agreement was obtained in this review; the release uses the badges supplied by the owner. Partner status must not be described as a security certification, customer testimonial, or vendor endorsement of all NGB services.

The Dell artwork retains its full container and white background, with adequate clear space and a displayed width above the 171-pixel minimum. Both logos retain native colors and proportions, with trademark attribution on the page. The Fortinet red belongs to that vendor’s mark and is intentionally preserved. Keep private portal PDFs, account exports, and credentials out of the public repository.

Sources: [Dell trademarks](https://www.dell.com/en-us/legal/lp/trademarks), [Dell partner brand guidelines](https://www.delltechnologies.com/asset/en-us/solutions/business-solutions/briefs-summaries/partner-brand-guideline.pdf), [Dell partner-logo terms](https://www.delltechnologies.com/partner/en-us/partner/partner-logo-terms.htm) (also supplied as a PDF), and [Fortinet trademark guidelines](https://www.fortinet.com/corporate/about-us/contact-us/fortinet-trademark-guidelines).

## Verification performed

| Check | Observed result |
| --- | --- |
| Source validator | Passed on the final source: six HTML pages, 17 native phone links, 13 NGB logo references, 93 local anchors, and 28 ARIA references checked. These are the validator’s check counts, not an accessibility-conformance score. |
| JavaScript and build | `node --check assets/site.js` passed. The clean builder produced 24 public files; `python3 scripts/validate_site.py _site --clean` passed. |
| Responsive layout | No horizontal overflow observed at widths 320, 360, 390, 768, 920, 921, 1080, 1081, and 1280 CSS pixels. Partner spacing and desktop/mobile plan consistency were checked. |
| Text enlargement | Checked at 200% text size at widths 390 and 1280; identified clipping was corrected. This is not a claim that every browser zoom/device combination was tested. |
| Navigation and dialogs | Mobile keyboard menu opening/closing and focus behavior, modal Escape and opener-focus restoration, and back-to-top focus were checked. |
| Quote and inquiry | All three plan quote paths and transfer of the selected plan into the written inquiry were checked. |
| Contact validation | Required name, email, and message errors and focus behavior were checked. Compact hCaptcha rendered at 158 × 138 pixels within the 320-pixel viewport without overflow. No challenge was interacted with and no form was sent. |
| JavaScript-disabled fallback | Native navigation/details and direct booking alternatives were checked. The form still requires third-party verification; phone and email remain alternatives. |
| Supporting pages | Accessibility and Privacy layouts checked at 320 pixels without horizontal overflow. Booking-page Terms and Accessibility paragraphs rendered with correct separation. |
| Existing production booking | Microsoft Bookings successfully loaded inside the existing live-site modal and showed the “Complimentary IT Consultation,” 20-minute duration, phone/Teams/no-preference choices, and available Eastern Time slots. No appointment was booked. |

The local preview could not load the external booking frame, while the same booking URL loaded on the existing production site. This was treated as a preview limitation, not a confirmed production failure. The updated package preserves that destination and its separate-tab fallback.

Selected solid-color contrast calculations included body text 6.93:1, muted text 5.18:1, headings 12.46:1, primary-button text 9.45:1, error text 6.57:1, success text 5.41:1, audience text 7.72:1, partner attribution 9.61:1, and input borders 3.14:1. These checks cover selected palette pairs, not every rendered state, gradient, image, or third-party widget. Exact colors and results are in [VERIFICATION-2026-11-29.json](VERIFICATION-2026-11-29.json).

**Limits:** No real Safari or Firefox device matrix, physical-device certification, complete screen-reader audit, measured Lighthouse score, delivered-message confirmation, appointment confirmation, current DNS audit, search-indexing result, or live deployment of this release is claimed. The checks are useful evidence, not a guarantee of universal compatibility or formal accessibility conformance.

## Accessibility approach

Accessibility improvements are built into the page: structure, labels, focus, keyboard behavior, readable layouts, reduced motion, and direct assistance. A separate accessibility overlay is not needed for these changes. No widget or automated score establishes conformance; W3C states that tools alone cannot determine accessibility and that human evaluation is also needed. [W3C accessibility-evaluation overview](https://www.w3.org/WAI/test-evaluate/).

The Accessibility page describes available help and ongoing improvements rather than claiming certification. The public website and booking notes are not a route for patient records. No blanket HIPAA-compliance or guaranteed-security claim was added.

## External follow-up actions — not performed

1. **Search Console:** Verify the domain property, submit `https://nexgenbinary.com/sitemap.xml`, and inspect the deployed canonical homepage. Request indexing where appropriate and review status; repeated requests do not accelerate crawling. Neither a sitemap nor a request guarantees inclusion. [Google recrawl guidance](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl) and [sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).
2. **Google Business Profile:** Confirm accurate name, phone, website, categories, customer-facing hours, and service area. Do not treat the mailing address as an eligible storefront without verifying real operations there. A virtual/mailbox address is not eligible merely because mail is received; a service-area business should hide its address where required. No Business Profile settings were changed. [Google business-representation guidelines](https://support.google.com/business/answer/3038177?hl=en).
3. **Genuine reputation:** Request honest feedback from real customers without payment or incentives. Use authentic, permitted team/work photos and only substantiated case studies, with customer information protected. Do not manufacture testimonials or review markup. [Google local-visibility guidance](https://support.google.com/business/answer/7091?hl=en) and [fake-engagement rules](https://support.google.com/contributionpolicy/answer/7400114).
4. **Provider accounts:** Confirm actual Formspree recipients and domain restrictions, hCaptcha allowed hostnames, and Bookings availability. Verify receipt of an owner-submitted test inquiry after deployment. Keep the published response expectation and hours aligned with operations.
5. **DNS and email:** Preserve working Pages/custom-domain/HTTPS and Microsoft 365 settings. No current record inventory was reviewed. If an email-authentication review is needed, inspect the live configuration before adding or tightening SPF, DKIM, or DMARC; old screenshots do not establish current status.

Keep the visible FAQs for visitors, but do not promise FAQ rich results. Google’s current changelog says the feature stopped appearing on **May 7, 2026**, and its documentation was removed on **June 15, 2026**. [Google Search documentation updates](https://developers.google.com/search/updates). Future search improvements should use useful original service content and genuine business evidence, not duplicate city pages or ranking guarantees.
