# urogyne.jp Static Migration Handoff

Date: 2026-04-24

## Current State

The static migration package is ready for staging/upload review.

| Item | Status |
| --- | --- |
| Local HTML files | 227 |
| Sitemap URLs | 220 canonical URLs |
| Screenshots | 919 files |
| Upload package | `_deploy/urogyne-static/` |
| Upload archive | `_deploy/urogyne-static.zip` |
| Checksums | `_deploy/SHA256SUMS` |
| Package size | 310 MB |
| Archive size | 284.5 MB |
| Package files | 1602 files, including `deployment-manifest.json` |
| Packaged HTML pages | 226 |
| Custom 404 page | `404.html` |

## Upload Target

Upload the contents of:

```text
_deploy/urogyne-static/
```

Or upload and extract:

```text
_deploy/urogyne-static.zip
```

Use this file for upload integrity checks:

```text
_deploy/SHA256SUMS
```

Do not upload the repository root as-is unless the server intentionally needs working docs, screenshots, scripts, and audit files.

## Verification Commands

Run from the repository root before rebuilding or uploading:

```sh
python3 scripts/release_check.py
```

This is the preferred one-command local release check. It regenerates deployment files, verifies static files, smoke-tests local HTTP serving, rebuilds the package/archive, generates checksums, and verifies checksums.

Current expected release summary:

```text
package: _deploy/urogyne-static
package_files: 1602
package_html_pages: 226
archive: _deploy/urogyne-static.zip
archive_size_mb: 284.5
checksums: _deploy/SHA256SUMS
checksum_entries: 1603
release_check: OK
```

Individual commands:

```sh
python3 scripts/verify_static_site.py
python3 scripts/smoke_http_server.py
python3 scripts/audit_internal_http_targets.py
python3 scripts/audit_form_policy.py
python3 scripts/package_static_site.py
python3 scripts/audit_upload_package.py
python3 scripts/archive_deploy_package.py
python3 scripts/audit_upload_archive.py
python3 scripts/audit_apache_htaccess.py
python3 scripts/audit_redirect_fallbacks.py
python3 scripts/generate_checksums.py
```

Current expected verification output:

```text
html_pages: 227
internal_links_checked: 17586
missing_internal_routes: 0
local_asset_refs_checked: 8992
missing_local_asset_refs: 0
forbidden_pattern_hits: 0
external_script_refs: 0
duplicate_id_hits: 0
missing_internal_fragment_targets: 0
sitemap_urls: 220
sitemap_errors: 0
http_paths_checked: 231
http_failures: 0
html_files_scanned: 227
side_menu_http_paths: 25
side_menu_http_failures: 0
unique_internal_http_targets: 183
internal_http_failures: 0
forms_total: 255
shopmaker_forms: 253
form_mailer_forms: 1
empty_action_forms: 1
form_policy_failures: 0
package_expected_domain_hits: 446
package_wp_ajax_refs: 0
production_domain_failures: 0
package_files: 1602
package_html_pages: 226
required_root_files_missing: 0
forbidden_package_files: 0
manifest_errors: 0
archive_file_entries: 1602
archive_html_pages: 226
archive_required_files_missing: 0
forbidden_archive_files: 0
archive_manifest_errors: 0
apache_htaccess_failures: 0
redirect_fallback_failures: 0
```

Representative package screenshots can be refreshed before staging/upload:

```sh
python3 scripts/capture_package_screenshots.py
```

Current package screenshot result:

```text
package_screenshot_pages: 7
package_screenshot_files: 14
package_screenshot_failures: 0
```

Generate the visual review sheet after screenshots are refreshed:

```sh
python3 scripts/generate_package_screenshot_review.py
```

Current review output:

```text
package_screenshot_files_checked: 14
package_screenshot_invalid_or_missing: 0
package_screenshot_review: screenshots/package-preupload-review.html
```

Current expected package output:

```text
output: _deploy/urogyne-static
files_copied: 1600
html_pages: 226
manifest: _deploy/urogyne-static/deployment-manifest.json
```

The package directory contains 1602 files after the manifest is written.

Current expected archive output:

```text
archive: _deploy/urogyne-static.zip
archive_size_mb: 284.5
archive_entries: 1967
archive_html_pages: 226
archive_required_files_missing: 0
```

Current expected checksum output:

```text
checksums: _deploy/SHA256SUMS
checksum_entries: 1603
```

Local checksum verification currently passes:

```sh
shasum -a 256 -c _deploy/SHA256SUMS
```

The generated package has also been served locally as the document root:

