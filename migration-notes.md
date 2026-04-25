# Migration Notes

## Current State

- `AGENTS.md` and `plan.md` define the migration process.
- Live sitemap was refreshed on 2026-04-24.
- `site-inventory.md` now contains all 182 URLs found in sitemap files.
- `assets-inventory.md` contains a first-pass asset list from the top page.
- The earlier hand-built top page was archived to `drafts/index-handbuilt-v1.html`.
- The active top page was replaced with a live HTML snapshot from https://urogyne.jp/ for much higher visual parity.
- The earlier hand-built product list / first purchase page was archived to `drafts/item/index-handbuilt-v1.html`.
- The active product list / first purchase page was replaced with a live HTML snapshot from https://urogyne.jp/item/ for higher visual parity.

## Confirmed Live Sources

- Top page: https://urogyne.jp/
- Sitemap index: https://urogyne.jp/sitemap.xml
- Page sitemap: https://urogyne.jp/page-sitemap.xml
- Post sitemap: https://urogyne.jp/post-sitemap.xml
- Category sitemap: https://urogyne.jp/category-sitemap.xml
- Column category sitemap: https://urogyne.jp/column_category-sitemap.xml
- Archive sitemap: https://urogyne.jp/archives-sitemap.xml

## Decisions

- The requester is the original creator/authorized maintainer, so source text, images, PDFs, structure, and design elements can be reused for the migration.
- The project should preserve the existing site rather than redesign it.
- Visual fidelity now takes priority over "cleaner" redesign. The first implementation of the top page drifted too far toward a new card-based design, so the working rule was tightened in `plan.md`: screenshot mismatch must drive layout revisions before moving on.
- For pages where hand-built markup cannot quickly reach near-perfect parity, the new default is to import the live HTML snapshot first, then progressively localize assets and integrations.
- Static HTML/CSS/JS reproduction comes first.
- Contact, purchase, payment, WordPress plugins, SNS embeds, and email delivery are integration tasks unless explicitly configured.
- Monthly archive pages are priority C by default; preserve or redirect them after Priority A pages are complete.

## Technical Notes

- Local Python HTTPS certificate verification failed when using `urllib`; use `curl` or configure certificates for future automated sitemap fetches.
- The current directory is not a git repository, so validate changes by file reads and local browser/server checks.
- Some live top-page image URLs use `http://urogyne.jp/...`; prefer normalized local asset paths in the migrated site.
- Local server smoke check passed for `index.html` on 2026-04-24: `python3 -m http.server` returned HTTP 200 and the rendered HTML contained the core top-page sections.
- Local asset reference check passed for `index.html`: 21 local `src`/`href` references were found and none were missing.
- After the top-page visual correction, local asset reference check passed for `index.html`: 23 local `src`/`href` references were found and none were missing.
- Top-page screenshot comparison was captured before and after correction:
  - Live desktop baseline: `screenshots/urogyne-top-live-1280-before-fix.png`
  - Local desktop before correction: `screenshots/urogyne-top-local-1280-before-fix.png`
  - Local desktop correction pass 2: `screenshots/urogyne-top-local-1280-iteration2.png`
  - Local desktop correction pass 3: `screenshots/urogyne-top-local-1280-iteration3.png`
  - Live mobile baseline: `screenshots/urogyne-top-live-375-iteration3.png`
  - Local mobile correction pass 3: `screenshots/urogyne-top-local-375-iteration3.png`
- Top-page comparison note: desktop skeleton is now much closer to the live site because it uses the left fixed side navigation, a 980px source-like main column, image-led first view, centered CTAs, and tighter source-like section spacing. Remaining mismatch: the local page still uses simplified static section markup and does not exactly reproduce every WordPress slider/SNS/media block or side-nav dropdown behavior.
- Top-page snapshot import comparison:
  - Live desktop: `screenshots/urogyne-top-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-top-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-top-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-top-local-375-snapshot-import.png`
