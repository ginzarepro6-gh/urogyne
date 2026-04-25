# Purchase and Form Integration Audit

Date: 2026-04-24

This file summarizes form payloads that need production integration testing. Static visual reproduction is already handled separately.

## Summary

| Area | Count | Notes |
| --- | ---: | --- |
| ShopMaker forms | 253 | 27 unique payload groups across 111 local pages. |
| Pro Form Mailer forms | 1 | Contact form. |
| Empty-action forms | 1 | Medical document request form; live source also uses empty action. |

## ShopMaker Unique Payload Groups

All groups submit to `https://www.shopmaker.jp/pro/nc031342/cart/add`. Field rows preserve the local form names and option values.

### `41696c7cbf` - 90 form(s)

- Example page: `andropathy/prostate-cancer/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number1` | WUF-R22 |
| `number1` | -1 \| -2 \| -3 \| -4 |
| `number1` | -m \| -r \| -c |
| `number2` |  \| WUF-H301 |

- Pages:

  - `andropathy/prostate-cancer/index.html`
  - `andropathy/urineleak/index.html`
  - `category/femicushion/index.html`
  - `category/prolapse/index.html`
  - `column/atrophic-vaginitis/index.html`
  - `column/coitalpain/index.html`
  - `column/compare-before-surgery/index.html`
  - `column/elderly-pelvic-prolapse/index.html`
  - `column/femicushion-recommend/index.html`
  - `column/howtouse-femicushion/index.html`
  - `column/index.html`
  - `column/page/2/index.html`
  - `column/pelvic-organ-prolapse-3-causes/index.html`
  - `column/pelvic-organ-prolapse-may-be/index.html`
  - `column/pelvic-organ-prolapse-robotic-surgery/index.html`
  - `column/pessary/index.html`
  - `column/president-mitsui-interview/index.html`
  - `column/selfcheck/index.html`
  - `column/seniorcitizen/index.html`
  - `column/tvm-surgery/index.html`
  - `column/urinary-incontinence/index.html`
  - `column/urinary-urge-incontinence/index.html`
  - `column/urinary_incontinence/index.html`
  - `column/urine-leakage-cause/index.html`
  - `column/uterine-prolapse-initialsymptom/index.html`
  - `column/uterine-prolapse-medical-examination/index.html`
  - `column_category/fem-cushion/index.html`
  - `column_category/fem-cushion/page/2/index.html`
  - `column_category/incontinence/index.html`
  - `column_category/menopause/index.html`
  - `column_category/pelvic-organ-prolapse/index.html`
  - `column_category/pelvic-organ-prolapse/page/2/index.html`
  - `column_category/pessary/index.html`
  - `column_category/prostate-cancer/index.html`
  - `column_category/xhold/index.html`
  - `femicushion/f-cushion-en/index.html`
  - `femicushion/f-cushion/index.html`
  - `femicushion/femicushion-brazil/index.html`
  - `femicushion/howtouse-femicushion/index.html`
  - `femicushion/menopause/index.html`
  - ... 50 more pages

### `dd791c6c21` - 89 form(s)

- Example page: `andropathy/prostate-cancer/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number1` | WUF-L52 |
| `number1` | -1-m \| -2-m \| -3-m \| -4-m |
| `number2` |  \| WUF-H301 |

- Pages:

  - `andropathy/prostate-cancer/index.html`
  - `andropathy/urineleak/index.html`
  - `category/femicushion/index.html`
  - `category/prolapse/index.html`
  - `column/atrophic-vaginitis/index.html`
  - `column/coitalpain/index.html`
  - `column/compare-before-surgery/index.html`
  - `column/elderly-pelvic-prolapse/index.html`
  - `column/femicushion-recommend/index.html`
  - `column/howtouse-femicushion/index.html`
  - `column/index.html`
  - `column/page/2/index.html`
  - `column/pelvic-organ-prolapse-3-causes/index.html`
  - `column/pelvic-organ-prolapse-may-be/index.html`
  - `column/pelvic-organ-prolapse-robotic-surgery/index.html`
  - `column/pessary/index.html`
  - `column/president-mitsui-interview/index.html`
  - `column/selfcheck/index.html`
  - `column/seniorcitizen/index.html`
  - `column/tvm-surgery/index.html`
  - `column/urinary-incontinence/index.html`
  - `column/urinary-urge-incontinence/index.html`
  - `column/urinary_incontinence/index.html`
  - `column/urine-leakage-cause/index.html`
  - `column/uterine-prolapse-initialsymptom/index.html`
  - `column/uterine-prolapse-medical-examination/index.html`
  - `column_category/fem-cushion/index.html`
  - `column_category/fem-cushion/page/2/index.html`
  - `column_category/incontinence/index.html`
  - `column_category/menopause/index.html`
  - `column_category/pelvic-organ-prolapse/index.html`
  - `column_category/pelvic-organ-prolapse/page/2/index.html`
  - `column_category/pessary/index.html`
  - `column_category/prostate-cancer/index.html`
  - `column_category/xhold/index.html`
  - `femicushion/f-cushion-en/index.html`
  - `femicushion/f-cushion/index.html`
  - `femicushion/femicushion-brazil/index.html`
  - `femicushion/howtouse-femicushion/index.html`
  - `femicushion/menopause/index.html`
  - ... 49 more pages

