# NexGen Binary font update

Release: `production-2026-12-04-v15-typography`  
Shared asset cache version: `20261204v15`  
Prepared: December 4, 2026

## Upload

This is an incremental update for the website after the v14 slogan/footer files were uploaded.

1. Extract `NGB_Website_Font_Update_2026-12-04.zip`.
2. Upload the extracted files and folders into the **existing repository root**, replacing matching files and merging folders. Preserve every path, especially `assets/fonts/`. Keep existing files that are not in this ZIP.
3. Commit the update and let the existing GitHub Pages workflow finish successfully.
4. Refresh the published site. The updated asset version requests the new stylesheet. If an already-open tab still looks unchanged, reload it with the browser's cache bypass shortcut.

Do not upload the ZIP itself, place the contents in an extra parent folder, or replace the entire existing assets folder with the smaller folder in this patch.

## Design changes

- **Manrope** for headings: a contemporary, restrained geometric style that fits the technology branding. Heading weights, tracking, and line heights are tuned for hierarchy and comfortable wrapping.
- **Source Sans 3** for paragraphs, navigation, forms, and buttons: open letterforms and a compact interface-oriented design that keeps longer text easy to scan.
- Body text remains at the existing base size, with slightly more line spacing. The service-plan titles and control weights are adjusted to suit the new families.
- All six pages share the same fonts. The logo artwork stays intact. The slogan remains in its separate header strip, and the footer attribution retains its full available width and responsive wrapping.

## Loading and included files

The fonts are served by the website itself. Two unmodified Latin variable WOFF2 files total **53,404 bytes**. Each page preloads both fonts; `font-display: swap` and system fallback stacks keep text available while fonts load. This update introduces no runtime request to Google Fonts or another font provider.

The ZIP contains **17 files**:

| Files | Purpose |
| --- | --- |
| `index.html`, `404.html`, `book/index.html`, `privacy/index.html`, `terms/index.html`, `accessibility/index.html` | Local font preloads and updated asset versions |
| `assets/site.css` | Font definitions, family assignments, and typography adjustments |
| `assets/fonts/manrope-latin-wght.woff2`, `assets/fonts/source-sans-3-latin-wght.woff2` | Local font assets |
| `assets/fonts/Manrope-OFL.txt`, `assets/fonts/SourceSans3-OFL.txt`, `assets/fonts/manrope-FONTLOG.txt`, `assets/fonts/README.txt` | Copyright, licenses, upstream font log, and provenance |
| `scripts/validate_site.py`, `scripts/check_live_site.py` | Release-marker updates and required font-file checks in the source/build validator |
| `README.md`, `docs/FONT-UPDATE-2026-12-04.md` | Current release and upload instructions |

The existing JavaScript, build script, deployment workflow, images, service plans, business text, contact details, form integrations, titles, descriptions, and structured data are preserved. The six HTML files differ only in their build/cache values and added font preloads. No new dependency or package installation is needed.

## Verification

The updated files were applied over the previous v14 baseline and checked with the existing source, plan-render, and clean-build validation commands. Font paths resolve from the homepage, subpages, and 404 page. The two WOFF2 files match their upstream SHA-256 hashes; their axes were read through FreeType, and both decoded and loaded successfully in the browser.

Browser review used local Chromium with controlled-width frames:

- Homepage: 320, 360, 390, 768, 920, 921, 1080, 1081, 1277, 1280, and 1440 CSS pixels. No page-level horizontal overflow occurred.
- All six pages: 320-pixel viewport with the root text size increased from 16px to 32px. No page-level horizontal overflow occurred.
- Visual checks: desktop hero, mobile hero and navigation, the desktop navigation boundary, service-plan headings at 921px, and the full footer at 1277px.
- Both font faces reported `loaded`. At 1277px, the trademark paragraph occupied one line. At narrower widths it wrapped naturally.

These are local layout checks, not a claim of live production verification or testing on every browser/device. The enlarged-text check changes the root font size; it is not an operating-system text-scaling test. Existing business copy and integration endpoints were compared to the v14 baseline and remained unchanged. No form inquiry, booking, email, or deployment was submitted.

## Rollback

Revert the upload commit to restore the previous files and remove this release's new font assets. If restoring manually, restore all six previous HTML files, `assets/site.css`, both validation scripts, and the previous README together so release markers and styles remain consistent.

## Font sources

Original unmodified font files, hashes, and exact download URLs are recorded in `assets/fonts/README.txt`. The included notices come from the official Google Fonts family directories:

- https://raw.githubusercontent.com/google/fonts/main/ofl/manrope/OFL.txt
- https://raw.githubusercontent.com/google/fonts/main/ofl/manrope/FONTLOG.txt
- https://raw.githubusercontent.com/google/fonts/main/ofl/sourcesans3/OFL.txt
- Source Sans project: https://github.com/adobe-fonts/source-sans

Both fonts are distributed under their included SIL Open Font License. Keep these notices with the fonts when distributing the site.
