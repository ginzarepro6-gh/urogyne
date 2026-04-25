# Same-domain References Audit

This report inventories absolute references to the expected production domain inside `public/`.

- Expected base URL: `https://urogyne.jp`
- Total references: 370

| Category | References | Files | Example |
| --- | ---: | ---: | --- |
| sitemap loc | 220 | 1 | `sitemap.xml` `https://urogyne.jp/` |
| llms URL list | 132 | 1 | `llms.txt` `https://urogyne.jp/recruit-salesassistant/` |
| other same-domain reference | 12 | 12 | `voice/23時間の散策もできるようになって本当によかっ/index.html` `https://urogyne.jp/voice/23%e6%99%82%e9%96%93%e3%81%ae%e6%95%a3%e7%ad%96%e3%82%82%e3%81%a7%e3%81%8d%e3%82%8b%e3%82%88%e3%81%86%e3%81%ab%e3%81%aa%e3%81%a3%e3%81%a6%e6%9c%ac%e5%bd%93%e3%81%ab%e3%82%88%e3%81%8b%e3%81%a3/&am` |
| social share parameter | 5 | 5 | `voice/とても助かっています/index.html` `https://urogyne.jp/voice/%e3%81%a8%e3%81%a6%e3%82%82%e5%8a%a9%e3%81%8b%e3%81%a3%e3%81%a6%e3%81%84%e3%81%be%e3%81%99/&amp;via=【ツイート内に含めるユーザー名】&amp;hashtags=【ハッシュタグ】&amp;related=【ツイート後に表示されるユーザー】` |
| robots sitemap | 1 | 1 | `robots.txt` `https://urogyne.jp/sitemap.xml` |

## Production Note

- If the final public domain remains `https://urogyne.jp`, these references are expected.
- If deploying under a different final domain, update `BASE_URL` in `scripts/generate_deployment_files.py`, decide whether same-domain HTML/social/canonical references should be replaced, rebuild the package, and rerun this audit.