### `f073761fb6` - 10 form(s)

- Example page: `column/causes_lymphedema/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number1` | WUF-LS01 |
| `number1` | -be \| -bk |
| `number1` | -s \| -m \| -l |
| `number1` | -a \| -n |

- Pages:

  - `column/causes_lymphedema/index.html`
  - `column/check_lymphedema/index.html`
  - `column/compression_stockings/index.html`
  - `column/custom-made-stockings/index.html`
  - `column/elastic_stockings/index.html`
  - `column/lymphedema/index.html`
  - `column/what-is-lymphedema/index.html`
  - `column_category/lva/index.html`
  - `lymph-slim/index.html`
  - `lymph/index.html`

### `9eff1d3651` - 6 form(s)

- Example page: `femicushion/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number1` | WUF-V60 |
| `number1` | -1 \| -2 \| -3 \| -4 |
| `number1` | -m \| -r |
| `number2` |  \| WUF-H301 |

- Pages:

  - `femicushion/index.html`
  - `item/index.html`
  - `item/item_2399/index.html`
  - `lp_femicushion/index.html`
  - `prolapse/uterine_prolapse/index.html`

### `cd0c1dbdc2` - 6 form(s)

- Example page: `femicushion/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number1` | WUF |
| `number1` | -V022 \| -V023 \| -V024 \| -V025 |
| `number2` |  \| WUF-H301 |

- Pages:

  - `femicushion/index.html`
  - `item/index.html`
  - `item/item_2379/index.html`
  - `lp_femicushion/index.html`
  - `prolapse/uterine_prolapse/index.html`

### `13dd7e31b9` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S60 |
| `number` | -1 \| -2 \| -3 \| -4 |
| `number` | -m \| -r |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `1a199b0e6f` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S42 |
| `number` | -1 \| -2 \| -3 \| -4 |
| `number` |  \| -p \| -w \| -bk \| -bl |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `24b96fa407` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-C10 |
| `number` | -s \| -m \| -l |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `27fe525e9d` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-H202 |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `295806737c` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-H301 |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `32686f8f50` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-C20 |
| `number` | -1 \| -2 \| -3 |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `5bc9acded1` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-H10-l |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `89a423ac3c` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-H10-m |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `920c2b3a64` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S22 |
| `number` | -1-m \| -2-m \| -3-m \| -4-m |
| `number` |  \| -p \| -w \| -bk \| -bl |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `a53e3c261e` - 3 form(s)

- Example page: `item/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number1` | WUF-R22 |
| `number1` | -1 \| -2 \| -3 \| -4 |
| `number1` | -r \| -bl \| -mc |
| `number1` |  |
| `number2` |  \| WUF-H301 |

- Pages:

  - `item/index.html`
  - `item/item_2289/index.html`

### `ce006cac0d` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-A003 |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `e1da3c24f8` - 3 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-P100 |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`
  - `option/index.html`

### `12c89d679a` - 2 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S92 |
| `number` | -1-m \| -2-m \| -3-m \| -4-m |
| `number` |  \| -bk |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`

### `35cd80d98e` - 2 form(s)

- Example page: `femicushion-happiness/index.html`
- Method: `post`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` |  |
| `kosuu` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `femicushion-happiness/index.html`
  - `lp-femicushion-happiness/index.html`

### `66166cb801` - 2 form(s)

- Example page: `other/first_purchase/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUX-M13 |
| `number` | -m \| -l \| -ll |
| `kosuu` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `other/first_purchase/index.html`
  - `other/index.html`

### `9739c6a4c0` - 2 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S52 |
| `number` | -1 \| -2 \| -3 |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |
| `option1` | やわらかく軽やかで伸縮があるタイプ |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`

### `c80673f302` - 2 form(s)

