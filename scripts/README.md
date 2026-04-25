# Static Site Scripts

Run these from the repository root.

## Verify Static Site

```sh
python3 scripts/verify_static_site.py
```

Checks:

- Implemented HTML page count.
- Internal links to local pages/files.
- Local CSS/JS/image/iframe references.
- Forbidden static-migration leftovers: `/wp-json`, OEmbed discovery links, old tracking/Yahoo tags, TypeSquare loader, and malformed comment starts.
- External script references.
- Duplicate `id` attributes that can break anchor navigation.
- Internal `#fragment` links whose target `id` is missing.
- `sitemap.xml` validity and redirect-alias exclusion.

Expected current result:

- `html_pages: 227`
- `missing_internal_routes: 0`
- `missing_local_asset_refs: 0`
- `forbidden_pattern_hits: 0`
- `external_script_refs: 0`
- `duplicate_id_hits: 0`
- `missing_internal_fragment_targets: 0`
- `sitemap_urls: 220`
- `sitemap_errors: 0`

## Regenerate Deployment Files

```sh
python3 scripts/generate_deployment_files.py
```

Regenerates:

- `sitemap.xml`
- `robots.txt`
- `_redirects`
- `.htaccess`
- `nginx-redirects.conf`

Update `BASE_URL` in `generate_deployment_files.py` before regeneration if the production domain is not `https://urogyne.jp`.

## Smoke Test HTTP Serving

```sh
python3 scripts/smoke_http_server.py
```

Starts a temporary local HTTP server, requests all URLs in `sitemap.xml`, and also checks key text/PDF files.

Expected current result:

- `http_paths_checked: 231`
- `http_failures: 0`

## Audit Static Widget Policy

```sh
python3 scripts/audit_static_widget_policy.py
```

Checks that dynamic social/video widgets were replaced with static links/cards, WordPress speculation rules were removed, Instagram placeholder images were converted to static link cards, and obsolete WPAppNinja mobile-app banner output was removed.

Expected current result:

- `html_files_scanned: 227`
- `dynamic_widget_pattern_hits: 0`

## Audit Form Policy

```sh
python3 scripts/audit_form_policy.py
```

Checks that form actions remain limited to the expected production integration targets: ShopMaker, Pro Form Mailer, and the known empty-action document request form.

Expected current result:

- `forms_total: 255`
- `shopmaker_forms: 253`
- `form_mailer_forms: 1`
- `empty_action_forms: 1`
- `form_policy_failures: 0`

## Audit Production Domain

```sh
python3 scripts/audit_production_domain.py
```

Verifies that generated root/package `sitemap.xml` and `robots.txt` match the expected production base URL, currently `https://urogyne.jp`, and reports same-domain absolute references in the upload package.

If deploying to a different final domain, update `BASE_URL` in `scripts/generate_deployment_files.py`, decide the same-host absolute-link replacement policy, regenerate the package, then run:

```sh
python3 scripts/audit_production_domain.py --base-url https://example.com
```

Expected current result:

- `package_expected_domain_hits: 446`
- `package_wp_ajax_refs: 0`
- `production_domain_failures: 0`

## Audit Same-domain References

```sh
python3 scripts/audit_same_domain_references.py
```

Generates `same-domain-references-audit.md` from `_deploy/urogyne-static/`, categorizing absolute `https://urogyne.jp` references such as sitemap URLs, `llms.txt` URLs, social share parameters, and same-domain HTML references.

Expected current result:

- `same_domain_reference_categories: 6`
- `same_domain_references: 446`

## Audit Internal HTTP Targets

```sh
python3 scripts/audit_internal_http_targets.py
```

Starts a temporary local HTTP server and checks the top-page side navigation plus unique internal page/form targets found across all local HTML files.

Expected current result:

- `html_files_scanned: 227`
- `side_menu_http_paths: 25`
- `side_menu_http_failures: 0`
- `unique_internal_http_targets: 183`
- `internal_http_failures: 0`

## Audit Live Redirects

```sh
python3 scripts/audit_live_redirects.py
```

Uses `curl` to compare the current live `https://urogyne.jp` redirect aliases with the static deployment redirect plan. This is intentionally not part of `release_check.py` because it depends on external network/live-site state.

Expected current result:

- `live_redirects_checked: 6`
- `live_redirect_failures: 0`

## Audit Live Sitemap

```sh
python3 scripts/audit_live_sitemap.py
```

Uses `curl` to compare current live sitemap URLs with the local implementation and generated `sitemap.xml`. This is intentionally not part of `release_check.py` because it depends on external network/live-site state.

Expected current result:

- `live_sitemaps: 7`
- `live_paths: 182`
- `implemented_paths: 226`
- `local_sitemap_paths: 220`
- `unexpected_live_missing_from_implementation: 0`
- `unexpected_live_missing_from_local_sitemap: 0`

## Build Upload Package

```sh
python3 scripts/package_static_site.py
```

Creates `_deploy/urogyne-static/` for upload.

The package excludes working documents, screenshots, scripts, drafts, and Playwright traces. It includes runtime HTML/assets plus deployment helpers such as `sitemap.xml`, `robots.txt`, `_redirects`, `.htaccess`, and `nginx-redirects.conf`.

