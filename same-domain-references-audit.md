# Same-domain References Audit

This report inventories absolute references to the expected production domain inside `_deploy/urogyne-static/`.

- Expected base URL: `https://urogyne.jp`
- Total references: 446

| Category | References | Files | Example |
| --- | ---: | ---: | --- |
| sitemap loc | 220 | 1 | `sitemap.xml` `https://urogyne.jp/` |
| llms URL list | 132 | 1 | `llms.txt` `https://urogyne.jp/recruit-salesassistant/` |
| other same-domain reference | 72 | 72 | `andropathy/prostate-cancer/index.html` `https://urogyne.jp/andropathy/prostate-cancer/&amp;via=【ツイート内に含めるユーザー名】&amp;hashtags=【ハッシュタグ】&amp;related=【ツイート後に表示されるユーザー】` |
| social share parameter | 16 | 16 | `column/coitalpain/index.html` `https://urogyne.jp/column/coitalpain/&amp;via=【ツイート内に含めるユーザー名】&amp;hashtags=【ハッシュタグ】&amp;related=【ツイート後に表示されるユーザー】` |
| same-domain href | 5 | 3 | `column/femicushion-recommend/index.html` `https://urogyne.jp/first_purchase/` |
| robots sitemap | 1 | 1 | `robots.txt` `https://urogyne.jp/sitemap.xml` |

## Production Note

- If the final public domain remains `https://urogyne.jp`, these references are expected.
- If deploying under a different final domain, update `BASE_URL` in `scripts/generate_deployment_files.py`, decide whether same-domain HTML/social/canonical references should be replaced, rebuild the package, and rerun this audit.