```text
package_http_paths_checked: 227
package_http_failures: 0
package_redirects_checked: 0
```

After upload, verify the staging/production URL:

```sh
python3 scripts/verify_deployed_site.py --base-url https://example.com
```

If server redirects are not configured yet:

```sh
python3 scripts/verify_deployed_site.py --base-url https://example.com --skip-redirects
```

## Deployment Files

| File | Use |
| --- | --- |
| `sitemap.xml` | Production sitemap for implemented canonical URLs. |
| `robots.txt` | Allows crawling and points to `https://urogyne.jp/sitemap.xml`. |
| `_redirects` | Netlify-style redirect rules. |
| `.htaccess` | Apache redirect rules. |
| `nginx-redirects.conf` | Fallback Nginx redirect snippet. |

Production choice: use Apache `.htaccess`. If the production domain is not `https://urogyne.jp`, update `BASE_URL` in `scripts/generate_deployment_files.py`, decide same-host absolute-link replacement policy, regenerate deployment files, then rerun verification.

Current production-domain audit assumes `https://urogyne.jp` as the final public URL. The upload package currently contains 446 `https://urogyne.jp` references, including sitemap/robots/canonical/share URLs. Source-derived WordPress AJAX URL assignments have been removed from the static package.

The current live redirect aliases were checked with `python3 scripts/audit_live_redirects.py`; result: `live_redirects_checked: 6`, `live_redirect_failures: 0`.

The current live sitemap was checked with `python3 scripts/audit_live_sitemap.py`; result: `live_sitemaps: 7`, `live_paths: 182`, `unexpected_live_missing_from_implementation: 0`, `unexpected_live_missing_from_local_sitemap: 0`.

## Required Production Decisions

| Area | Current state | Decision needed |
| --- | --- | --- |
| ShopMaker | 253 forms, reduced to 27 unique payload groups. | Keep ShopMaker and test from final domain, or replace with a new cart/payment flow. |
| Contact form | 1 Pro Form Mailer form at `contact/index.html`. | Keep/configure Pro Form Mailer or replace with a new backend. |
| Medical document request | `products/docment/index.html` has `action=""`; live source also has empty action. | Choose/implement a real submission backend if this form must work. |
| SNS/YouTube/WPAppNinja | Dynamic widgets replaced; Instagram placeholders converted to static cards; obsolete WPAppNinja mobile-app banner removed. Static outbound social/video links remain. | Spot-check static link cards and social links on staging. |
| Analytics | Old GTM, Clarity, Yahoo tag, A8, and TypeSquare loader were removed. | Add new analytics only after IDs and privacy/consent policy are confirmed. |
| `/2024/05/` | Live source returns 404 despite sitemap inventory. | Keep 404, redirect, or manually create a page by explicit decision. |

## Key Reference Documents

| File | Purpose |
| --- | --- |
| `deployment-checklist.md` | Upload, redirects, verification, and pre-launch checks. |
| `staging-verification.md` | Step-by-step checks to run after uploading to staging/production-like hosting. |
| `production-readiness.md` | Production decision matrix and execution sequence. |
| `server-config.md` | Apache/Nginx/Netlify-style static hosting notes. |
| `integration-audit.md` | Forms, external services, and operational boundaries. |
| `visual-qa-notes.md` | Representative screenshot review notes and open visual QA items. |
| `purchase-integration-audit.md` | 27 unique ShopMaker payload groups and form fields. |
| `shopmaker-form-inventory.md` | 111 pages containing ShopMaker forms. |
| `external-references-audit.md` | 344 external hosts / 3923 external references classified for production decisions. |
| `same-domain-references-audit.md` | 446 absolute `https://urogyne.jp` references categorized for same-domain vs different-domain deployment decisions. |
| `site-inventory.md` | URL inventory and implementation status. |
| `assets-inventory.md` | Asset and PDF inventory. |
| `migration-notes.md` | Detailed migration log. |

## Recommended Next Step

1. Stage `_deploy/urogyne-static/` on the target server.
2. Configure the six redirect aliases using the server's native redirect mechanism.
3. Confirm whether ShopMaker and Form Mailer should stay live.
4. Test the 27 ShopMaker payload groups in `purchase-integration-audit.md` from the final/staging domain.
5. Review `external-references-audit.md` and decide which SNS/video widgets and outbound reference links remain remote.
6. Test the contact form and decide the medical document request backend.
7. Rerun visual spot checks on `/`, `/item/`, `/femicushion/`, `/option/`, `/contact/`, `/lp_femicushion/`, and `/lp_xhold/`.