- Example page: `femicushion/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number1` | WUF-R22 |
| `number1` | -1 \| -2 \| -3 \| -4 |
| `number1` | -m \| -r \| -bl \| -mc |
| `number1` |  |
| `number2` |  \| WUF-H301 |

- Pages:

  - `femicushion/index.html`
  - `prolapse/uterine_prolapse/index.html`

### `ff482a291a` - 2 form(s)

- Example page: `add_purchase_confirm/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S62 |
| `number` | -1-m \| -2-m \| -3-m \| -4-m |
| `number` |  \| -p \| -bk |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `add_purchase_confirm/index.html`
  - `femicushion/index.html`

### `52f24c60ff` - 1 form(s)

- Example page: `option/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S92 |
| `number` | -1 \| -2 \| -3 \| -4 |
| `number` |  \| -bk |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `option/index.html`

### `69fefa780c` - 1 form(s)

- Example page: `option/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S62 |
| `number` | -1-mc \| -2-mc \| -3-mc \| -4-mc |
| `number` |  \| -p \| -bk |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |

- Pages:

  - `option/index.html`

### `b945de21ac` - 1 form(s)

- Example page: `option/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S52 |
| `number` | -1 \| -2 |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |
| `option1` | 綿が多く伸縮がすくないタイプ |

- Pages:

  - `option/index.html`

### `f38a9d9813` - 1 form(s)

- Example page: `option/index.html`
- Method: `get`
- Submit label: 買い物かごに入れる
- Fields:

| Name | Value/options |
| --- | --- |
| `number` | WUF-S52 |
| `number` | -1 \| -2 \| -3 \| -4 |
| `count` | 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 \| 10 |
| `option1` | やわらかく軽やかで伸縮があるタイプ |

- Pages:

  - `option/index.html`

## Pro Form Mailer Contact Form

- Page: `contact/index.html`
- Action: `https://pro.form-mailer.jp/fm/service/Forms/complete`
- Method: `post`

| Name | Value/options |
| --- | --- |
| `key` | 30d3759f188260 |
| `field_2952858` | 0 |
| `field_2952858` | 1 |
| `field_2952858` | 2 |
| `field_2952858` | 3 |
| `field_2952858` | 4 |
| `field_2952858` | 5 |
| `field_2950013_sei` |  |
| `field_2950013_mei` |  |
| `field_2953078_sei` |  |
| `field_2953078_mei` |  |
| `field_2950014` |  |
| `field_2950014_mcon` |  |
| `field_2950018` |  |
| `field_2953079` |  |
| `privacy_agree` | 1 |
| `code` | utf8 |
| `submit` | 送信する |

## Empty-action Medical Document Request Form

- Page: `products/docment/index.html`
- Method: `post`
- Live source check on 2026-04-24 confirmed this form also has `action=""` on `https://urogyne.jp/products/docment/`.

| Name | Value/options |
| --- | --- |
| `contact__medical--hospital` |  |
| `contact__medical--department` |  |
| `contact__medical--position` |  |
| `contact__medical--name` |  |
| `contact__medical--tel` |  |
| `contact__medical--email` |  |
| `contact__medical--remail` |  |
| `contact__medical--femipamphlet--count` | 30部 |
| `contact__medical--femipamphlet--count` | 50部 |
| `contact__medical--femipamphlet--count` | 100部 |
| `contact__medical--femipamphlet--count` | 請求しない |
| `contact__medical--dvd` | 請求する |
| `contact__medical--dvd` | 請求しない |
| `contact__medical--booklet--count` | 30部 |
| `contact__medical--booklet--count` | 50部 |
| `contact__medical--booklet--count` | 100部 |
| `contact__medical--booklet--count` | 請求しない |
| `contact__medical--other` |  |
| `contact__medical--submit[data][]` | 同意する |
| `contact__medical--submit[separator]` | , |
| `submitConfirm` | 確認画面へ |
| `mw-wp-form-form-id` | 460 |
| `mw_wp_form_token` | b0b493b9b62698cd551bcc6e74c3faf458d3ce08d88bc0edee3b721aa9b9e31c |

## Production Test Policy

- If ShopMaker is retained, test one representative form from each of the 27 unique payload groups, not all 253 duplicate placements.
- For high-value pages, additionally test visible product purchase buttons on `/item/`, `/femicushion/`, `/option/`, `/other/first_purchase/`, and `/lp_femicushion/`.
- Confirm product code, selected options, quantity, cart contents, tax, shipping, and completion behavior after domain migration.
- If replacing ShopMaker, use these payload groups as the minimum mapping list for new product IDs/options.