## Audit Upload Package

```sh
python3 scripts/audit_upload_package.py
```

Checks `_deploy/urogyne-static/` for required root files, forbidden working files, HTML page count, and `deployment-manifest.json` consistency.

Expected current result:

- `package_files: 1602`
- `package_html_pages: 226`
- `required_root_files_missing: 0`
- `forbidden_package_files: 0`
- `manifest_errors: 0`

## Create Upload Archive

```sh
python3 scripts/archive_deploy_package.py
```

Creates `_deploy/urogyne-static.zip` from `_deploy/urogyne-static/` and verifies required root files are present in the archive.

## Audit Upload Archive

```sh
python3 scripts/audit_upload_archive.py
```

Checks `_deploy/urogyne-static.zip` for required root files, forbidden working files, HTML page count, and `deployment-manifest.json` consistency.

Expected current result:

- `archive_file_entries: 1602`
- `archive_html_pages: 226`
- `archive_required_files_missing: 0`
- `forbidden_archive_files: 0`
- `archive_manifest_errors: 0`

## Audit Apache `.htaccess`

```sh
python3 scripts/audit_apache_htaccess.py
```

Checks that the selected Apache `.htaccess` config exists in the root, upload package, and zip archive, with the custom 404 and six redirect aliases.

Expected current result:

- `apache_config: .htaccess`
- `apache_redirect_rules_expected: 6`
- `apache_htaccess_failures: 0`

## Audit Redirect Fallbacks

```sh
python3 scripts/audit_redirect_fallbacks.py
```

Checks the six local HTML redirect fallback pages in the root and upload package. Each fallback must have matching `meta refresh`, canonical, and body link targets.

Expected current result:

- `redirect_fallbacks_checked: 6`
- `redirect_fallback_failures: 0`

## Generate Checksums

```sh
python3 scripts/generate_checksums.py
```

Creates `_deploy/SHA256SUMS` for the upload package and zip archive.

## Verify Deployed Site

```sh
python3 scripts/verify_deployed_site.py --base-url https://example.com
```

Checks the deployed/staging URL over HTTP using local `sitemap.xml`, key root/PDF files, and the six expected redirect aliases.

Use `--skip-redirects` if redirects have not yet been configured on the target server.

For the full post-upload sequence, use `staging-verification.md`.

## Smoke Upload Package

```sh
python3 scripts/smoke_upload_package.py
```

Serves `_deploy/urogyne-static/` as the document root and checks the package sitemap URLs plus key root/PDF files over local HTTP. Redirects are intentionally not checked here because Python local serving does not apply Apache `.htaccess`.

## Relocation Package

```sh
python3 scripts/package_relocation_site.py --base-path /mmj --base-url https://toaoptics.com/mmj
```

Creates `RELOCATION/mmj/` from `_deploy/urogyne-static/` for subdirectory deployment. The generated copy rewrites root-relative internal links to `/mmj/...`, updates `sitemap.xml`, `robots.txt`, `_redirects`, `.htaccess`, and `nginx-redirects.conf`, and writes a relocation manifest.

Current expected output:

```text
relocation_output: RELOCATION/mmj
relocation_base_url: https://toaoptics.com/mmj
relocation_base_path: /mmj
relocation_files: 1602
relocation_html_pages: 226
relocation_audit_failures: 0
```

## Capture Package Screenshots

```sh
python3 scripts/capture_package_screenshots.py
```

Serves `_deploy/urogyne-static/` as the document root and captures representative pre-upload screenshots under `screenshots/` for `/`, `/item/`, `/femicushion/`, `/option/`, `/contact/`, `/lp_femicushion/`, and `/lp_xhold/` at 1280px and 375px. This is a visual spot-check helper and is not part of `release_check.py`.

## Generate Package Screenshot Review

```sh
python3 scripts/generate_package_screenshot_review.py
```

Validates the 14 representative package screenshots and creates `screenshots/package-preupload-review.html`, a local visual QA sheet for reviewing desktop/mobile package screenshots before upload.

## Full Release Check

```sh
python3 scripts/release_check.py
```

Runs the full local release sequence:

1. Regenerate deployment files.
2. Verify static links/assets/sitemap.
3. Audit static social/video widget policy.
4. Audit form integration target policy.
5. Smoke-test local HTTP serving.
6. Audit top side navigation and unique internal HTTP targets.
7. Build `_deploy/urogyne-static/`.
8. Audit `_deploy/urogyne-static/`.
9. Smoke-test `_deploy/urogyne-static/` as the served document root.
10. Build `_deploy/urogyne-static.zip`.
11. Audit `_deploy/urogyne-static.zip`.
12. Audit Apache `.htaccess`.
13. Audit local redirect fallback HTML.
14. Generate `_deploy/SHA256SUMS`.
15. Verify checksums.

## Audit External References

```sh
python3 scripts/audit_external_references.py
```

Generates `external-references-audit.md` from `_deploy/urogyne-static/` when the package exists. Use this before production decisions for ShopMaker, Form Mailer, SNS widgets, YouTube embeds, and outbound references.
