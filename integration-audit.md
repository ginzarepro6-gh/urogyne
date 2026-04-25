# urogyne.jp Integration Audit

Date: 2026-04-24

This audit separates the faithful static reproduction from operational services that require production configuration on the new server.

## Static Migration Status

| Item | Result | Notes |
| --- | ---: | --- |
| Local HTML files | 227 | Excludes screenshot files. |
| Screenshot files | 919 | Live/local comparison captures accumulated during migration, including package pre-upload representative checks and review sheet. |
| `assets/live/` | 1168 files / 270 MB | Same-domain assets copied for static snapshots. |
| Root PDF aliases | 3 files / 4.2 MB | Added under `wp-content/themes/urogyne-jp_0.1/pdf/` for absolute PDF links. |
| Internal link audit | 0 missing routes | WordPress API endpoints under `/wp-json` are intentionally ignored. |
| Internal HTTP target audit | 0 failures | Top-page side navigation has 25 HTTP paths with 0 failures; 183 unique internal HTTP targets across all local HTML also have 0 failures. |
| Live side-navigation comparison | 0 differences | Live top page and local `index.html` both have 33 `.sideNavi` links after normalizing `https://urogyne.jp/...` to root-relative paths. |
| Local asset reference audit | 0 missing refs | 8992 local `src`/`href` references checked after static widget and WPAppNinja cleanup, including `404.html`. |
| Tracking tag audit | 0 matches | GTM, Clarity, Yahoo `ytag`, A8, and TypeSquare script references removed from local HTML snapshots; external script refs are now 0. |
| WordPress REST/OEmbed head links | 0 matches | `/wp-json` and OEmbed discovery links removed from local HTML snapshots. |
| Static widget policy audit | 0 matches | YouTube iframe embeds, X/Twitter widget loader, WordPress speculation rules, Instagram feed JS, Instagram CDN data attributes, Instagram Feed AJAX config, Instagram placeholder images, and obsolete WPAppNinja mobile-app banner output were replaced/removed. Static outbound links/cards remain. |
| Malformed comment audit | 0 matches | Fixed 170 `<!<li>` malformed comment starts across 153 pages and added a verification guard for `<!<`. |
| Duplicate ID audit | 0 matches | Duplicate HTML `id` attributes were removed from 19 pages; `scripts/verify_static_site.py` now fails if duplicates return. |
| Internal fragment audit | 0 missing targets | Restored missing `#purchase` and `#back` targets on LP pages; `scripts/verify_static_site.py` now fails if internal fragment targets are missing. |
| Form policy audit | 0 failures | 255 forms are limited to expected targets: 253 ShopMaker, 1 Pro Form Mailer, and 1 known empty-action document request form. |
| Production domain audit | 0 failures | `sitemap.xml` and `robots.txt` in root/package match `https://urogyne.jp`. Upload package currently contains 446 same-domain absolute references and 0 source-derived WordPress AJAX URL assignments. |
| Same-domain references audit | 446 refs | `same-domain-references-audit.md` categorizes package references to `https://urogyne.jp`; expected if final public domain remains the same. |
| External reference audit | 343 hosts / 3919 refs | `external-references-audit.md` generated from the upload package; remaining external services are integrations or static outbound links, not missing local assets. |
| Live sitemap audit | 0 unexpected gaps | Live sitemap currently has 7 sitemap files / 182 URLs. Only expected implementation gap is `/2024/05/`; expected static sitemap exclusions are `/2024/05/`, `/add_purchase/`, and `/first_purchase/`. |
| Generated sitemap | 220 URLs | `sitemap.xml` includes implemented canonical pages and excludes the six redirect aliases. |
| Live redirect audit | 0 failures | `scripts/audit_live_redirects.py` confirms the six live redirect aliases end at the same target paths as the static redirect files. |
| Apache `.htaccess` audit | 0 failures | Root, upload package, and zip archive all contain `.htaccess` with custom 404 and the six redirect aliases. |
| Redirect fallback audit | 0 failures | Root and upload package HTML fallback pages for the six redirect aliases have matching meta refresh, canonical, and body links. |
| Custom 404 page | Present | `404.html` added for static hosting and `/2024/05/` fallback policy. |
| Static verification script | Passing | `python3 scripts/verify_static_site.py` exits 0 with no missing routes/assets or forbidden leftovers. |
| HTTP smoke script | Passing | `python3 scripts/smoke_http_server.py` checks 231 local HTTP paths with 0 failures. |
| Upload package | 1602 files | `_deploy/urogyne-static/` generated with 226 HTML pages; 1601 runtime files plus manifest. Package HTTP smoke checked 227 paths with 0 failures. |
| Upload package audit | Passing | Required root files present, forbidden working files absent, and `deployment-manifest.json` matches package counts. |
| Upload archive | 284.5 MB | `_deploy/urogyne-static.zip` generated with 1967 archive entries, 226 HTML pages, and 0 missing required root files. |
| Upload archive audit | Passing | ZIP has 1602 file entries, 226 HTML pages, required root files present, forbidden working files absent, and manifest counts consistent. |
| Checksums | 1603 entries | `_deploy/SHA256SUMS` covers package files plus zip archive; local `shasum -a 256 -c` verification passes. |
| Package HTTP smoke | Passing locally | `scripts/smoke_upload_package.py` checked 227 package paths with 0 failures. Redirects are intentionally not checked because local Python serving does not apply `.htaccess`. |
| Deployed-site verifier | Passing locally | `scripts/verify_deployed_site.py --base-url http://127.0.0.1:4175 --skip-redirects` checked 227 package paths with 0 failures. |
| Release check | Passing | `python3 scripts/release_check.py` completes with `release_check: OK`. |