- Top-page snapshot import note: desktop and mobile screenshots are now near-identical because `index.html` is based on the live HTML and still references the live CSS/assets/scripts. Current technical debt is that `index.html` has 155 remote references that must be localized or integration-classified before final server handoff.
- Top-page asset localization pass 1 completed: 61 same-domain static assets were copied under `assets/live/`, and direct CSS/JS/image references in `index.html` were rewritten locally. Remaining remote references dropped to 103 and are mostly internal links, external CDN/service links, tracking tags, ShopMaker, YouTube, Instagram, and X/Twitter.
- Local HTTP smoke check after top-page asset localization passed: `http://127.0.0.1:8771/` returned HTTP 200 and local direct references had no missing files.
- Top-page remote reference cleanup pass 2 completed: same-site links were converted to root-relative paths, Slick and Font Awesome were vendored under `assets/vendor/`, external jQuery was replaced with the copied WordPress jQuery, and GTM/Yahoo/A8 tracking tags were removed as static-migration noise.
- Top-page remaining remote references after cleanup pass 2: 21. These are external service links/embeds for TypeSquare, ShopMaker, YouTube, Instagram, X/Twitter, Facebook, My Road Online, and the English FemiCushion site.
- Local HTTP smoke check after cleanup pass 2 passed: `http://127.0.0.1:8772/` returned HTTP 200 and local references had no missing files.
- Vendor dependency completion pass completed: Font Awesome webfonts and Slick loader/font files were copied so vendored CSS does not depend on missing relative assets.
- Local HTTP smoke check after vendor dependency completion passed: `http://127.0.0.1:8773/` returned HTTP 200. Local direct references: 155; missing local references: 0.
- Screenshot recapture after vendor dependency completion is still pending because the Playwright browser backend reported `Target page, context or browser has been closed` during this pass.
- Python Playwright screenshot capture is available and was used after MCP Playwright became unavailable.
- Top-page localized verification screenshots were captured:
  - Live desktop: `screenshots/urogyne-top-live-1280-localized-verify.png`
  - Local desktop: `screenshots/urogyne-top-local-1280-localized-verify.png`
  - Live mobile: `screenshots/urogyne-top-live-375-localized-verify.png`
  - Local mobile: `screenshots/urogyne-top-local-375-localized-verify.png`
- Product list page snapshot import completed:
  - Same-domain static assets for `/item/` were copied under `assets/live/`.
  - Direct local references in `item/index.html`: 133; missing local references: 0.
  - Remaining remote references in `item/index.html`: 12, mostly ShopMaker, SNS links, TypeSquare, and the English FemiCushion website.
- Product list page snapshot comparison:
  - Live desktop: `screenshots/urogyne-item-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-item-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-item-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-item-local-375-snapshot-import.png`
- CSS/internal background asset cleanup completed after snapshot imports. Missing runtime 404s from local CSS images were fixed by copying `checkbox-icon.png`, item arrow/cart icons, and top CTA/background images.
- Bad `ogp.png` captures were removed. The live `ogp.png` URL currently returns HTML/404, so OGP/Twitter images now point to the local main visual image instead.
- Full local browser smoke pass for `/`, `/item/`, and `/option/` completed with no server-side 404s after cleanup.
- Option/additional-purchase page snapshot import completed:
  - Active page: `option/index.html`
  - Direct local references: 122; missing local references: 0.
  - Remaining remote references: 23, mostly ShopMaker forms and SNS/external links.
  - Live desktop: `screenshots/urogyne-option-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-option-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-option-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-option-local-375-snapshot-import.png`
- Femicushion product page snapshot import completed:
  - Active page: `femicushion/index.html`
  - Direct local references: 183; missing local references: 0.
  - Remaining remote references: 32, mostly ShopMaker forms and SNS/external links.
  - Live desktop: `screenshots/urogyne-femicushion-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-femicushion-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-femicushion-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-femicushion-local-375-snapshot-import.png`
- Additional Femicushion runtime assets copied after screenshot pass: `recommend-icon.png` and `ttl_mr1c-2025.png`.
- Femicushion served HTML no longer contains TypeSquare, smart-quoted TypeSquare URLs, or the broken `ogp.png` reference. A stale Playwright request for the old smart-quoted TypeSquare URL was observed once, but the served HTML check showed no matching source string.
- X Hold product page snapshot import completed:
  - Active page: `other/index.html`
  - Direct local references: 75; missing local references: 0.
  - Remaining remote references: 6, mostly ShopMaker and SNS/external links.
  - Live desktop: `screenshots/urogyne-other-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-other-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-other-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-other-local-375-snapshot-import.png`
- Additional X Hold runtime asset copied after screenshot pass: `checkbox-icon-other.png`.
- X Hold served HTML no longer contains TypeSquare or broken `ogp.png` references. A stale Playwright request for the old smart-quoted TypeSquare URL was observed once, but source search found no matching string in active page or live assets.
- Femicushion Happiness product page snapshot import completed:
  - Active page: `femicushion-happiness/index.html`
  - Direct local references: 86; missing local references: 0.
  - Remaining remote references: 20, mostly LINE, SNS share/profile links, FemiCushion English site, and ShopMaker/external integration links.
  - Live desktop: `screenshots/urogyne-femicushion-happiness-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-femicushion-happiness-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-femicushion-happiness-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-femicushion-happiness-local-375-snapshot-import.png`
