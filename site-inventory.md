# Site Inventory

Source site: https://urogyne.jp/

Last refreshed: 2026-04-24

## Summary

Live sitemap snapshot:

| Sitemap | Count | Default type | Default priority |
| --- | ---: | --- | --- |
| `sitemap-misc.xml` | 1 | Top | A |
| `page-sitemap.xml` | 49 | Fixed page | A/B by role |
| `post-sitemap.xml` | 81 | Article/post | B by default, A for current news/top-linked articles |
| `column_category-sitemap.xml` | 8 | Column category | A |
| `category-sitemap.xml` | 5 | Category | A |
| `archives-sitemap.xml` | 38 | Archive | C by default |
| Total | 182 | Mixed | Mixed |

## Status Legend

| Status | Meaning |
| --- | --- |
| Not started | URL is inventoried but not rebuilt yet. |
| In progress | Implementation is actively being worked on. |
| Implemented | Migrated page exists locally. |
| Needs integration | Static layout may be possible, but live behavior needs backend/external service work. |
| Deferred | Not planned for the first migrated release. |

## Priority A Targets

These pages should be rebuilt first because they are visible in the main navigation, footer, product flows, or top-page content.

| URL | Type | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| https://urogyne.jp/ | Top | A | Implemented | Primary homepage rebuilt as a live HTML snapshot in `index.html` for high-fidelity parity; direct local references have no missing files. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/item/ | Product/purchase page | A | Implemented | Rebuilt as a live HTML snapshot in `item/index.html` for high-fidelity parity; ShopMaker cart remains external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/option/ | Purchase/form page | A | Implemented | Rebuilt as a live HTML snapshot in `option/index.html`; ShopMaker forms remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `femicushion/index.html`; ShopMaker forms remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/other/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `other/index.html`; ShopMaker/SNS links remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion-happiness/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `femicushion-happiness/index.html`; LINE/SNS links remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/lymph/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `lymph/index.html`; marketplace/LINE/SNS links remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/lymph-slim/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `lymph-slim/index.html`; LINE/SNS and external guideline links remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/prolapse/ | Article/page | A | Implemented | Rebuilt as a live HTML snapshot in `prolapse/prolapse/index.html`; medical/SNS/marketplace links remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/medical_institution/ | Medical institution page | A | Implemented | Rebuilt as a live HTML snapshot in `medical_institution/index.html`; 300+ hospital/clinic external links remain external. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/urogynecology/ | Article/page | A | Implemented | Rebuilt as a live HTML snapshot in `prolapse/urogynecology/index.html`; clinic/SNS/marketplace links remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/products/ | Medical professionals page | A | Implemented | Rebuilt as a live HTML snapshot in `products/index.html`; ShopMaker/LINE/SNS links remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/company/ | Company/legal page | A | Implemented | Rebuilt as a live HTML snapshot in `company/index.html`; external interview/SNS links remain external. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/faq/ | FAQ page | A | Implemented | Rebuilt as a live HTML snapshot in `faq/index.html`; YouTube/hospital/SNS links remain external. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/contact/ | Contact page | A | Needs integration | Rebuilt as a live HTML snapshot in `contact/index.html`; visual form/page captured, backend behavior still needs integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/tokusyo/ | Company/legal page | A | Implemented | Rebuilt as a live HTML snapshot in `tokusyo/index.html`; ShopMaker/LINE/SNS links remain external. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/ | Column index | A | Implemented | Rebuilt as a live HTML snapshot in `column/index.html`; article cards link to migrated and pending articles. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/news/ | News index | A | Implemented | Rebuilt as a live HTML snapshot in `news/index.html`; top-linked news articles migrated. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/media/ | Media page | A | Implemented | Rebuilt as a live HTML snapshot in `media/index.html`; external media links remain outbound. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/voice/ | Archive/customer voice | A | Implemented | Rebuilt as a live HTML snapshot in `voice/index.html`; customer voice detail pages remain B/C follow-up. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/editionalpolicy/ | Company/legal page | A | Implemented | Rebuilt as a live HTML snapshot in `editionalpolicy/index.html`; external medical/legal references remain outbound. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/linkpolicy/ | Company/legal page | A | Implemented | Rebuilt as a live HTML snapshot in `linkpolicy/index.html`; linked PDFs copied locally where same-domain. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion_outpatient/ | Medical institution page | A | Implemented | Rebuilt as a live HTML snapshot in `femicushion_outpatient/index.html`; YouTube and clinic links remain external integrations. Screenshot compared at 1280px and 375px. |