## Post-cleanup Smoke Check

Representative local pages were served with `python3 -m http.server 4173` and checked after tracking cleanup:

| Path | Result |
| --- | --- |
| `/` | 200 |
| `/item/` | 200 |
| `/contact/` | 200 |
| `/lp_femicushion/` | 200 |
| `/lp_xhold/` | 200 |
| `/wp-content/themes/urogyne-jp_0.1/pdf/xhold_order_2024.pdf` | 200 |

Additional local screenshots:

- `screenshots/urogyne-top-local-1280-post-integration-audit.png`
- `screenshots/urogyne-item-local-375-post-integration-audit.png`

Reusable scripts:

- `scripts/verify_static_site.py`: checks internal links, local assets, forbidden leftovers, and sitemap validity.
- `scripts/staticize_external_widgets.py`: converts dynamic social/video widgets to static links/cards and removes WordPress speculation rules plus obsolete WPAppNinja mobile-app banner output.
- `scripts/audit_static_widget_policy.py`: verifies dynamic social/video widget, WordPress speculation-rule, and WPAppNinja mobile-app patterns are absent.
- `scripts/audit_form_policy.py`: verifies form actions remain limited to expected integration targets.
- `scripts/audit_production_domain.py`: verifies generated sitemap/robots production-domain consistency and reports same-domain absolute references.
- `scripts/audit_same_domain_references.py`: generates `same-domain-references-audit.md` with categorized package same-domain references.
- `scripts/generate_deployment_files.py`: regenerates `sitemap.xml`, `robots.txt`, `_redirects`, `.htaccess`, and `nginx-redirects.conf`.
- `scripts/smoke_http_server.py`: serves the site locally and checks sitemap URLs plus key text/PDF files over HTTP.
- `scripts/audit_internal_http_targets.py`: serves the site locally and checks top-page side navigation plus unique internal page/form targets.
- `scripts/audit_live_sitemap.py`: checks current live sitemap coverage against local implementation and generated sitemap.
- `scripts/audit_live_redirects.py`: checks the current live redirect aliases against the static redirect plan.
- `scripts/package_static_site.py`: creates `_deploy/urogyne-static/` for upload.
- `scripts/audit_upload_package.py`: checks `_deploy/urogyne-static/` for upload readiness and manifest consistency.
- `scripts/smoke_upload_package.py`: serves `_deploy/urogyne-static/` as document root and checks sitemap URLs plus key root/PDF files over HTTP.
- `scripts/capture_package_screenshots.py`: serves `_deploy/urogyne-static/` as document root and captures representative pre-upload screenshots.
- `scripts/generate_package_screenshot_review.py`: validates representative package screenshots and generates `screenshots/package-preupload-review.html`.
- `scripts/archive_deploy_package.py`: creates `_deploy/urogyne-static.zip` and checks required archive entries.
- `scripts/audit_upload_archive.py`: checks `_deploy/urogyne-static.zip` for upload readiness and manifest consistency.
- `scripts/audit_apache_htaccess.py`: verifies the selected Apache `.htaccess` config in root, package, and archive.
- `scripts/audit_redirect_fallbacks.py`: verifies local HTML fallback redirects match the server redirect targets.
- `scripts/generate_checksums.py`: creates `_deploy/SHA256SUMS` for package/archive integrity checks.
- `scripts/verify_deployed_site.py`: checks an uploaded staging/production URL with sitemap paths, key files, and redirect aliases.
- `scripts/audit_external_references.py`: regenerates `external-references-audit.md` from the upload package for external dependency review.
- `scripts/release_check.py`: runs the full local release sequence in one command.