- Lymph product page snapshot import completed:
  - Active page: `lymph/index.html`
  - Direct local references: 50; missing local references: 0.
  - Remaining remote references: 19, mostly Google Fonts, marketplace purchase links, LINE, and SNS/external links.
  - Live desktop: `screenshots/urogyne-lymph-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-lymph-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-lymph-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-lymph-local-375-snapshot-import.png`
- Lymph Slim product page snapshot import completed:
  - Active page: `lymph-slim/index.html`
  - Direct local references: 65; missing local references: 0.
  - Remaining remote references: 22, mostly Google Fonts, LINE, SNS/external links, and an external guideline link.
  - Live desktop: `screenshots/urogyne-lymph-slim-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-lymph-slim-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-lymph-slim-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-lymph-slim-local-375-snapshot-import.png`
- Additional runtime/localization fixes completed for the product pages:
  - Japanese filename assets for Lymph/Lymph Slim were URL-encoded and copied locally.
  - Preview-domain Lymph Slim images were replaced with local `assets/live/wp-content/uploads/2025/07/` images.
  - The Femicushion pamphlet PDF was copied locally.
  - Slick theme CSS was vendored.
  - GTM, Yahoo tag iframe, A8, TypeSquare, and Microsoft Clarity tracking code were removed from the newly imported pages.
- Local browser smoke pass for `/femicushion-happiness/`, `/lymph/`, and `/lymph-slim/` completed with no server-side 404s.
- Pelvic organ prolapse explanation page snapshot import completed:
  - Active page: `prolapse/prolapse/index.html`
  - Direct local references: 88; missing local references: 0.
  - Remaining remote references: 32, mostly SNS share/profile links, marketplace purchase links, LINE, and medical/reference external links.
  - Live desktop: `screenshots/urogyne-prolapse-prolapse-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-prolapse-prolapse-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-prolapse-prolapse-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-prolapse-prolapse-local-375-snapshot-import.png`
- Urogynecology page snapshot import completed:
  - Active page: `prolapse/urogynecology/index.html`
  - Direct local references: 64; missing local references: 0.
  - Remaining remote references: 46, mostly SNS share/profile links, marketplace purchase links, LINE, and clinic/hospital external links.
  - Live desktop: `screenshots/urogyne-prolapse-urogynecology-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-prolapse-urogynecology-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-prolapse-urogynecology-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-prolapse-urogynecology-local-375-snapshot-import.png`
- Additional article-page runtime/localization fixes completed:
  - WordPress `srcset` candidate images were copied locally and rewritten, not just primary `src` images.
  - Nested-page relative paths were corrected for `../../assets/...`.
  - GTM, Yahoo tag iframe, A8, TypeSquare, and Microsoft Clarity tracking code were removed from the newly imported pages.
- Local browser smoke pass for `/prolapse/prolapse/` and `/prolapse/urogynecology/` completed with no server-side 404s.
- Medical institution page snapshot import completed:
  - Active page: `medical_institution/index.html`
  - Direct local references: 35; missing local references: 0.
  - Remaining remote references: 327, mostly hospital/clinic outbound links plus ShopMaker, LINE, and SNS links.
  - Live desktop: `screenshots/urogyne-medical_institution-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-medical_institution-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-medical_institution-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-medical_institution-local-375-snapshot-import.png`
- Medical professionals/products page snapshot import completed:
  - Active page: `products/index.html`
  - Direct local references: 35; missing local references: 0.
  - Remaining remote references: 13, mostly ShopMaker, LINE, SNS links, and the English FemiCushion site.
  - Live desktop: `screenshots/urogyne-products-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-products-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-products-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-products-local-375-snapshot-import.png`
- Medical institution page note: source HTML references `/wp-content/themes/urogyne-jp_0.1/img/clinics-banner.png`, but the live source URL currently returns 404. The broken empty-link banner block was removed instead of fabricating this missing source asset.
- Local browser smoke pass for `/medical_institution/` and `/products/` completed with no server-side 404s.
- Company page snapshot import completed:
  - Active page: `company/index.html`
  - Direct local references: 40; missing local references: 0.
  - Remaining remote references: 14, mostly ShopMaker, LINE, SNS links, My Road Online, and the English FemiCushion site.
  - Live desktop: `screenshots/urogyne-company-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-company-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-company-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-company-local-375-snapshot-import.png`
- FAQ page snapshot import completed:
  - Active page: `faq/index.html`
  - Direct local references: 80; missing local references: 0.
  - Remaining remote references: 15, mostly YouTube, hospital, LINE, ShopMaker, and SNS links.
  - Live desktop: `screenshots/urogyne-faq-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-faq-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-faq-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-faq-local-375-snapshot-import.png`
- Legal/commercial transaction page snapshot import completed:
  - Active page: `tokusyo/index.html`
  - Direct local references: 38; missing local references: 0.
  - Remaining remote references: 13, mostly ShopMaker, LINE, SNS links, and the English FemiCushion site.
  - Live desktop: `screenshots/urogyne-tokusyo-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-tokusyo-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-tokusyo-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-tokusyo-local-375-snapshot-import.png`