## Column Categories

| URL | Type | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| https://urogyne.jp/column_category/xhold/ | Column category | A | Implemented | Rebuilt as a live HTML snapshot in `column_category/xhold/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column_category/fem-cushion/ | Column category | A | Implemented | Rebuilt as a live HTML snapshot in `column_category/fem-cushion/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column_category/pessary/ | Column category | A | Implemented | Rebuilt as a live HTML snapshot in `column_category/pessary/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column_category/lva/ | Column category | A | Implemented | Rebuilt as a live HTML snapshot in `column_category/lva/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column_category/prostate-cancer/ | Column category | A | Implemented | Rebuilt as a live HTML snapshot in `column_category/prostate-cancer/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column_category/incontinence/ | Column category | A | Implemented | Rebuilt as a live HTML snapshot in `column_category/incontinence/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column_category/menopause/ | Column category | A | Implemented | Rebuilt as a live HTML snapshot in `column_category/menopause/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column_category/pelvic-organ-prolapse/ | Column category | A | Implemented | Rebuilt as a live HTML snapshot in `column_category/pelvic-organ-prolapse/index.html`; screenshot compared at 1280px and 375px. |

## Categories

| URL | Type | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| https://urogyne.jp/category/news/ | Category | A | Implemented | Rebuilt as a live HTML snapshot in `category/news/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/category/column/ | Category | A | Implemented | Rebuilt as a live HTML snapshot in `category/column/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/category/femicushion/ | Category | A | Implemented | Rebuilt as a live HTML snapshot in `category/femicushion/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/category/andropathy/ | Category | A | Implemented | Rebuilt as a live HTML snapshot in `category/andropathy/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/category/prolapse/ | Category | A | Implemented | Rebuilt as a live HTML snapshot in `category/prolapse/index.html`; screenshot compared at 1280px and 375px. |

## Fixed Pages

All fixed-page sitemap URLs are listed here. Priority may be refined after each page is inspected live.

