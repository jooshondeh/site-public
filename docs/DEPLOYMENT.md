# Upload, verify, and roll back

Release: `production-2026-11-29-v13-partners-accessibility`  
Target: existing GitHub Pages website at `https://nexgenbinary.com/`

## Upload the package

1. Record the current repository commit so you have a rollback point.
2. **Extract the ZIP.** Open the extracted directory containing `index.html`, `assets`, `scripts`, and `README.md`.
3. Copy or upload **those contents to the existing repository root**. Do not upload the ZIP itself, and do not create a nested site folder. Replace matching files and add the new folders/files together.
4. Ensure dot-prefixed items are included: **`.github/workflows/static.yml`**, **`.well-known/security.txt`**, and **`.nojekyll`**. Include `CNAME` too. Verify these paths in GitHub after uploading; a file picker can make dot-prefixed items easy to overlook.
5. Commit the complete update to the workflow’s deployment branch, `main`. If using a pull request, merge it through the repository’s usual process.
6. Watch **Actions → Deploy production site to GitHub Pages**. Both the build and deployment jobs must succeed before treating the release as live.

The source package includes `accessibility/`, the two `assets/partners/` images, the shared assets, and current documentation. Do not upload local `_site/`, `dist/`, preview configuration, screenshots, original partner ZIPs/PDFs, credentials, or private account exports.

### Remove superseded repository documents

A GitHub web upload replaces/adds files but does not remove files omitted from a ZIP. If these old files still exist in the repository, delete them as part of the same update:

- `docs/AUDIT-AND-SETUP-GUIDE-2026-07-24.md`
- `docs/COMPATIBILITY-AUDIT.json`
- `docs/DNS-AND-BUSINESS-PROFILE.md`
- `docs/PRIORITY-ACCOUNT-SETTINGS.md`
- `docs/PRODUCTION-LAUNCH.md`
- `docs/RELEASE-NOTES-v7.md`
- `docs/RELEASE-NOTES-v9.md`
- A leftover **root-level** `static.yml`, if present; the active workflow is **`.github/workflows/static.yml`** and must remain.

These old guides contain superseded release and account observations. Current documentation is in [WEBSITE-REVIEW-2026-11-29.md](WEBSITE-REVIEW-2026-11-29.md). Do not delete unrelated repository files.

## Keep hosting and account settings intact

The included workflow uses **GitHub Actions** as the Pages publishing source, validates the source, runs `scripts/build_site.py`, validates `_site/`, then uploads and deploys only the clean public artifact. Preserve the pinned actions and existing deployment permissions.

In **Settings → Pages**, preserve the existing custom domain `nexgenbinary.com` and HTTPS setting. The repository’s `CNAME` does not by itself configure a custom domain for a custom Actions deployment; the repository account setting still matters. See [GitHub publishing-source guidance](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) and [custom-domain guidance](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).

This content release does not require changing working DNS. Preserve the website records and all existing Microsoft 365/email records and nameservers. Current DNS, domain verification, HTTPS enforcement, and email-authentication records were not independently audited. If there is a real domain problem, compare the live settings with [GitHub’s HTTPS guidance](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https) before making a targeted correction.

## Optional local verification

From the repository root:

```bash
python3 scripts/render_service_plans.py --check
python3 scripts/validate_site.py .
node --check assets/site.js
python3 scripts/build_site.py
python3 scripts/validate_site.py _site --clean
```

The Python scripts use the standard library. The build replaces only the selected disposable output (`_site/` by default or `dist/` with `--output dist`) and copies an explicit public-file list. It excludes repository documents and scripts from the website. Documentation may still be visible in the public GitHub repository, so it must contain no secrets.

## Owner check after deployment

Open the live site with a fresh reload after the Actions run succeeds:

- Confirm the new partner section, correct logo proportions, familiar business contacts, and Accessibility footer link.
- Check a phone-sized view and a desktop view; open the menu, FAQs, and service-plan details.
- Try each plan’s **Request a Quote** button, then the written-inquiry alternative. Confirm the chosen plan stays selected.
- Open the Microsoft calendar and its separate-tab link. Verify the current service/timezone choices. An actual appointment is unnecessary unless you specifically want to test confirmation delivery.
- Submit one short, clearly labelled owner test inquiry without sensitive data, complete verification normally, and confirm it arrives at the intended inbox. The preparation checks did not send a message.
- Open `/privacy/`, `/terms/`, `/accessibility/`, `/book/`, `/sitemap.xml`, and `/.well-known/security.txt`; verify a nonexistent path shows the intended 404 page.
- Complete the Search Console and Business Profile follow-ups in the review document where applicable.

Refresh the security contact file before its stated expiry if it remains in use. Recheck partner authorization and business hours whenever those arrangements change.

## Rollback

If the new deployment has a material issue, revert the release commit (or restore the prior known-good commit through the normal Git workflow) and let the existing Pages workflow deploy that version. Keep the custom-domain, HTTPS, DNS, and service-provider settings unchanged unless evidence shows they caused the problem. A content rollback does not require a domain migration.
