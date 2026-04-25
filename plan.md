# urogyne.jp Migration Plan

## Objective

Rebuild https://urogyne.jp/ as faithfully as possible on a new server.

The requester is the original creator/authorized maintainer, so existing site text, images, PDFs, page structure, and design elements may be reused for this migration.

The work must proceed by checking the live site directly and repeatedly, not by guessing from memory.

Screenshots should be taken as appropriate throughout the migration. For important pages, capture both the live source page and the local rebuilt page, then compare visual structure, spacing, imagery, typography feel, and responsive behavior before marking the page as implemented.

Visual fidelity is the primary goal. Do not replace the live site's layout with a cleaner redesign. If screenshots show a mismatch, revise the local page toward the live screenshot even when the live design feels older or less modern.

Desktop parity target:

- Preserve the live site's major layout skeleton first: side navigation vs top navigation, content width, section order, image placement, CTA position, and footer layout.
- Match the visible first viewport before polishing lower sections.
- Prefer using source assets and source text directly over approximated decorative replacements.
- If hand-built markup cannot reach close parity quickly, import the live HTML snapshot first and then progressively localize assets, links, forms, and scripts.
- Mark a page `Implemented` only after screenshot notes document either close parity or an explicit unresolved mismatch.

Screenshot workflow for each important page:

- Capture live desktop screenshot at 1280px width.
- Capture local desktop screenshot at 1280px width.
- Capture live mobile screenshot at 375px width when the page is responsive or mobile traffic matters.
- Capture local mobile screenshot at 375px width.
- Save screenshots under `screenshots/` with `live` / `local`, page slug, width, and iteration in the filename.
- Record comparison notes in `migration-notes.md`.

## Phase 1: Site Inventory

Source of truth:

- https://urogyne.jp/
- https://urogyne.jp/sitemap.xml
- Child sitemaps listed in the sitemap index
- Internal links from the header, footer, product cards, article lists, and CTA sections

Tasks:

- Create `site-inventory.md`.
- Extract every URL from the sitemap index and child sitemaps.
- Extract visible internal links from the top page.
- Classify each URL as one of:
  - Top
  - Fixed page
  - Product page
  - Purchase/form page
  - Contact page
  - Medical institution page
  - Company/legal page
  - FAQ page
  - Column index
  - Column category
  - Article/post
  - News
  - Archive
  - PDF
  - External link
- Assign priority:
  - A: required for initial migrated site
  - B: should be migrated after core pages
  - C: archive/low priority or can be redirected/merged
- Record implementation status:
  - Not started
  - In progress
  - Implemented
  - Needs integration
  - Deferred

## Phase 2: Asset Inventory

Tasks:

- Create `assets-inventory.md`.
- Identify images, logos, banners, PDFs, CSS, JS, and embedded media used by priority pages.
- Capture screenshots of priority source pages so visual details can be compared during rebuild.
- Download or locally map reusable assets where practical.
- Keep source URLs for every migrated asset.
- Record assets that are missing, blocked, externally hosted, or require manual replacement.

Special handling:

- YouTube, Instagram, X/Twitter, and external media may be represented first with faithful embed containers or links.
- Purchase/payment and form behavior must be separated from visual reproduction.
- PDFs should be copied locally when practical and linked from migrated pages.

## Phase 3: Shared Site Structure

Build reusable static structure for:

- Header
- Global navigation
- Dropdown/menu behavior if needed
- Mobile hamburger navigation
- Footer
- Phone/contact CTA
- Product cards
- News lists
- Column cards
- Breadcrumbs where present
- Common page heading layout
- Common CTA sections

The visual design should follow the live site exactly where practical:

- Soft medical/femcare tone
- White base
- Pale pink/beige accents
- Calm red/pink CTA accents
- Live navigation structure, including the desktop side navigation when present
- Live content width and section spacing
- Live image-led layout and CTA placement
- Faithful footer structure

## Phase 4: Priority A Pages

Implement these first:

- Top page
- Product list
- Femicushion page
- X Hold page
- Femicushion Happiness page if present in sitemap/live nav
- Lymph Slim page if present in sitemap/live nav
- Pelvic organ prolapse explanation page
- Medical institution page
- Partner/clinic listing pages
- Company page
- FAQ page
- Contact page
- Legal/commercial transaction page
- Column index
- Main column categories
- Latest news/index page

Current snapshot-import progress:

- Implemented: top page, product list, option/additional purchase, Femicushion, X Hold, Femicushion Happiness, Lymph, Lymph Slim, pelvic organ prolapse explanation, Urogynecology, medical institution, medical professionals/products, product document request page, Femicushion usage/detail pages, company, FAQ, legal/commercial transaction, contact visual page, column index, news index, media page, top-linked news/column articles, column category archives, main category archives, customer voice archive plus 17 linked customer voice details and 14 customer voice category archives, Femicushion outpatient page, editorial policy, link policy, B-priority fixed/thanks/product support pages through `manifacture/`, all B-priority article/post pages from `post-sitemap.xml`, C-priority recruit pages, 35 live monthly archives, LPs, product detail pages, pagination archives, and redirect aliases found by final internal-link audit.
- Each implemented page has live/local screenshots at 1280px and 375px.
- Current next target group: production integration decisions for ShopMaker, Pro Form Mailer, SNS/YouTube embeds, and deployment redirects. Static internal-link audit currently reports `missing_internal_routes: 0`. Operational forms/payment remain integration work rather than static-only completion. Old tracking tags have been removed from local HTML snapshots. One sitemap monthly archive, `2024/05/`, currently returns 404 on the live site and is deferred as a redirect/404 policy item.
- Continue to update `site-inventory.md`, `assets-inventory.md`, and `migration-notes.md` after every imported page group.

For each page:

- Record source URL in `site-inventory.md`.
- Reproduce page structure and visual hierarchy.
- For pages where near-perfect visual parity is required, start from a live HTML snapshot instead of rebuilding the layout from scratch.
- Use local assets where available.
- Capture and compare screenshots of the live page and local rebuilt page.
- If screenshots show a major skeleton mismatch, revise the skeleton before moving to another page.
- Keep internal navigation working.

## Phase 5: Posts, Columns, and Archives

Tasks:

- Use `post-sitemap.xml` to list all article URLs.
- Build a reusable article template.
- Build category/listing templates.
- Migrate article content in priority order.
- Decide whether monthly archives should be fully recreated or redirected to a combined archive/index page.

Default policy:

- Article pages should be migrated if they are in the sitemap.
- Monthly archive pages can be lower priority unless they receive important navigation or SEO value.
- Category pages should exist and link to migrated articles.

## Phase 6: Forms and Operational Features

Separate visual reproduction from real functionality.

Current audit result:

- `integration-audit.md` records the current operational boundary.
- `deployment-checklist.md` records server redirects, the `2024/05/` policy item, and pre-launch checks.
- `handoff.md` records the concise upload/staging handoff and remaining production decisions.
- `production-readiness.md` records the remaining production decisions and deployment sequence.
- `shopmaker-form-inventory.md` records the pages containing ShopMaker cart/order forms.
- `purchase-integration-audit.md` records 27 unique ShopMaker payload groups, the Pro Form Mailer contact payload, and the empty-action medical document request payload.
- `external-references-audit.md` records 344 external hosts and 3923 external references from the upload package for production dependency review.
- Generated deployment files now exist: `sitemap.xml`, `robots.txt`, `_redirects`, `.htaccess`, and `nginx-redirects.conf`.
- Reusable scripts now exist under `scripts/`: `verify_static_site.py`, `staticize_external_widgets.py`, `audit_static_widget_policy.py`, `audit_form_policy.py`, `audit_production_domain.py`, `audit_same_domain_references.py`, `generate_deployment_files.py`, `smoke_http_server.py`, `audit_internal_http_targets.py`, `audit_live_sitemap.py`, `audit_live_redirects.py`, `package_static_site.py`, `audit_upload_package.py`, `smoke_upload_package.py`, `capture_package_screenshots.py`, `generate_package_screenshot_review.py`, `archive_deploy_package.py`, `audit_upload_archive.py`, `audit_apache_htaccess.py`, `audit_redirect_fallbacks.py`, `generate_checksums.py`, `verify_deployed_site.py`, `audit_external_references.py`, `release_check.py`, and `README.md`.
- Upload package now exists at `_deploy/urogyne-static/` with 1602 files and 226 HTML pages.
- `python3 scripts/audit_upload_package.py` currently reports 0 missing required root files, 0 forbidden package files, and 0 manifest errors.
- Upload archive now exists at `_deploy/urogyne-static.zip` with 1967 archive entries and 226 HTML pages.
- `python3 scripts/audit_upload_archive.py` currently reports 0 missing required archive files, 0 forbidden archive files, and 0 archive manifest errors.
- Checksum file now exists at `_deploy/SHA256SUMS` with 1603 entries.
- Custom `404.html` and `server-config.md` now exist for static hosting.
- Forms found: 255 total.
- ShopMaker cart/order forms: 253.
- Unique ShopMaker payload groups: 27.
- Pro Form Mailer contact form: 1.
- Empty-action form needing review: 1.
- `python3 scripts/audit_form_policy.py` currently reports 0 form policy failures.
- Old tracking tags removed from local HTML snapshots: GTM, Clarity, Yahoo tag, A8, and TypeSquare script references.
- WordPress REST/OEmbed discovery links removed from local HTML snapshots.
- Dynamic social/video widgets removed from local HTML snapshots: YouTube iframe embeds, X/Twitter widget loader, Instagram feed JS, and Instagram CDN data attributes. Static outbound links remain.
- External reference audit currently reports 344 external hosts and 3923 external references.
- Local asset reference audit currently reports `missing_local_refs: 0`.
- Generated `sitemap.xml` currently contains 220 implemented canonical URLs and intentionally excludes redirect aliases.
- `python3 scripts/verify_static_site.py` currently exits 0.
- `python3 scripts/smoke_http_server.py` currently checks 231 HTTP paths with 0 failures.
- `python3 scripts/audit_internal_http_targets.py` currently checks 25 top-page side-menu HTTP paths and 183 unique internal HTTP targets with 0 failures.
- `python3 scripts/audit_live_sitemap.py` currently checks 7 live sitemap files / 182 live URLs with 0 unexpected gaps.
- `python3 scripts/audit_live_redirects.py` currently checks the six live redirect aliases with 0 failures against the static redirect plan.
- `python3 scripts/audit_apache_htaccess.py` currently checks root/package/archive `.htaccess` with 0 failures.
- `python3 scripts/audit_redirect_fallbacks.py` currently checks the six local redirect fallback pages with 0 failures.
- `python3 scripts/audit_production_domain.py` currently reports 0 failures for `https://urogyne.jp`; the package has 1069 same-domain absolute references and 0 source-derived WordPress AJAX URL assignments.
- `_deploy/urogyne-static/` package HTTP smoke checked 227 packaged paths with 0 failures.
- Representative package screenshots were refreshed with `python3 scripts/capture_package_screenshots.py`: 7 pages at 1280px and 375px, 14 files, 0 failures.
- `screenshots/package-preupload-review.html` was generated with 14 screenshot files checked and 0 invalid/missing.
- `_deploy/urogyne-static.zip` archive check found 0 missing required root files.
- `shasum -a 256 -c _deploy/SHA256SUMS` currently passes.
- `python3 scripts/verify_deployed_site.py --base-url http://127.0.0.1:4175 --skip-redirects` checked 227 package paths with 0 failures in a local served package test.
- `python3 scripts/release_check.py` currently completes with `release_check: OK`.
- Remaining external services are integration or outbound-link decisions, not missing static pages.

Items to classify:

- Contact form
- Document request form
- First purchase form
- Additional purchase form
- X Hold purchase form
- Payment/checkout
- Thanks pages
- Email delivery
- Spam protection
- SNS embeds
- YouTube embeds

Default implementation:

- Reproduce the visual layout first.
- Mark forms as `Needs integration` unless a working backend/form provider is configured.
- Keep thank-you pages as static pages if they exist in sitemap.
- Do not invent payment behavior.

## Phase 7: Redirect and Link Strategy

Tasks:

- Preserve source URL slugs where possible.
- If the new server supports rewrites, keep paths close to the original WordPress URLs.
- Create redirect notes for changed URLs.
- Check internal links after implementation.

## Acceptance Criteria

- `site-inventory.md` exists and includes all sitemap URLs.
- `assets-inventory.md` exists and tracks copied/missing assets.
- Top page and Priority A pages are implemented.
- Shared header/footer/navigation are consistent across pages.
- Top page desktop skeleton matches the live site, including side navigation, main visual placement, content width, CTA placement, and footer proportions.
- Mobile layout works at 375px width.
- Desktop layout works at 1280px width.
- Important pages have screenshot comparison notes before being marked implemented.
- Internal links between implemented pages work.
- Image and PDF references are local where practical.
- All forms and purchase flows are either working or explicitly marked as needing integration.
- Final handoff lists implemented pages, remaining pages, unresolved assets, and integration tasks.

## Current Known Sitemap Scale

Initial check showed the sitemap contains at least:

- 49 fixed pages
- 81 posts/articles
- 8 column categories
- 5 regular categories
- 38 monthly archives

These counts must be refreshed from the live sitemap during implementation because the site may change.