| URL | Type | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| https://urogyne.jp/femicushion/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `femicushion/index.html`; ShopMaker forms remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/medical_institution/ | Medical institution page | A | Implemented | Rebuilt as a live HTML snapshot in `medical_institution/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/other/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `other/index.html`; ShopMaker form remains external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/company/ | Company/legal page | A | Implemented | Rebuilt as a live HTML snapshot in `company/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/faq/ | FAQ page | A | Implemented | Rebuilt as a live HTML snapshot in `faq/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/first_purchase/ | Purchase/form page | A | Needs integration | First purchase form. |
| https://urogyne.jp/add_purchase/ | Purchase/form page | A | Needs integration | Additional purchase form. |
| https://urogyne.jp/first_purchase/thanks/ | Purchase/form page | B | Implemented | Rebuilt as a live HTML snapshot in `first_purchase/thanks/index.html`; static thanks page only. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/add_purchase/thanks/ | Purchase/form page | B | Implemented | Rebuilt as a live HTML snapshot in `add_purchase/thanks/index.html`; static thanks page only. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/contact/ | Contact page | A | Needs integration | Rebuilt as a live HTML snapshot in `contact/index.html`; form backend still needs integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/contact/thanks/ | Contact page | B | Implemented | Rebuilt as a live HTML snapshot in `contact/thanks/index.html`; static thanks page only. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/ | Column index | A | Implemented | Rebuilt as a live HTML snapshot in `column/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/products/ | Medical professionals page | A | Implemented | Rebuilt as a live HTML snapshot in `products/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/products/tvm/ | Medical professionals page | B | Implemented | Rebuilt as a live HTML snapshot in `products/tvm/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/add_purchase_confirm/ | Purchase/form page | B | Needs integration | Visual confirmation snapshot exists in `add_purchase_confirm/index.html`; backend form flow still needs integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/nagao/ | Fixed page | B | Implemented | Rebuilt as a live HTML snapshot in `nagao/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/attention/ | Fixed page | B | Implemented | Rebuilt as a live HTML snapshot in `attention/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/products/docment/ | Medical professionals page | A | Implemented | Rebuilt as a live HTML snapshot in `products/docment/index.html`; same-domain PDF copied locally, form confirmation remains integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/products/docment/confirm/ | Medical professionals page | B | Needs integration | Visual confirmation snapshot exists in `products/docment/confirm/index.html`; backend document request flow still needs integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/products/docment/thanks/ | Medical professionals page | B | Implemented | Rebuilt as a live HTML snapshot in `products/docment/thanks/index.html`; static thanks page only. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/products/info/ | Medical professionals page | B | Implemented | Rebuilt as a live HTML snapshot in `products/info/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/media/ | Media page | A | Implemented | Rebuilt as a live HTML snapshot in `media/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/other-s/ | Product page | B | Implemented | Rebuilt as a live HTML snapshot in `other-s/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/contact_thanks/ | Contact page | B | Implemented | Rebuilt as a live HTML snapshot in `contact_thanks/index.html`; legacy static thanks page. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/first_thanks/ | Purchase/form page | B | Implemented | Rebuilt as a live HTML snapshot in `first_thanks/index.html`; legacy static thanks page. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/add_thanks/ | Purchase/form page | B | Implemented | Rebuilt as a live HTML snapshot in `add_thanks/index.html`; legacy static thanks page. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/other/first_purchase/ | Purchase/form page | A | Needs integration | X Hold purchase form. |
| https://urogyne.jp/other/first_thanks/ | Purchase/form page | B | Implemented | Rebuilt as a live HTML snapshot in `other/first_thanks/index.html`; static thanks page only. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/editionalpolicy/ | Company/legal page | A | Implemented | Rebuilt as a live HTML snapshot in `editionalpolicy/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/mitui/ | Fixed page | B | Implemented | Rebuilt as a live HTML snapshot in `mitui/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/outpatient/ | Medical institution page | B | Implemented | Rebuilt as a live HTML snapshot in `outpatient/index.html`; source-side missing `clinics-banner.png` empty-link banner was removed, not fabricated. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/linkpolicy/ | Company/legal page | A | Implemented | Rebuilt as a live HTML snapshot in `linkpolicy/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion_outpatient/ | Medical institution page | A | Implemented | Rebuilt as a live HTML snapshot in `femicushion_outpatient/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/tokusyo/ | Company/legal page | A | Implemented | Rebuilt as a live HTML snapshot in `tokusyo/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/returns/ | Company/legal page | B | Implemented | Rebuilt as a live HTML snapshot in `returns/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion-thesis/ | Product page | B | Implemented | Rebuilt as a live HTML snapshot in `femicushion-thesis/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/company-en/ | Company/legal page | B | Implemented | Rebuilt as a live HTML snapshot in `company-en/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/option/ | Purchase/form page | A | Implemented | Rebuilt as a live HTML snapshot in `option/index.html`; 16 ShopMaker forms remain external integration. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/interview/ | Fixed page | B | Implemented | Rebuilt as a live HTML snapshot in `interview/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/lymph/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `lymph/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/news/ | News index | A | Implemented | Rebuilt as a live HTML snapshot in `news/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion-happiness/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `femicushion-happiness/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/lymph-slim/ | Product page | A | Implemented | Rebuilt as a live HTML snapshot in `lymph-slim/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/lp-femicushion-happiness/ | Landing page | B | Implemented | Rebuilt as a live HTML snapshot in `lp-femicushion-happiness/index.html`; extensionless campaign banner mapped to the local PNG asset. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/lympha_slim_series/ | Product page | B | Implemented | Rebuilt as a live HTML snapshot in `lympha_slim_series/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/recruit-salesassistant/ | Recruit page | C | Implemented | Rebuilt as a live HTML snapshot in `recruit-salesassistant/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/recruit-prmarketing/ | Recruit page | C | Implemented | Rebuilt as a live HTML snapshot in `recruit-prmarketing/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/recruit-accountant/ | Recruit page | C | Implemented | Rebuilt as a live HTML snapshot in `recruit-accountant/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/manifacture/ | Fixed page | B | Implemented | Rebuilt as a live HTML snapshot in `manifacture/index.html`; Japanese filename recruit image and `srcset` variants copied locally. Screenshot compared at 1280px and 375px. |