- Contact page snapshot import completed:
  - Active page: `contact/index.html`
  - Direct local references: 39; missing local references: 0.
  - Remaining remote references: 13, mostly ShopMaker, LINE, SNS links, and the English FemiCushion site.
  - Live desktop: `screenshots/urogyne-contact-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-contact-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-contact-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-contact-local-375-snapshot-import.png`
- Contact page remains `Needs integration`: the visual snapshot exists, but backend form submission, email delivery, spam protection, and thanks-page behavior still need a real provider/backend decision.
- FAQ page note: source HTML references `/wp-content/themes/urogyne-jp_0.1/img/clinics-banner.png`, but the live source URL currently returns 404. The broken empty-link banner block was removed instead of fabricating this missing source asset.
- Local browser smoke pass for `/company/`, `/faq/`, `/tokusyo/`, and `/contact/` completed with no server-side 404s.
- Column index snapshot import completed:
  - Active page: `column/index.html`
  - Direct local references: 97; missing local references: 0.
  - Remaining remote references: 13, mostly ShopMaker, LINE, SNS links, and the English FemiCushion site.
  - Live desktop: `screenshots/urogyne-column-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-column-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-column-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-column-local-375-snapshot-import.png`
- News index snapshot import completed:
  - Active page: `news/index.html`
  - Direct local references: 47; missing local references: 0.
  - Remaining remote references: 13, mostly ShopMaker, LINE, SNS links, and the English FemiCushion site.
  - Live desktop: `screenshots/urogyne-news-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-news-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-news-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-news-local-375-snapshot-import.png`
- Media page snapshot import completed:
  - Active page: `media/index.html`
  - Direct local references: 71; missing local references: 0.
  - Remaining remote references: 28, mostly external media/publication links plus ShopMaker, LINE, and SNS links.
  - Live desktop: `screenshots/urogyne-media-live-1280-snapshot-import.png`
  - Local desktop: `screenshots/urogyne-media-local-1280-snapshot-import.png`
  - Live mobile: `screenshots/urogyne-media-live-375-snapshot-import.png`
  - Local mobile: `screenshots/urogyne-media-local-375-snapshot-import.png`
- Top-linked news/article snapshot imports completed:
  - `news/beltless-femi-cushion/index.html`
  - `news/press-release-01/index.html`
  - `news/press-release-02/index.html`
  - `news/press260227/index.html`
  - `news/press260316/index.html`
  - `column/selfcheck/index.html`
  - `column/causes_lymphedema/index.html`
- Top-linked article screenshot comparison completed at 1280px and 375px for all 7 pages above.
- Additional list/article runtime asset fix completed: the live CSS references missing `img/news/navi_arrow_right@2x.png` and `img/news/navi_arrow_left@2x.png`; the live URLs return 404, so local copies were filled with the existing theme arrow asset and this source-side missing asset is documented here.
- Local browser smoke pass for column/news/media indexes and the 7 top-linked articles completed with no server-side 404s after the arrow fallback.
- Column category archive snapshot imports completed:
  - `column_category/xhold/index.html`
  - `column_category/fem-cushion/index.html`
  - `column_category/pessary/index.html`
  - `column_category/lva/index.html`
  - `column_category/prostate-cancer/index.html`
  - `column_category/incontinence/index.html`
  - `column_category/menopause/index.html`
  - `column_category/pelvic-organ-prolapse/index.html`
- Regular category archive snapshot imports completed:
  - `category/news/index.html`
  - `category/column/index.html`
  - `category/prolapse/index.html`
- Category/archive implementation notes:
  - All 11 category/archive pages have direct local references with missing local references: 0.
  - Remaining remote references are mostly ShopMaker, LINE, SNS, and English FemiCushion outbound links.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 11 category/archive pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Remaining A-priority archive/support snapshot imports completed:
  - `category/femicushion/index.html`
  - `category/andropathy/index.html`
  - `voice/index.html`
  - `femicushion_outpatient/index.html`
- Remaining A-priority page implementation notes:
  - All 4 pages have direct local references with missing local references: 0 after fixing line breaks embedded in `voice/` image `src` attributes.
  - `voice/` customer images were copied locally under `assets/live/wp-content/uploads/2022/`.
  - `femicushion_outpatient/` keeps YouTube and clinic links as external integrations.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 4 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Footer/legal page snapshot imports completed:
  - `editionalpolicy/index.html`
  - `linkpolicy/index.html`
