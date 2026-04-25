# AGENTS.md

## Project Goal

This repository rebuilds and migrates the existing website at https://urogyne.jp/ to another server while preserving the current site as faithfully as possible.

The requester is the original creator/authorized maintainer of the current site. Text, images, PDFs, HTML structure, design elements, and site assets from https://urogyne.jp/ may be reused for this migration.

## Core Rules

- Always inspect the live site while working. Use https://urogyne.jp/, https://urogyne.jp/sitemap.xml, child sitemaps, and individual pages as the source of truth.
- Take screenshots as appropriate while working. Capture the live source page and the local rebuilt page at important checkpoints, then compare layout, spacing, images, typography feel, and responsive behavior before marking a page implemented.
- Do not redesign the site arbitrarily. The goal is faithful reproduction, not modernization.
- Reproduce layout, colors, typography feel, spacing, navigation, page structure, images, calls to action, and footer behavior as closely as practical.
- Before building many pages, inventory the full site from sitemap and internal links.
- Keep static reproduction and live operational features separate.
- Treat forms, purchase flows, payment, WordPress-specific behavior, SNS embeds, YouTube embeds, and external services as integration items that may need separate implementation.
- Prefer local assets for migrated images, PDFs, CSS, and JS where practical.
- Preserve Japanese medical/device wording carefully. Do not paraphrase medical claims unless explicitly asked.
- Keep internal links functional in the migrated version.
- Ensure pages work on desktop and mobile.
- Report what was implemented, what remains, what assets were copied, and what features still require live integration.

## Source Site Access

Use these sources repeatedly during implementation:

- Top page: https://urogyne.jp/
- Sitemap index: https://urogyne.jp/sitemap.xml
- Misc sitemap: https://urogyne.jp/sitemap-misc.xml
- Page sitemap: https://urogyne.jp/page-sitemap.xml
- Post sitemap: https://urogyne.jp/post-sitemap.xml
- Category sitemap: https://urogyne.jp/category-sitemap.xml
- Column category sitemap: https://urogyne.jp/column_category-sitemap.xml
- Archive sitemap: https://urogyne.jp/archives-sitemap.xml

## Expected Working Documents

Maintain these planning/status files as the project progresses:

- `site-inventory.md`: URL inventory, page type, priority, implementation status, notes.
- `assets-inventory.md`: images, PDFs, scripts, styles, missing assets, source URLs.
- `migration-notes.md`: decisions, unresolved items, external integrations, redirect notes.
- `integration-audit.md`: operational boundary for forms, purchase flows, external services, tracking, and embeds.
- `shopmaker-form-inventory.md`: pages and counts for ShopMaker cart/order forms.
- `purchase-integration-audit.md`: unique ShopMaker payload groups plus contact/document form fields for production integration testing.
- `deployment-checklist.md`: production redirects, 404/deferred URL policy, and pre-launch checks.
- `handoff.md`: concise handoff summary for staging/upload and remaining production decisions.
- `production-readiness.md`: decision matrix and deployment sequence for production cutover.
- `server-config.md`: server configuration notes for redirects and custom 404 behavior.
- `sitemap.xml`, `robots.txt`, `_redirects`, `.htaccess`, `nginx-redirects.conf`: generated deployment helpers; regenerate if the production domain or URL set changes.
- `scripts/verify_static_site.py`: required static verification command before handoff after URL, asset, or deployment-file changes.
- `scripts/staticize_external_widgets.py`: one-off/idempotent conversion/removal of YouTube iframe, X/Twitter widget loader, WordPress speculation rules, Instagram feed JS/CDN data/placeholders, and obsolete WPAppNinja mobile-app banner output into static links/cards or no-op static markup.
- `scripts/audit_static_widget_policy.py`: verifies dynamic social/video widgets, WordPress speculation rules, and obsolete WPAppNinja mobile-app residues remain replaced/removed.
- `scripts/audit_form_policy.py`: verifies form actions remain limited to expected ShopMaker, Pro Form Mailer, and known empty-action targets.
- `scripts/generate_deployment_files.py`: regenerate sitemap, robots, and redirect helper files after URL-set changes.
- `scripts/smoke_http_server.py`: recommended local HTTP smoke test before deployment handoff.
- `scripts/audit_internal_http_targets.py`: checks top-page side navigation and unique internal HTML targets over local HTTP.
- `scripts/audit_live_sitemap.py`: compares current live sitemap URLs to local implementation/generated sitemap; keep this out of `release_check.py` because it depends on external network/live-site state.
- `scripts/audit_live_redirects.py`: compares current live `urogyne.jp` redirect aliases to the static redirect plan; keep this out of `release_check.py` because it depends on external network/live-site state.
- `scripts/package_static_site.py`: builds `_deploy/urogyne-static/` for upload; generated package directories must be ignored by verification scripts.
- `scripts/audit_upload_package.py`: checks the upload package for required root files, forbidden working files, and manifest consistency.
- `scripts/archive_deploy_package.py`: creates `_deploy/urogyne-static.zip` from the upload package and checks required archive entries.
- `scripts/audit_upload_archive.py`: checks the upload zip for required root files, forbidden working files, and manifest consistency.
- `scripts/audit_apache_htaccess.py`: verifies the selected Apache `.htaccess` config is present in root/package/archive with 404 and redirect rules.
- `scripts/audit_redirect_fallbacks.py`: verifies local HTML redirect fallback pages point to the same targets as server redirect rules.
- `scripts/generate_checksums.py`: creates `_deploy/SHA256SUMS` for upload integrity checks.
- `scripts/verify_deployed_site.py`: verifies a staging/production base URL after upload using sitemap paths, key files, and redirect aliases.
- `scripts/release_check.py`: one-command local release sequence before handoff/upload.
- `scripts/audit_external_references.py`: regenerates `external-references-audit.md` from the upload package for external dependency review.

## Implementation Order

1. Inventory all URLs from sitemaps and top-page navigation.
2. Classify pages by type and priority.
3. Download or map required assets.
4. Build common layout components: header, navigation, mobile menu, footer, CTA blocks, cards.
5. Recreate the top page.
6. Recreate priority fixed pages.
7. Recreate product and purchase-related pages.
8. Recreate column/category/article templates and migrate article content.
9. Recreate legal, FAQ, contact, and medical institution pages.
10. Check internal links, responsive layout, and asset references.
11. Screenshot-compare important pages against the live source site before reporting them as implemented.

## Quality Bar

- The migrated site should visually resemble the live site closely enough that ordinary users recognize it as the same site.
- Every implemented page should have a clear source URL.
- Every copied asset should have a local path and source URL recorded.
- Important visual pages should have screenshot comparison notes before they are marked implemented.
- Any non-working operational feature must be visibly documented before handoff.