## Posts and Articles

All post sitemap URLs are listed here. Default priority is B unless the page is a current top-page news/article or key disease/product page.

| URL | Type | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| https://urogyne.jp/prolapse/uterine_prolapse/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/uterine_prolapse/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/prolapse/ | Article/post | A | Implemented | Rebuilt as a live HTML snapshot in `prolapse/prolapse/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/suspected-disease/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/suspected-disease/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/intercourse/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/intercourse/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/insurance/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/insurance/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/urogynecology/ | Article/post | A | Implemented | Rebuilt as a live HTML snapshot in `prolapse/urogynecology/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/self-cure/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/self-cure/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/andropathy/urineleak/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `andropathy/urineleak/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/prolapse-surgery/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/prolapse-surgery/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/prevention/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/prevention/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/medical-equipment-prolapse/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/medical-equipment-prolapse/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/prolapse-pregnant/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/prolapse-pregnant/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/postpartum/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/postpartum/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion/howtouse-femicushion/ | Article/post | A | Implemented | Rebuilt as a live HTML snapshot in `femicushion/howtouse-femicushion/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/elderly-pelvic-prolapse/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/elderly-pelvic-prolapse/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/compare-before-surgery/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/compare-before-surgery/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/pelvic-floor-dysfunction/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/pelvic-floor-dysfunction/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/andropathy/prostate-cancer/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `andropathy/prostate-cancer/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/uterine-prolapse-initialsymptom/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/uterine-prolapse-initialsymptom/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/urinary-incontinence/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/urinary-incontinence/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/pessary/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/pessary/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/coitalpain/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/coitalpain/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/seniorcitizen/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/seniorcitizen/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/urinary-urge-incontinence/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/urinary-urge-incontinence/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/uterine-prolapse-self-check/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/uterine-prolapse-self-check/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/atrophic-vaginitis/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/atrophic-vaginitis/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/pelvic-floor-muscle-training/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/pelvic-floor-muscle-training/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/pelvic-organ-prolapse-symptoms/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/pelvic-organ-prolapse-symptoms/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion/f-cushion/ | Article/post | A | Implemented | Rebuilt as a live HTML snapshot in `femicushion/f-cushion/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/pelvic-organ-prolapse-3-causes/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/pelvic-organ-prolapse-3-causes/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/pelvic-organ-prolapse-robotic-surgery/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/pelvic-organ-prolapse-robotic-surgery/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/tvm-surgery/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/tvm-surgery/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/symptoms-cause-method-of-treatment/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/symptoms-cause-method-of-treatment/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/rectocele-description/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/rectocele-description/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/cystocele-description/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/cystocele-description/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/pelvic-organ-prolapse-may-be/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/pelvic-organ-prolapse-may-be/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/cystocele-treatment/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/cystocele-treatment/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/urine-leakage-cause/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/urine-leakage-cause/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/femicushion-recommend/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/femicushion-recommend/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion/f-cushion-en/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `femicushion/f-cushion-en/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/insurance-en/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/insurance-en/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/can-postpartum-uterine-prolapse-be-cured/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/can-postpartum-uterine-prolapse-be-cured/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/understanding-early-symptoms-of-uterine-prolapse-what-to-watch-for/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/understanding-early-symptoms-of-uterine-prolapse-what-to-watch-for/index.html`; Japanese filename image variants copied with the live full-width-space filename. Screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/to-heal-or-reverse-uterine-prolapse-by-yourself/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/to-heal-or-reverse-uterine-prolapse-by-yourself/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/genital-pain-during-menopause/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/genital-pain-during-menopause/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/what-is-uterine-prolapse-a-womans-guide-to-symptoms-and-treatment/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/what-is-uterine-prolapse-a-womans-guide-to-symptoms-and-treatment/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/treatment-of-enterocele/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/treatment-of-enterocele/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/heavy/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/heavy/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/standing-work/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/standing-work/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/constipation/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/constipation/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/birth/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/birth/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/obesity/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/obesity/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/cough/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/cough/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/pelvisw/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/pelvisw/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/pelvis/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/pelvis/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/cystocele-selfcare/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/cystocele-selfcare/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion/femicushion-brazil/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `femicushion/femicushion-brazil/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/uterine-prolapse-medical-examination/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/uterine-prolapse-medical-examination/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/femicushion/menopause/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `femicushion/menopause/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/president-mitsui-interview/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/president-mitsui-interview/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/news/beltless-femi-cushion/ | News | A | Implemented | Rebuilt as a live HTML snapshot in `news/beltless-femi-cushion/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/custom-made-stockings/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/custom-made-stockings/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/what-is-lymphedema/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/what-is-lymphedema/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/news/press-release-01/ | News | A | Implemented | Rebuilt as a live HTML snapshot in `news/press-release-01/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/news/press-release-02/ | News | A | Implemented | Rebuilt as a live HTML snapshot in `news/press-release-02/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/compression_stockings/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/compression_stockings/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/lymphedema/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/lymphedema/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/urinary_incontinence/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/urinary_incontinence/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/check_lymphedema/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/check_lymphedema/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/elastic_stockings/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `column/elastic_stockings/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/psychogenic_frequent_urination/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/psychogenic_frequent_urination/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/lack_exercise/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/lack_exercise/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/pelvic_floor_muscle_training/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/pelvic_floor_muscle_training/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/medical_compression_stockings/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/medical_compression_stockings/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/cough_urine_leakage/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/cough_urine_leakage/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/childbirth_urine_leakage/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/childbirth_urine_leakage/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/prolapse/swelling_elderly/ | Article/post | B | Implemented | Rebuilt as a live HTML snapshot in `prolapse/swelling_elderly/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/news/press260227/ | News | A | Implemented | Rebuilt as a live HTML snapshot in `news/press260227/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/news/press260316/ | News | A | Implemented | Rebuilt as a live HTML snapshot in `news/press260316/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/selfcheck/ | Article/post | A | Implemented | Rebuilt as a live HTML snapshot in `column/selfcheck/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/column/causes_lymphedema/ | Article/post | A | Implemented | Rebuilt as a live HTML snapshot in `column/causes_lymphedema/index.html`; screenshot compared at 1280px and 375px. |

