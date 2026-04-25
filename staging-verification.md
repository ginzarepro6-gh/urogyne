# Staging Verification Runbook

Date: 2026-04-25

Use this after uploading `_deploy/urogyne-static/` or extracting `_deploy/urogyne-static.zip` to a staging or production-like server.

## 1. Confirm Upload Target

Upload the contents of:

```text
_deploy/urogyne-static/
```

The server document root should contain files such as:

```text
index.html
.htaccess
404.html
sitemap.xml
robots.txt
assets/
wp-content/
deployment-manifest.json
```

Do not point the public document root at the repository root. The repository root contains working files such as `screenshots/`, `scripts/`, markdown audits, and drafts.

## 2. Confirm Apache Handling

The selected production config is Apache `.htaccess`.

Expected server behavior:

- `/.htaccess` is not publicly downloadable.
- `/404.html` returns the custom 404 page content.
- Unknown paths use the custom 404 page.
- The six redirect aliases return real HTTP redirects if Apache overrides are enabled.

Redirect aliases:

| Source | Target |
| --- | --- |
| `/add_purchase/` | `/option/` |
| `/first_purchase/` | `/item/` |
| `/prolapse/` | `/prolapse/intercourse/` |
| `/prolapse/urineleak/` | `/andropathy/urineleak/` |
| `/femicushion/uterine_prolapse/` | `/prolapse/uterine_prolapse/` |
| `/femicushion/insurance/` | `/prolapse/insurance/` |

## 3. Run Deployed-site Verification

From the repository root:

```sh
python3 scripts/verify_deployed_site.py --base-url https://staging.example.com
```

If redirects are not enabled yet:

```sh
python3 scripts/verify_deployed_site.py --base-url https://staging.example.com --skip-redirects
```

Expected shape:

```text
deployed_path_failures: 0
redirect_failures: 0
```

Do not accept deployment as ready until both path failures and redirect failures are 0, unless redirects are intentionally deferred and documented.

## 4. Visual Spot-check Pages

Check desktop around 1280px:

- `/`
- `/item/`
- `/femicushion/`
- `/option/`
- `/contact/`
- `/lp_femicushion/`
- `/lp_xhold/`

Check mobile around 375px:

- `/`
- `/item/`
- `/contact/`
- `/lp_femicushion/`
- `/lp_xhold/`

Local reference review sheet:

```text
screenshots/package-preupload-review.html
```

If the staging page differs meaningfully from the package screenshots, first check whether server-side compression, missing files, permissions, or `.htaccess` routing changed asset delivery.

## 5. Test Operational Integrations

These are not proven by static HTML verification:

| Area | Required staging test |
| --- | --- |
| ShopMaker cart/order | Test one representative form from each of the 27 payload groups in `purchase-integration-audit.md`. |
| Contact form | Submit a test from `/contact/` and confirm Pro Form Mailer delivery and thanks behavior. |
| Medical document request | Decide backend behavior for `products/docment/index.html`; current live/local form has `action=""`. |
| SNS/static links | Spot-check static YouTube cards and SNS/profile/share links. |
| Analytics | Add only after IDs and privacy/consent policy are confirmed. |

## 6. Domain Policy

Current package assumes:

```text
https://urogyne.jp
```

Before production cutover, confirm whether the final public domain is exactly `https://urogyne.jp`.

If the final domain changes:

1. Update `BASE_URL` in `scripts/generate_deployment_files.py`.
2. Decide replacement policy for same-domain absolute references using `same-domain-references-audit.md`.
3. Rebuild with `python3 scripts/release_check.py`.
4. Re-upload the regenerated package.

## 7. Known Expected Exception

`/2024/05/` currently returns 404 on the live source despite appearing in historical sitemap inventory.

Default staging handling:

- Keep as custom 404 unless an explicit redirect or recreated archive page is requested.

## 8. Acceptance For Handoff

Staging is ready for final owner review when:

- `verify_deployed_site.py` reports 0 path failures.
- Redirect verification reports 0 failures, or redirect deferral is explicitly documented.
- Representative desktop/mobile pages visually match the package screenshot review.
- ShopMaker and Pro Form Mailer behavior is tested or explicitly deferred.
- `/2024/05/` handling is accepted.
- Final public domain policy is accepted.