- Footer/legal implementation notes:
  - Both pages have direct local references with missing local references: 0.
  - `linkpolicy/` copied same-domain PDF assets locally: `femicushion_handling_instructions.pdf`, `order.pdf`, `0502_A3pamphlet_Naka_2025.pdf`, and `femicushion_pamphlet_2022.pdf`.
  - Remaining remote references are external legal/medical reference sites, ShopMaker, LINE, SNS, and English FemiCushion outbound links.
  - Live/local screenshot comparison was captured at 1280px and 375px for both pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Additional A-priority page snapshot imports completed:
  - `products/docment/index.html`
  - `femicushion/howtouse-femicushion/index.html`
  - `femicushion/f-cushion/index.html`
- Additional A-priority page implementation notes:
  - All 3 pages have direct local references with missing local references: 0.
  - `products/docment/` copied `docment_medical.pdf` locally.
  - Runtime CSS assets `link__item--hover.png` and `link__item--icon--banner.png` were copied after a local screenshot pass exposed 404s.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 3 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s after runtime asset cleanup.
- B-priority fixed/thanks/support page snapshot imports completed:
  - `first_purchase/thanks/index.html`
  - `add_purchase/thanks/index.html`
  - `contact/thanks/index.html`
  - `products/tvm/index.html`
  - `add_purchase_confirm/index.html`
  - `nagao/index.html`
  - `attention/index.html`
  - `products/docment/confirm/index.html`
  - `products/docment/thanks/index.html`
  - `products/info/index.html`
  - `other-s/index.html`
  - `contact_thanks/index.html`
  - `first_thanks/index.html`
  - `add_thanks/index.html`
  - `other/first_thanks/index.html`
  - `mitui/index.html`
  - `outpatient/index.html`
  - `returns/index.html`
  - `femicushion-thesis/index.html`
  - `company-en/index.html`
  - `interview/index.html`
  - `lp-femicushion-happiness/index.html`
  - `lympha_slim_series/index.html`
  - `manifacture/index.html`
- B-priority fixed/thanks/support implementation notes:
  - All 24 pages have direct local references with missing local references: 0 after cleanup.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 24 pages.
  - Confirmation pages and form-derived pages are visually reproduced but remain `Needs integration` where backend submission, validation, or redirect behavior is required.
  - `lp-femicushion-happiness/` had an extensionless live banner reference; it is mapped to the copied local `bnr-online-xmascampaign.png`.
  - `manifacture/` Japanese filename image and `srcset` variants were copied locally and URL-encoded in HTML so the local server resolves them correctly.
  - `outpatient/` referenced source-side missing `clinics-banner.png`; the live URL returns 404, so the broken empty-link banner block was removed instead of fabricating a replacement.
  - A clean follow-up local smoke check for `other/first_thanks/`, `other-s/`, and `outpatient/` completed without server-side 404s.
- First B-priority article/post batch snapshot imports completed:
  - `prolapse/uterine_prolapse/index.html`
  - `prolapse/suspected-disease/index.html`
  - `prolapse/intercourse/index.html`
  - `prolapse/insurance/index.html`
  - `prolapse/self-cure/index.html`
  - `andropathy/urineleak/index.html`
  - `prolapse/prolapse-surgery/index.html`
  - `prolapse/prevention/index.html`
  - `prolapse/medical-equipment-prolapse/index.html`
  - `prolapse/prolapse-pregnant/index.html`
  - `prolapse/postpartum/index.html`
  - `column/elderly-pelvic-prolapse/index.html`
  - `column/compare-before-surgery/index.html`
  - `prolapse/pelvic-floor-dysfunction/index.html`
  - `andropathy/prostate-cancer/index.html`
- First B-priority article/post implementation notes:
  - All 15 article pages have direct local references with missing local references: 0.
  - Same-domain article images and `srcset` candidates were copied locally under `assets/live/`.
  - Slick and jQuery CDN references were mapped to local vendor/WordPress copies.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 15 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Second B-priority article/post batch snapshot imports completed:
  - `column/uterine-prolapse-initialsymptom/index.html`
  - `column/urinary-incontinence/index.html`
  - `column/pessary/index.html`
  - `column/coitalpain/index.html`
  - `column/seniorcitizen/index.html`
  - `column/urinary-urge-incontinence/index.html`
  - `prolapse/uterine-prolapse-self-check/index.html`
  - `column/atrophic-vaginitis/index.html`
  - `prolapse/pelvic-floor-muscle-training/index.html`
  - `prolapse/pelvic-organ-prolapse-symptoms/index.html`
  - `column/pelvic-organ-prolapse-3-causes/index.html`
  - `column/pelvic-organ-prolapse-robotic-surgery/index.html`
  - `column/tvm-surgery/index.html`
  - `prolapse/symptoms-cause-method-of-treatment/index.html`
  - `prolapse/rectocele-description/index.html`