## Customer Voice Details

These pages are not listed in the sitemap index, but they are linked from `/voice/` and were migrated to avoid internal link gaps.

| Source | Type | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| 17 `/voice/.../` detail pages linked from `https://urogyne.jp/voice/` | Customer voice detail | B/C | Implemented | Rebuilt as live HTML snapshots under `voice/*/index.html`; direct local references have missing local references: 0. Live/local screenshots captured at 1280px and 375px for all 17 pages. |
| 14 `/voice_cat/.../` prefecture category pages linked from `https://urogyne.jp/voice/` | Customer voice category | C | Implemented | Rebuilt as live HTML snapshots under `voice_cat/*/index.html`; direct local references have missing local references: 0. Live/local screenshots captured at 1280px and 375px for all 14 pages. |

## Link Audit Additions

These pages/files were found by local internal-link audit rather than by the sitemap inventory.

| Source | Type | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| `/lp_femicushion/` | Landing page | B/C | Implemented | Rebuilt as a live HTML snapshot in `lp_femicushion/index.html`; LP-specific relative CSS/JS/images copied locally. Screenshot compared at 1280px and 375px. |
| `/lp_xhold/` | Landing page | B/C | Implemented | Rebuilt as a live HTML snapshot in `lp_xhold/index.html`; LP-specific relative CSS/JS/images copied locally. Screenshot compared at 1280px and 375px. |
| `/item/item_2289/`, `/item/item_2379/`, `/item/item_2399/` | Product detail pages | B/C | Implemented | Rebuilt as live HTML snapshots under `item/item_*/index.html`; screenshot compared at 1280px and 375px. |
| `/column/page/2/`, `/column_category/fem-cushion/page/2/`, `/column_category/pelvic-organ-prolapse/page/2/` | Pagination archives | C | Implemented | Rebuilt as live HTML snapshots to preserve internal pagination links. Screenshot compared at 1280px and 375px. |
| `/andropathy/`, `/column/howtouse-femicushion/` | Internal linked pages | B/C | Implemented | Rebuilt as live HTML snapshots after final internal-link audit. Screenshot compared at 1280px and 375px. |
| `/llms.txt` | Text file | C | Implemented | Copied from the live site for internal-link parity. |
| `/prolapse/`, `/prolapse/urineleak/`, `/femicushion/uterine_prolapse/`, `/femicushion/insurance/`, `/first_purchase/`, `/add_purchase/` | Redirect aliases | C | Implemented | Local redirect HTML added to mirror live redirect behavior and preserve old/internal URLs. |
| Internal link audit | Audit | A | Implemented | Final audit found `missing_internal_routes: 0`; WordPress API links under `/wp-json` are intentionally ignored as non-static API endpoints. |
| Internal HTTP target audit | Audit | A | Implemented | `scripts/audit_internal_http_targets.py` confirms top-page side navigation has 25 HTTP paths with 0 failures and all 183 unique internal HTTP targets across local HTML have 0 failures. |
| Live sitemap audit | Audit | A | Implemented | `scripts/audit_live_sitemap.py` confirms the live sitemap currently has 7 sitemap files / 182 URLs with no unexpected implementation or generated-sitemap gaps. `/2024/05/` remains the expected live-404 policy item. |
| Live redirect audit | Audit | A | Implemented | `scripts/audit_live_redirects.py` confirms the six current live redirect aliases end at the same target paths as the generated static redirect files. |
| Apache `.htaccess` audit | Audit | A | Implemented | `scripts/audit_apache_htaccess.py` confirms root, upload package, and zip archive `.htaccess` contain custom 404 and the six redirect aliases. |
| Redirect fallback audit | Audit | A | Implemented | `scripts/audit_redirect_fallbacks.py` confirms the six local HTML fallback redirects match the server redirect targets. |
| Form policy audit | Audit | A | Implemented | `scripts/audit_form_policy.py` confirms 255 forms are limited to expected targets: 253 ShopMaker, 1 Pro Form Mailer, and 1 known empty-action document request form. |
| Form/external service audit | Audit | A | Needs integration | `integration-audit.md` records 255 forms: 253 ShopMaker cart forms, 1 Pro Form Mailer contact form, and 1 empty-action form. `shopmaker-form-inventory.md` lists 111 pages containing ShopMaker forms. `purchase-integration-audit.md` reduces ShopMaker to 27 unique payload groups and records contact/document form fields. `external-references-audit.md` records 344 external hosts and 3923 external references from the upload package. Old tracking tags, WordPress REST/OEmbed discovery links, and dynamic social/video widgets have been removed from local HTML snapshots. |
| Deployment checklist | Deployment | A | Needs integration | `deployment-checklist.md` records the six redirect aliases, `/2024/05/` policy item, production provider decisions, and pre-launch checks. |
| `production-readiness.md` | Production readiness | A | Needs integration | Decision matrix and execution sequence for final hosting, redirects, forms, external widgets, analytics, and `/2024/05/` handling. |
| `handoff.md` | Handoff | A | Implemented | Concise staging/upload handoff and remaining production decisions. |
| `sitemap.xml`, `robots.txt`, `_redirects`, `.htaccess`, `nginx-redirects.conf` | Deployment files | A | Implemented | Static sitemap has 220 implemented canonical URLs and excludes the six redirect aliases. Apache `.htaccess` is the selected production config; `_redirects` and `nginx-redirects.conf` remain fallback/reference files. |
| `_deploy/urogyne-static/` | Upload package | A | Implemented | Generated by `scripts/package_static_site.py`; contains 1602 files and 226 HTML pages. Package HTTP smoke checked 227 paths with 0 failures. |
| Upload package audit | Audit | A | Implemented | `scripts/audit_upload_package.py` confirms required root files are present, forbidden working files are absent, and `deployment-manifest.json` matches package counts. |
| `_deploy/urogyne-static.zip` | Upload archive | A | Implemented | Generated by `scripts/archive_deploy_package.py`; 284.8 MB, 1967 archive entries, 226 HTML pages, and 0 missing required root files. |
| Upload archive audit | Audit | A | Implemented | `scripts/audit_upload_archive.py` confirms required archive files are present, forbidden working files are absent, and `deployment-manifest.json` matches archive counts. |
| `_deploy/SHA256SUMS` | Upload checksums | A | Implemented | Generated by `scripts/generate_checksums.py`; 1603 entries covering package files plus zip archive. Local checksum verification passes. |
| `scripts/smoke_upload_package.py` | Upload package HTTP verification | A | Implemented | Serves `_deploy/urogyne-static/` as document root and checks 227 package paths with 0 failures. Redirects are not checked here because local Python serving does not apply `.htaccess`. |
| `scripts/verify_deployed_site.py` | Deployment verification | A | Implemented | Verifies a staging/production base URL using sitemap paths, key root/PDF files, and redirect aliases. Local package test checked 227 paths with 0 failures. |
| `scripts/release_check.py` | Release verification | A | Implemented | One-command local release sequence; currently completes with `release_check: OK`. |
| `404.html` and `server-config.md` | Server support | A | Implemented | Custom 404 page and Apache `.htaccess` hosting notes. `/2024/05/` can fall through to 404 until an explicit policy decision is made. |

