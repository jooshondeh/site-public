# Upload the December 4 replacement files

Release: `production-2026-12-04-v14-brand-footer`  
Asset version: `20261204v14`  
Target: the existing GitHub Pages repository for `https://nexgenbinary.com/`

## Upload

1. Download and extract **NGB_Website_Replacement_Files_2026-12-04.zip**.
2. Open the existing GitHub repository on the `main` branch. Record the current commit if you want a convenient rollback reference.
3. Choose **Add file → Upload files**. Drag the extracted files and folders into the repository root, the level that already contains `index.html`, `assets`, and `scripts`. Upload the contents, not the ZIP or an extra enclosing folder.
4. Replace matching files and **merge** the included folders. Keep every existing file not included in this update. In particular, keep existing images, `assets/site.js`, `scripts/build_site.py`, the service-plan JSON/renderer, `CNAME`, `robots.txt`, `sitemap.xml`, `.well-known`, and `.nojekyll`.
5. Include `.github/workflows/static.yml`. The correct workflow is also supplied as a matching root `static.yml` reference copy. GitHub executes only the copy under `.github/workflows/`. If your picker omits the dot-prefixed folder, verify that the active workflow contains `python3 scripts/build_site.py`; it was already correct in the supplied archive.
6. Commit to `main`. Suggested message: **Fix header slogan separation, footer wrapping, and text reflow**.
7. Open **Actions → Deploy production site to GitHub Pages** and wait for Build and Deploy to succeed.
8. Open the live website. Use **Ctrl+F5** once if the previous styling remains visible.

This ZIP updates the supplied `site-public-main(5).zip`; it is not a complete installation for an empty repository. Do not delete the existing `assets` or `scripts` folder before merging the included files.

## What should change

- The logo remains in the main header row. The slogan appears in a separate slim, centered strip below the logo and navigation, with a dividing line.
- The Dell/Fortinet notice uses the full footer content width. At the tested 1277px and 1280px desktop widths it fits on one line with normal text. Smaller screens and enlarged text wrap naturally.
- Enlarged text reflows inside cards and supporting-page labels. The contact phone can wrap when needed instead of being clipped.
- All six pages use the refreshed shared CSS version.

## Quick live checks

1. Check the homepage header and bottom notice on desktop and a phone-sized view.
2. Open and close the mobile menu.
3. Choose a plan's **Request a Quote**, then **Prefer a written quote? Send your requirements**; confirm the interest field shows that plan.
4. Open `/book/`, `/privacy/`, `/terms/`, and `/accessibility/`.
5. Send one owner-written test inquiry and confirm receipt. This preparation task did not send a message or create an appointment.

## Optional local verification

Run from the repository root:

```bash
python3 scripts/validate_site.py .
node --check assets/site.js
python3 scripts/build_site.py
python3 scripts/validate_site.py _site --clean
```

After real deployment, run the read-only public-site helper if desired:

```bash
python3 scripts/check_live_site.py
```

The helper does not submit forms, complete CAPTCHA, or book appointments. It expects the new release to be live.

## Hosting, history, and rollback

The existing workflow publishes only the explicit public files from `scripts/build_site.py`; guides and development scripts remain outside the deployed website. No DNS, Microsoft 365, custom-domain, HTTPS, or provider-account changes are needed for these repairs.

To roll back, revert the upload commit and let the same workflow deploy the previous version.

Use [WEBSITE-REVIEW-2026-12-04.md](WEBSITE-REVIEW-2026-12-04.md) and [VERIFICATION-2026-12-04.json](VERIFICATION-2026-12-04.json) for this release. Older July, v7, v9, and November guides are historical records. Their removal is not required for this update.
