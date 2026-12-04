# NexGen Binary website review and replacement release

**Date:** December 4, 2026  
**Release:** `production-2026-12-04-v14-brand-footer`  
**Asset version:** `20261204v14`  
**Source:** owner-supplied `site-public-main(5).zip` and two screenshots  
**Delivery:** replacement files for the existing GitHub Pages repository; not deployed by this task

## Result

The slogan is now independent of the logo, and the footer attribution uses the full available content width. Additional browser testing identified and corrected text-enlargement overflow. The existing business offerings, contacts, partner artwork, quote paths, booking destination, and contact integration remain intact.

The review covered all six HTML pages, shared CSS/JavaScript, service-plan data and renderer, metadata/structured data, local links, and deployment/validation scripts.

## Corrections made

### Independent slogan

Each original header placed `Virginia's Trusted IT Partner` inside the logo link, with a column layout and only a three-pixel gap. That created the appearance of a combined logo.

Every page now has a separate slogan paragraph in its own full-width strip below the logo/navigation row. A fine border and distinct background separate the areas. The slogan is selectable, searchable HTML text, outside the logo link and navigation. It is not embedded in the image or treated as a heading.

The logo artwork and proportions remain unchanged. The main header row was shortened to offset the added strip. Normal header heights are approximately 114px on desktop, 110px on tablet, and 102px on phone-sized layouts. The existing header script measures the complete header as text wraps; no fixed height clips the slogan.

### Footer attribution

The original attribution paragraph had `max-width:1040px`, while the outer content container could reach 1240px. The extra restriction explains the unused space in the screenshot.

The paragraph now uses the full footer content width. Its wording and normal 13px type are unchanged. It occupies one line at the measured 1277px, 1280px, and 1440px desktop widths. Smaller screens and enlarged text wrap naturally, without truncation or hidden overflow. This follows the intent of [W3C reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow): text should remain usable when available width changes.

### Enlarged text and narrow layouts

At 320px with the root font doubled from 16px to 32px, original single-column grids expanded to their content's minimum width. Long supporting-page labels and a no-wrap phone number introduced related overflow or clipping risks.

Targeted changes let affected hero, trust, service, coverage, project-heading, and About content shrink and wrap. Relevant tracks use `minmax(0,1fr)`; text containers can shrink; long labels can break when required; and phone text can wrap on narrow layouts. The phone destination is unchanged. All six pages subsequently fit the tested 320px viewport with 200% root text without document-level horizontal scrolling.

### Upload and release consistency

- All six pages use the new asset version to reduce stale styling after upload.
- Both validators recognize the slogan outside the logo link. The source validator also requires it to be a direct child of the site header.
- Root `static.yml` was a stale reference copy whose inline build omitted the Accessibility directory. It now matches the correct `.github/workflows/static.yml`, which invokes `scripts/build_site.py`.
- README and deployment instructions explain replacement upload paths, folder merging, verification, and rollback.
- Sitemap modification dates retain November 29, the prior substantive content update. A cosmetic release number should not mechanically reset every page's content-modification date. See [Google's sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

## Design and marketing review

The current navy/blue identity, typographic hierarchy, section spacing, high-resolution logos, and mobile plan cards provide a coherent foundation. Dental IT across Virginia remains the main positioning, with healthcare offices and small businesses as additional audiences.

The site offers relevant actions: request a consultation, compare plans, request a quote, discuss a project, call, or write. Standard remains the single recommended plan. Public pricing remains custom-quoted. Desktop and mobile plan content comes from the same JSON source and passes the parity check.

Existing service boundaries remain useful and explicit:

- Automated monitoring is distinguished from staffed response hours.
- Backup management covers enrolled systems and agreed scope.
- Sample restore tests are distinguished from a complete recovery exercise.
- Subscriptions, storage, retention, major recovery work, hardware, and projects are separately scoped unless included.
- After-hours response, warranty coordination, and loaners depend on coverage and availability.