- Second B-priority article/post implementation notes:
  - All 15 article pages have direct local references with missing local references: 0.
  - Same-domain article images and `srcset` candidates were copied locally under `assets/live/`.
  - Slick and jQuery CDN references were mapped to local vendor/WordPress copies.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 15 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Third B-priority article/post batch snapshot imports completed:
  - `prolapse/cystocele-description/index.html`
  - `column/pelvic-organ-prolapse-may-be/index.html`
  - `prolapse/cystocele-treatment/index.html`
  - `column/urine-leakage-cause/index.html`
  - `column/femicushion-recommend/index.html`
  - `femicushion/f-cushion-en/index.html`
  - `prolapse/insurance-en/index.html`
  - `prolapse/can-postpartum-uterine-prolapse-be-cured/index.html`
  - `prolapse/understanding-early-symptoms-of-uterine-prolapse-what-to-watch-for/index.html`
  - `prolapse/to-heal-or-reverse-uterine-prolapse-by-yourself/index.html`
  - `prolapse/genital-pain-during-menopause/index.html`
  - `prolapse/what-is-uterine-prolapse-a-womans-guide-to-symptoms-and-treatment/index.html`
  - `prolapse/treatment-of-enterocele/index.html`
  - `prolapse/heavy/index.html`
  - `prolapse/standing-work/index.html`
- Third B-priority article/post implementation notes:
  - All 15 article pages have direct local references with missing local references: 0.
  - Same-domain article images and `srcset` candidates were copied locally under `assets/live/`.
  - One Japanese filename image in `understanding-early-symptoms-of-uterine-prolapse-what-to-watch-for/` required preserving the live full-width-space filename for all `srcset` variants.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 15 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Fourth B-priority article/post batch snapshot imports completed:
  - `prolapse/constipation/index.html`
  - `prolapse/birth/index.html`
  - `prolapse/obesity/index.html`
  - `prolapse/cough/index.html`
  - `prolapse/pelvisw/index.html`
  - `prolapse/pelvis/index.html`
  - `prolapse/cystocele-selfcare/index.html`
  - `femicushion/femicushion-brazil/index.html`
  - `column/uterine-prolapse-medical-examination/index.html`
  - `femicushion/menopause/index.html`
  - `column/president-mitsui-interview/index.html`
  - `column/custom-made-stockings/index.html`
  - `column/what-is-lymphedema/index.html`
  - `column/compression_stockings/index.html`
  - `column/lymphedema/index.html`
- Fourth B-priority article/post implementation notes:
  - All 15 article pages have direct local references with missing local references: 0.
  - Same-domain article images and `srcset` candidates were copied locally under `assets/live/`.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 15 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Final B-priority article/post batch snapshot imports completed:
  - `column/urinary_incontinence/index.html`
  - `column/check_lymphedema/index.html`
  - `column/elastic_stockings/index.html`
  - `prolapse/psychogenic_frequent_urination/index.html`
  - `prolapse/lack_exercise/index.html`
  - `prolapse/pelvic_floor_muscle_training/index.html`
  - `prolapse/medical_compression_stockings/index.html`
  - `prolapse/cough_urine_leakage/index.html`
  - `prolapse/childbirth_urine_leakage/index.html`
  - `prolapse/swelling_elderly/index.html`
- Final B-priority article/post implementation notes:
  - All 10 article pages have direct local references with missing local references: 0.
  - Same-domain article images and `srcset` candidates were already available or copied locally under `assets/live/`.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 10 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- C-priority recruit page snapshot imports completed:
  - `recruit-salesassistant/index.html`
  - `recruit-prmarketing/index.html`
  - `recruit-accountant/index.html`
- Recruit page implementation notes:
  - All 3 recruit pages have direct local references with missing local references: 0.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 3 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Customer voice detail page snapshot imports completed:
  - 17 `/voice/.../` detail pages linked from `voice/index.html`.
  - Local paths are decoded Japanese slug directories under `voice/*/index.html`.
- Customer voice detail implementation notes:
  - These detail pages are not listed in the sitemap index but are directly linked from the implemented `/voice/` archive.
  - All 17 detail pages have direct local references with missing local references: 0.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 17 pages.
  - Runtime CSS asset `link__item--icon.png` was copied after the screenshot pass exposed repeated local 404s.
  - A follow-up local smoke check on representative voice detail pages completed with no server-side 404s after the icon asset fix.
  - `/voice/` also links to 14 `/voice_cat/.../` prefecture category archives; these were migrated after the detail pages.
- Monthly archive snapshot imports completed:
  - 35 live monthly archives from `archives-sitemap.xml` were rebuilt as live HTML snapshots.
  - `2024/05/` was not rebuilt because the live source currently returns 404 even though it is listed in the inventory.