Concise handoff for staging/upload: `handoff.md`.

Post-upload staging verification: `staging-verification.md`.

Visual QA notes: `visual-qa-notes.md`.

Production decision matrix: `production-readiness.md`.

Server configuration notes: `server-config.md`.

## Forms Found

| Destination | Count | Method | Handling |
| --- | ---: | --- | --- |
| `https://www.shopmaker.jp/pro/nc031342/cart/add` | 253 | Mostly `GET`, 2 `POST` | Purchase/cart integration. Decide whether to keep ShopMaker or replace with a new cart/payment flow. |
| `https://pro.form-mailer.jp/fm/service/Forms/complete` | 1 | `POST` | Contact form integration. Requires Form Mailer account/domain/redirect confirmation. |
| Empty action | 1 | `POST` | Needs review before production. Likely a visual-only or incomplete form snapshot. |

Detailed ShopMaker page inventory: `shopmaker-form-inventory.md`.

Detailed purchase/form payload audit: `purchase-integration-audit.md`.

ShopMaker payloads are reduced to 27 unique groups across 111 local pages. If ShopMaker is retained, test one representative form from each unique group, plus the high-value purchase pages `/item/`, `/femicushion/`, `/option/`, `/other/first_purchase/`, and `/lp_femicushion/`.

The empty-action form is `products/docment/index.html`. Live source check on 2026-04-24 confirmed the current site also serves this form with `method="post"` and `action=""`, so this is a source-site operational behavior, not a local migration error.

## External Hosts Remaining

Detailed external reference audit: `external-references-audit.md`.

Top remaining remote dependencies after tracking cleanup:

| Host | Count | Role | Handling |
| --- | ---: | --- | --- |
| `www.instagram.com` | 1146 | Instagram links/embed/plugin output | Keep remote, replace with static screenshots, or rebuild with a new embed policy. |
| `twitter.com` | 674 | X/Twitter links/share/embed output | Keep as external links/widgets or remove widgets. |
| `www.facebook.com` | 535 | Facebook share/social links | Keep as external share links unless social sharing is removed. |
| `www.shopmaker.jp` | 471 | Product/cart/order actions and links | Production purchase integration dependency. |
| `www.femicushion.com` | 233 | External English/FemiCushion site | Keep external unless separately migrated. |
| `www.youtube.com` / `youtube.com` | 211 | Embedded videos/channel links | Keep remote embeds or replace with static thumbnails. |
| `line.me` | 103 | LINE share/contact links | Confirm account/link destination before production. |
| `b.hatena.ne.jp` | 103 | Hatena share links | Keep or remove social share links. |
| `myroad-online.jp` | 39 | External article/interview references | Keep as outbound editorial links. |

Medical institutions, medical references, news sites, government pages, and journal links remain as ordinary outbound article references.

## Integration Decisions Needed

- Purchase flow: keep existing ShopMaker cart IDs and payment flow, or replace with a new ecommerce/payment provider.
- Contact form: keep Pro Form Mailer and configure the migrated domain/thanks page, or replace with a new backend.
- Document request and purchase confirmation pages: decide whether they should remain visual/static, submit to the existing services, or be rebuilt as first-party forms.
- SNS embeds: dynamic Instagram/X/Facebook widgets have been removed/staticized; decide only if live widgets should be reintroduced intentionally on the new server.
- YouTube embeds: decide whether remote embeds are acceptable or whether static thumbnails should be used.
- Tracking/analytics: local snapshots currently have old tracking tags removed. Add new analytics only after the new measurement IDs and consent/privacy policy are confirmed.
- `2024/05/` archive: live source returns 404 even though it appears in the sitemap inventory. Decide whether to keep a 404, redirect to `/news/` or an archive index, or create a manual archive page.

## Recommended Next Actions

1. Confirm production policy for ShopMaker and Pro Form Mailer.
2. If keeping ShopMaker, test each product form from the migrated domain and verify product IDs, quantities, options, tax/shipping, and completion behavior.
3. If keeping Form Mailer, test contact submission, spam protection, auto-reply, and thanks-page redirect.
4. Decide which social widgets remain live and which should be reduced to static outbound links.
5. Prepare deployment rewrites/redirects for the local redirect aliases and the `2024/05/` policy.
6. Regenerate `sitemap.xml` if the final production domain is not `https://urogyne.jp` or if deferred URLs are added.
