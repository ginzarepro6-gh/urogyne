# Production Readiness

Date: 2026-04-25

This file lists the remaining production decisions and execution steps for deploying the static `urogyne.jp` migration.

The static package itself is ready for staging review. Operational services still need owner/provider decisions before production cutover.

## Confirmed Production Choices

| Area | Decision | Status |
| --- | --- | --- |
| Server config | Use Apache `.htaccess`. | Generated `.htaccess` is included in the upload package and contains the six redirects plus custom 404 handling. |
| SNS widgets | Replace dynamic widgets with static links/images. | Applied. X/Twitter widget loader and Instagram feed JS/CDN data were removed. Profile/share links remain as static outbound links. |
| YouTube embeds | Replace iframe embeds with static link cards. | Applied. YouTube iframe embeds were replaced with links that open videos on YouTube. |

## Current Package

| Item | Status |
| --- | --- |
| Upload directory | `_deploy/urogyne-static/` |
| Upload zip | `_deploy/urogyne-static.zip` |
| Checksums | `_deploy/SHA256SUMS` |
| Package files | 1602 |
| Packaged HTML pages | 226 |
| Archive size | 284.8 MB |
| Release check | Passing |
| Representative package screenshots | 14 files / 0 failures |
| Screenshot review sheet | `screenshots/package-preupload-review.html` |

Preferred local check:

```sh
python3 scripts/release_check.py
```

Current result:

```text
release_check: OK
```

## Required Decisions

| Area | Default production choice | Why it matters | Verification |
| --- | --- | --- | --- |
| Hosting type | Apache with `.htaccess`. | Redirect and 404 rules will be handled by the generated `.htaccess`. | Confirm `.htaccess` is enabled, then run `scripts/verify_deployed_site.py`. |
| Production domain | Keep `https://urogyne.jp` unless moving to a different final domain. | `sitemap.xml`, `robots.txt`, and many source-derived absolute references currently point to `https://urogyne.jp`. | If changed, update `BASE_URL` in `scripts/generate_deployment_files.py`, decide same-host absolute-link replacement policy, then rerun `scripts/release_check.py`. |
| Redirect aliases | Configure the six aliases as real server redirects. | Local HTML aliases exist, but HTTP redirects are better for SEO and parity. | `python3 scripts/verify_deployed_site.py --base-url <url>` |
| `/2024/05/` | Keep custom 404 unless explicitly creating/redirecting it. | The live source currently returns 404 despite sitemap inventory. | Request `<base-url>/2024/05/` after deployment. |
| ShopMaker | Keep existing ShopMaker only if the account accepts orders from the migrated domain. | 253 cart/order forms depend on `www.shopmaker.jp`. | Test the 27 unique payload groups in `purchase-integration-audit.md`. |
| Contact form | Keep Pro Form Mailer only if account, domain, anti-spam, and thanks behavior are confirmed. | `contact/index.html` posts to Pro Form Mailer. | Submit a staging test and confirm email/thanks behavior. |
| Medical document request | Choose a real backend if this form must work. | `products/docment/index.html` has `action=""` on both live and local sources. | Submit from staging after backend decision. |
| SNS widgets | Static links/images. | Dynamic widget JavaScript was removed; outbound social/profile/share links remain. | `python3 scripts/audit_static_widget_policy.py` |
| YouTube embeds | Static link cards. | Iframe embeds were removed to avoid third-party runtime embeds. | `python3 scripts/audit_static_widget_policy.py` and spot-check video pages. |
| Analytics | Add new analytics only after IDs and privacy/consent policy are confirmed. | Old GTM, Clarity, Yahoo tag, A8, and TypeSquare references were removed. | Re-run `scripts/verify_static_site.py` after adding tags. |

## Deployment Sequence

1. Run `python3 scripts/release_check.py` locally.
2. Upload `_deploy/urogyne-static/` contents, or upload/extract `_deploy/urogyne-static.zip`.
3. Confirm the public document root points to the extracted static site, not the repository root.
4. Confirm Apache allows `.htaccess`; keep the generated `.htaccess` at the document root.
5. Run `python3 scripts/audit_apache_htaccess.py` locally before upload if the package/archive were regenerated manually.
6. Run `python3 scripts/audit_form_policy.py` and confirm only the expected form targets exist.
7. Run `python3 scripts/audit_production_domain.py` and confirm the expected production base URL is still correct.
8. Run `python3 scripts/verify_deployed_site.py --base-url <staging-or-production-url>`.
9. If redirects are not configured yet, run `python3 scripts/verify_deployed_site.py --base-url <url> --skip-redirects` first, then rerun without `--skip-redirects` after redirect setup.
10. Refresh representative package screenshots with `python3 scripts/capture_package_screenshots.py` and `python3 scripts/generate_package_screenshot_review.py` if the package was regenerated after visual changes.
11. Test ShopMaker, Pro Form Mailer, and document request behavior based on the decisions above.

## Representative Visual Checks

Desktop width 1280px:

- `/`
- `/item/`
- `/femicushion/`
- `/other/`
- `/option/`
- `/contact/`
- `/medical_institution/`
- `/column/`

Mobile width 375px:

- `/`
- `/item/`
- `/lp_femicushion/`
- `/lp_xhold/`
- `/contact/`

## External Dependencies To Decide

Use `external-references-audit.md` for the complete list.

Top dependencies:

| Host | Count | Decision |
| --- | ---: | --- |
| `www.instagram.com` | 1146 | Static profile/post links remain; dynamic feed JS/CDN data removed. |
| `twitter.com` | 674 | Static share/profile links remain; widget loader removed. |
| `www.facebook.com` | 535 | Static share/social links remain. |
| `www.shopmaker.jp` | 471 | Keep existing cart/order flow or replace. |
| `www.femicushion.com` | 233 | Keep as external owned/related site unless separately migrated. |
| `www.youtube.com` / `youtube.com` | 211 | Static video links remain; iframe embeds removed. |
| `line.me` | 103 | Confirm destination/account. |
| `b.hatena.ne.jp` | 103 | Keep or remove share links. |

## Final Handoff Outputs

| File | Purpose |
| --- | --- |
| `handoff.md` | Short upload/staging handoff. |
| `deployment-checklist.md` | Detailed technical pre-launch checklist. |
| `staging-verification.md` | Post-upload staging verification runbook. |
| `server-config.md` | Server-specific redirect and 404 notes. |
| `integration-audit.md` | Static/operational boundary summary. |
| `visual-qa-notes.md` | Representative screenshot review notes. |
| `purchase-integration-audit.md` | ShopMaker and form payload details. |
| `shopmaker-form-inventory.md` | Pages containing ShopMaker forms. |
| `external-references-audit.md` | External host/reference inventory. |
| `same-domain-references-audit.md` | Same-domain absolute reference inventory for domain-change decisions. |

## Current Known Non-static Items

- ShopMaker order/cart behavior is not verified from the new domain.
- Pro Form Mailer contact submission is not verified from the new domain.
- `products/docment/index.html` needs a backend decision if the form must submit.
- `/2024/05/` remains a deliberate 404/redirect policy item.
- Analytics/tracking is intentionally absent until new IDs and policy are confirmed.