- Monthly archive implementation notes:
  - All 35 implemented archive pages have direct local references with missing local references: 0.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 35 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
  - `2024/05/` is recorded as a redirect/404 policy item rather than fabricating a page that does not currently exist live.
- Customer voice category archive snapshot imports completed:
  - 14 `/voice_cat/.../` prefecture category archives linked from `/voice/`.
- Customer voice category implementation notes:
  - All 14 category pages have direct local references with missing local references: 0.
  - Live/local screenshot comparison was captured at 1280px and 375px for all 14 pages.
  - Local browser smoke pass for these pages completed with no server-side 404s.
- Final internal-link audit additions completed:
  - `lp_femicushion/index.html`
  - `lp_xhold/index.html`
  - `item/item_2289/index.html`
  - `item/item_2379/index.html`
  - `item/item_2399/index.html`
  - `column/page/2/index.html`
  - `column_category/fem-cushion/page/2/index.html`
  - `column_category/pelvic-organ-prolapse/page/2/index.html`
  - `andropathy/index.html`
  - `column/howtouse-femicushion/index.html`
  - `other/first_purchase/index.html`
  - `llms.txt`
- Final internal-link audit notes:
  - Redirect aliases were added for live redirect paths: `first_purchase/`, `add_purchase/`, `prolapse/`, `prolapse/urineleak/`, `femicushion/uterine_prolapse/`, and `femicushion/insurance/`.
  - Same-domain PDFs `xhold_order_2024.pdf` and `xhold_2023.pdf` were copied locally after the audit found direct PDF links.
  - LP-specific relative assets under `lp_femicushion/{css,js,images,fonts}` and `lp_xhold/{css,js,images,fonts}` were copied locally.
  - Runtime assets `lp_femicushion/images/main_sp.png`, `lp_femicushion/images/package-img_sp.jpg`, `lp_femicushion/images/ftr-cv_off_sp.png`, and item detail icons under `assets/live/wp-content/themes/urogyne-jp_0.1/img/item/` were copied after screenshot smoke checks exposed 404s.
  - Internal-link audit result after these additions: `missing_internal_routes: 0`.
  - `/wp-json` references remain intentionally ignored because they are WordPress API endpoints, not static pages.

## External Service and Form Audit

Current audit file: `integration-audit.md`.

Static reproduction and operational integrations are now separated:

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
| Production domain audit | 0 failures | `scripts/audit_production_domain.py` confirms root/package sitemap and robots files match `https://urogyne.jp`; package has 446 same-domain absolute references and 0 WordPress AJAX URL assignments. |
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
| Package screenshots | 14 files | `scripts/capture_package_screenshots.py` captured `/`, `/item/`, `/femicushion/`, `/option/`, `/contact/`, `/lp_femicushion/`, and `/lp_xhold/` from the upload package at 1280px and 375px with 0 failures. |
| Package screenshot review | 0 invalid/missing | `scripts/generate_package_screenshot_review.py` generated `screenshots/package-preupload-review.html` for visual QA. |
| Upload package audit | Passing | Required root files present, forbidden working files absent, and `deployment-manifest.json` matches package counts. |
| Upload archive | 284.5 MB | `_deploy/urogyne-static.zip` generated with 1967 archive entries, 226 HTML pages, and 0 missing required root files. |
| Upload archive audit | Passing | ZIP has 1602 file entries, 226 HTML pages, required root files present, forbidden working files absent, and manifest counts consistent. |
| Checksums | 1603 entries | `_deploy/SHA256SUMS` covers package files plus zip archive; local `shasum -a 256 -c` verification passes. |
| Package HTTP smoke | Passing locally | `scripts/smoke_upload_package.py` checked 227 package paths with 0 failures. Redirects are intentionally not checked because local Python serving does not apply `.htaccess`. |
| Deployed-site verifier | Passing locally | `scripts/verify_deployed_site.py --base-url http://127.0.0.1:4175 --skip-redirects` checked 227 package paths with 0 failures. |
| Release check | Passing | `python3 scripts/release_check.py` completes with `release_check: OK`. |

Post-cleanup representative smoke check:

| Path | Result |
| --- | --- |
| `/` | 200 |
| `/item/` | 200 |
| `/contact/` | 200 |
| `/lp_femicushion/` | 200 |
| `/lp_xhold/` | 200 |
| `/wp-content/themes/urogyne-jp_0.1/pdf/xhold_order_2024.pdf` | 200 |

Additional post-cleanup screenshots:

- `screenshots/urogyne-top-local-1280-post-integration-audit.png`
- `screenshots/urogyne-item-local-375-post-integration-audit.png`

Forms found:

| Destination | Count | Handling |
| --- | ---: | --- |
| `https://www.shopmaker.jp/pro/nc031342/cart/add` | 253 | Purchase/cart integration dependency. |
| `https://pro.form-mailer.jp/fm/service/Forms/complete` | 1 | Contact form integration dependency. |
| Empty action | 1 | Needs review before production. |

Detailed inventories and deployment notes:

- `shopmaker-form-inventory.md`: 111 pages / 253 ShopMaker forms.
- `purchase-integration-audit.md`: 27 unique ShopMaker payload groups, Pro Form Mailer contact fields, and empty-action medical document request fields.
- `external-references-audit.md`: 344 external hosts and 3923 external references classified by integration/outbound role.
- `same-domain-references-audit.md`: 446 same-domain absolute references categorized for domain-change decisions.
- `deployment-checklist.md`: redirect table, `/2024/05/` policy item, and production pre-launch checks.
- `staging-verification.md`: step-by-step post-upload checks for document root, Apache `.htaccess`, deployed URL verification, visual spot checks, integrations, and domain policy.
- `handoff.md`: concise staging/upload handoff and remaining production decisions.
- `production-readiness.md`: production decision matrix and execution sequence for final cutover.
- `server-config.md`: Apache/Nginx/Netlify-style static hosting notes.
- Generated deployment files: `sitemap.xml`, `robots.txt`, `_redirects`, `.htaccess`, and `nginx-redirects.conf`.
- Reusable scripts: `scripts/verify_static_site.py`, `scripts/staticize_external_widgets.py`, `scripts/audit_static_widget_policy.py`, `scripts/audit_form_policy.py`, `scripts/audit_production_domain.py`, `scripts/audit_same_domain_references.py`, `scripts/generate_deployment_files.py`, `scripts/smoke_http_server.py`, `scripts/audit_internal_http_targets.py`, `scripts/audit_live_sitemap.py`, `scripts/audit_live_redirects.py`, `scripts/package_static_site.py`, `scripts/audit_upload_package.py`, `scripts/smoke_upload_package.py`, `scripts/capture_package_screenshots.py`, `scripts/generate_package_screenshot_review.py`, `scripts/archive_deploy_package.py`, `scripts/audit_upload_archive.py`, `scripts/audit_apache_htaccess.py`, `scripts/audit_redirect_fallbacks.py`, `scripts/generate_checksums.py`, `scripts/verify_deployed_site.py`, `scripts/audit_external_references.py`, `scripts/release_check.py`, and `scripts/README.md`.
- The empty-action form is `products/docment/index.html`; live source check on 2026-04-24 confirmed the current site also has `method="post"` and `action=""`.

Top remaining external hosts after tracking cleanup:

| Host | Count | Handling |
| --- | ---: | --- |
| `www.instagram.com` | 1146 | SNS embed/link decision. |
| `twitter.com` | 674 | X/Twitter link/share/widget decision. |
| `www.facebook.com` | 535 | Facebook share/social link decision. |
| `www.shopmaker.jp` | 471 | Purchase/cart integration dependency. |
| `www.femicushion.com` | 233 | External English/FemiCushion site. |
| `www.youtube.com` / `youtube.com` | 211 | Static video links remain; iframe embeds removed. |
| `line.me` | 103 | LINE share/contact link decision. |
| `b.hatena.ne.jp` | 103 | Hatena share link decision. |
| `myroad-online.jp` | 39 | External article/interview references. |
- Local asset reference check passed for `item/index.html`: 22 local `src`/`href` references were found and none were missing.
- Screenshot comparison for `https://urogyne.jp/item/` was captured at desktop and mobile widths:
  - Live desktop: `screenshots/urogyne-item-live-1280.png`
  - Local desktop: `screenshots/urogyne-item-local-1280.png`
  - Live mobile: `screenshots/urogyne-item-live-375.png`
  - Local mobile: `screenshots/urogyne-item-local-375.png`
- `/item/` comparison note: main structure is preserved (campaign banners, shipping/payment guide, category tabs, three set products, select-based purchase forms, footer), but the local version uses the new shared top navigation instead of the live WordPress side navigation. This is an intentional static migration tradeoff unless exact WordPress side navigation parity is later required.

## Next Step

All currently identified A-priority static pages, category/archive shells, top-linked articles, the first B-priority fixed/thanks/support batch, all B-priority article/post pages from `post-sitemap.xml`, C-priority recruit pages, linked customer voice detail/category pages, 35 live monthly archives, and final internal-link-audit additions are now snapshot-imported. Static internal-link audit reports `missing_internal_routes: 0`. Continue with production decisions for ShopMaker, Pro Form Mailer, optional reintroduction of SNS/YouTube embeds if desired, analytics replacement if needed, deployment redirects, and redirect/404 policy for `2024/05/`. Operational forms/payment remain integration work.
