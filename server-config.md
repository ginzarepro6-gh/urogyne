# Server Configuration Notes

Date: 2026-04-24

Use this file when deploying `_deploy/urogyne-static/` or extracting `_deploy/urogyne-static.zip` on a target server.

## Upload Root

The document root should be the contents of:

```text
_deploy/urogyne-static/
```

Do not point the public document root at the repository root unless you intentionally want to expose working files such as screenshots, scripts, and markdown audits.

## Apache

Production choice: use the generated `.htaccess`.

Keep `.htaccess` in the public document root and confirm the server allows override rules.

Recommended additions if the server does not already handle custom 404 pages:

```apache
ErrorDocument 404 /404.html
```

If `.htaccess` is disabled, copy the redirect rules from `.htaccess` into the virtual host configuration instead.

## Nginx

Not selected for the current production plan. Keep `nginx-redirects.conf` only as a fallback/reference.

Recommended minimal static config shape:

```nginx
server {
    server_name example.com;
    root /path/to/urogyne-static;
    index index.html;

    include /path/to/nginx-redirects.conf;

    error_page 404 /404.html;

    location / {
        try_files $uri $uri/ =404;
    }
}
```

Update `server_name` and paths for the real server.

## Netlify-style Hosting

Not selected for the current production plan. Keep `_redirects` only as a fallback/reference.

Add a 404 rule if the host does not automatically use `404.html`:

```text
/* /404.html 404
```

## Required Redirect Aliases

| Source path | Target path |
| --- | --- |
| `/add_purchase/` | `/option/` |
| `/first_purchase/` | `/item/` |
| `/prolapse/` | `/prolapse/intercourse/` |
| `/prolapse/urineleak/` | `/andropathy/urineleak/` |
| `/femicushion/uterine_prolapse/` | `/prolapse/uterine_prolapse/` |
| `/femicushion/insurance/` | `/prolapse/insurance/` |

## Deferred 404 Policy

`/2024/05/` currently returns 404 on the live source even though it appeared in the sitemap inventory. Until an explicit decision is made, do not fabricate content for this URL. It can fall through to `404.html`.

## Post-deploy Verification

After upload:

```sh
python3 scripts/verify_deployed_site.py --base-url https://example.com
```

If redirects are not configured yet:

```sh
python3 scripts/verify_deployed_site.py --base-url https://example.com --skip-redirects
```