## Archives

Monthly archive pages are priority C by default. Rebuild only if needed for SEO parity or redirect old URLs to a combined archive/index.

| URL | Type | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| https://urogyne.jp/2026/04/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2026/04/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2026/03/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2026/03/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2025/10/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2025/10/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2025/08/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2025/08/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2025/02/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2025/02/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2024/12/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2024/12/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2024/11/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2024/11/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2024/07/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2024/07/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2024/05/ | Archive | C | Deferred | Live source currently returns 404; handle as redirect/404 policy item rather than fabricating an archive page. |
| https://urogyne.jp/2024/02/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2024/02/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2023/12/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2023/12/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2023/11/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2023/11/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2023/07/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2023/07/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2023/06/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2023/06/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2023/05/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2023/05/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2023/03/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2023/03/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2023/01/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2023/01/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2022/11/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2022/11/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2022/10/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2022/10/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2022/08/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2022/08/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2022/07/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2022/07/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2022/06/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2022/06/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2022/05/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2022/05/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2022/02/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2022/02/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2021/12/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2021/12/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2021/11/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2021/11/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2021/04/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2021/04/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2021/03/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2021/03/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2020/08/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2020/08/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2020/05/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2020/05/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2020/04/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2020/04/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2020/02/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2020/02/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2020/01/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2020/01/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2019/12/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2019/12/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2018/11/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2018/11/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/2017/11/ | Archive | C | Implemented | Rebuilt as a live HTML snapshot in `2017/11/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/voice/ | Archive/customer voice | A | Implemented | Rebuilt as a live HTML snapshot in `voice/index.html`; screenshot compared at 1280px and 375px. |
| https://urogyne.jp/item/ | Product/purchase page | A | Implemented | Rebuilt as a live HTML snapshot in `item/index.html` for high-fidelity parity; ShopMaker cart remains external integration. Screenshot compared at 1280px and 375px. |

## Top Page Internal Links Observed

The top page includes repeated links to product, purchase, medical institution, media, news, contact, FAQ, policy, and column pages. It also references external services including YouTube, Instagram, X/Twitter, and an English FemiCushion website.