No fabricated reviews, customer counts, certifications, recovery guarantees, or blanket healthcare-compliance claims were introduced. The content review checks for obvious inconsistencies and unsupported new claims; it is not a legal opinion. The [FTC's advertising principles](https://www.ftc.gov/business-guidance/advertising-marketing) call for truthful, nondeceptive, evidence-based claims.

### Partner artwork

The Dell Authorized Partner and Fortinet Engage Advocate Partner assets and attribution remain intact. Earlier documentation identifies them as owner-supplied. Current partner entitlement and contractual permission were not independently verified in vendor accounts.

No official Microsoft partner badge is present in the attachment. A future addition should use the artwork available to NGB in Partner Center's Logo Builder for its actual membership/designation. [Microsoft's documentation](https://learn.microsoft.com/en-us/partner-center/benefits/mpn-logo-builder) explains that available logos align with membership and attained designations.

## Search visibility

| Area | Source finding |
| --- | --- |
| Titles and headings | Homepage title and H1 consistently describe dental IT support and managed services across Virginia. Each page has one H1. |
| Descriptions and sharing | Page descriptions and social metadata are present; the existing social image is retained. |
| Canonicals | Page canonical URLs consistently use the production domain. The 404 omits a canonical. |
| Index controls | Homepage and policy pages permit indexing. Booking and 404 retain intentional noindex settings. |
| Sitemap and robots | The four indexable pages appear in the sitemap; robots points to it. |
| Structured data | Organization, WebSite, and WebPage JSON-LD parses and agrees with visible business details. No invented rating markup is present. |
| Links and identity | Local anchors, references, IDs, phone, mailing address, hours, and logo references pass the source checks. |

A broad keyword rewrite or extra city pages was not warranted for this repair. [Google Search Essentials](https://developers.google.com/search/docs/essentials) emphasizes helpful content, descriptive titles/headings, crawlable links, and appropriate structured data. [Organization markup](https://developers.google.com/search/docs/appearance/structured-data/organization) can clarify business identity; it does not establish ranking or local-business eligibility.

Search Console ownership, crawl/index status, backlinks, real-user performance, Business Profile settings, and rankings cannot be established from this ZIP. No indexing result, ranking gain, or Lighthouse/PageSpeed score is claimed.

## Verification

### Browser checks

These checks used Chromium and same-origin preview frames at controlled CSS widths. Text enlargement used a 32px root font. This is layout evidence, not a physical-device matrix or a test of every browser zoom mode.

| Test | Observed result |
| --- | --- |
| Homepage at 320, 360, 390, 768, 920, 921, 1080, 1081, 1277, 1280, 1440px | No document-level horizontal overflow after corrections. |
| Attribution at 1277, 1280, 1440px with normal text | One line using the available content width. |
| All six pages at 320px with 200% root text | No document-level horizontal overflow after corrections. |
| Header structure | Slogan is outside the logo link on every page. |
| Mobile menu at 320px with enlarged text | Opens below the complete header; fits the tested frame; Escape closes it and restores toggle focus. |
| Desktop Standard quote | Dialog shows the correct plan. Written-inquiry link selects Standard and focuses Name. |
| Mobile Essentials quote | Correct plan opens; Escape closes the dialog and returns focus to its opener. |
| Empty contact form | Required Name, Email, and Message errors appear; focus moves to Name. No inquiry was sent. |
| No-JavaScript fallback at 320px | Six navigation links remain visible; direct booking URLs remain present; no horizontal overflow. |
| Visual inspection | Updated desktop header, hero, footer, and phone layout inspected. |

Existing reduced-motion/forced-colors rules, visible focus, skip link, field labels, table headers, mobile disclosures, and iframe titles remain present. Selected contrast calculations are body-on-white 6.93:1, brand-blue-on-white 9.45:1, and attribution-on-navy 9.61:1; these are representative palette checks, not every state or embedded widget.

### Source, build, and replacement checks

- Source validator: six HTML pages, 17 telephone links, 13 NGB logo references, 93 local anchors, and 28 ARIA references checked.
- Desktop/mobile service-plan parity passes as part of source validation.
- JavaScript syntax and Python script compilation pass.
- The clean build contains the intended 24 public files and excludes repository documentation and scripts.
- The replacement ZIP is overlaid on a fresh copy of the original archive, then checked with the source/build validation commands. Detailed results are in `VERIFICATION-2026-12-04.json`.

### Verification limits

The reported layout defects and observed text-enlargement issues are resolved in the tested conditions. This does not certify universal compatibility, full WCAG conformance, legal compliance, or search placement. [W3C notes that tools alone cannot determine accessibility conformance](https://www.w3.org/WAI/test-evaluate/).

No real inquiry, CAPTCHA challenge, appointment, email, deployment, or external account change was completed. Provider delivery, production CAPTCHA hostname settings, Bookings availability, and the actual GitHub deployment require live confirmation. The Microsoft calendar was not validated end to end in the preview; its existing destination and separate-tab alternative remain available.

## After upload

1. Confirm GitHub's Build and Deploy jobs succeed, then check the live header and footer.
2. Send one owner test inquiry and confirm receipt. Open live Bookings to check availability and timezone.
3. If not already configured, verify the domain in Search Console, submit the existing sitemap, and inspect the deployed homepage.
4. Keep partner authorization, business hours, and actual coverage aligned with the public copy.

See [DEPLOYMENT.md](DEPLOYMENT.md) for upload and rollback steps. Earlier repository reports are historical and do not prove current settings or this release's verification.
