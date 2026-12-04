# NexGen Binary public website

Static website for **NexGen Binary LLC**, prepared for the existing GitHub Pages deployment at [nexgenbinary.com](https://nexgenbinary.com/).

- Release: `production-2026-12-04-v14-brand-footer`
- Shared asset version: `20261204v14`
- Deployment workflow: `.github/workflows/static.yml`
- Build: Python standard library; no framework or package installation required
- Contact: Formspree with deferred hCaptcha verification
- Scheduling: Microsoft Bookings with direct-link and written-inquiry alternatives

## Start here

1. [Deployment and rollback instructions](docs/DEPLOYMENT.md)
2. [Website review, changes, and follow-up actions](docs/WEBSITE-REVIEW-2026-12-04.md)
3. [Verification record and limitations](docs/VERIFICATION-2026-12-04.json)

**Extract the replacement ZIP and upload its contents into the existing repository root, replacing matching files and merging the included folders.** This is an update for the supplied `site-public-main(5).zip`, not a standalone empty-repository installation. Keep every existing file that the replacement ZIP does not include. Do not upload the ZIP itself or create a nested site folder. The complete active workflow is included at `.github/workflows/static.yml`; the root `static.yml` is an identical reference copy. The package does not change GitHub account settings, DNS, Search Console, or service-provider accounts.

## Validate and build

Run from the repository root:

```bash
python3 scripts/render_service_plans.py --check
python3 scripts/validate_site.py .
node --check assets/site.js
python3 scripts/build_site.py
python3 scripts/validate_site.py _site --clean
```

The builder copies an explicit list of public files into `_site/`. Repository documentation and development scripts are excluded from the deployed website. The GitHub workflow validates both source and build output before publishing. Keep its pinned action references and permissions intact unless intentionally maintaining the workflow.

For a local preview build, use `python3 scripts/build_site.py --output dist`. Both `_site/` and `dist/` are replaceable build outputs, not the source to upload to the repository.

## Maintain service plans

Edit `scripts/service-plans.json`, then run:

```bash
python3 scripts/render_service_plans.py
python3 scripts/render_service_plans.py --check
```

Commit the JSON and updated `index.html` together. This keeps the desktop comparison and mobile cards consistent. The published plans remain readable without JavaScript.

Keep partner status, business details, and privacy information accurate as services change. Do not add credentials, customer records, signed-in portal PDFs, or private account exports to this public repository.
