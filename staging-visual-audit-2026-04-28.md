# Staging Visual Audit - 2026-04-28

Targets:

- Live source: `https://urogyne.jp/`
- Staging upload: `https://st655843.static.jp/`

Evidence directory:

- `audit-screenshots/2026-04-28/`
- Capture metadata: `audit-screenshots/2026-04-28/capture-results.json`

## Checked Scope

Representative pages captured in desktop `1280px` and mobile `390px`:

- `/`
- `/item/`
- `/femicushion/`
- `/option/`
- `/contact/`
- `/lp_femicushion/`
- `/lp_xhold/`

Deployment availability check:

- `227` generated sitemap/key paths checked on `https://st655843.static.jp/` with `curl -k -L`.
- Path failures: `0`.
- Redirect aliases checked: `/add_purchase/`, `/first_purchase/`, `/prolapse/`, `/prolapse/urineleak/`, `/femicushion/uterine_prolapse/`, `/femicushion/insurance/`.
- Redirect failures: `0`.

## Problems Found

### 1. `/lp_femicushion/` top content is hidden by a black YouTube placeholder

Severity: Critical

Live source starts with the pink proof banner, hero image, and explanatory sections. Staging instead shows a full-width black `YouTube video / 外部サイトで動画を開く` block at the top, with the orange purchase CTA near the bottom of the viewport.

Evidence:

- `audit-screenshots/2026-04-28/compare-lp_femicushion-desktop-top.png`
- `audit-screenshots/2026-04-28/compare-lp_femicushion-mobile-top.png`
- `audit-screenshots/2026-04-28/manual-lp-stage-top-viewport.png`

Observed cause:

- The static YouTube replacement link in `public/lp_femicushion/index.html` is rendered with `position:absolute; inset:0`.
- On this LP, `.movie__main` is not a positioned container, so the absolute link is positioned against the page/viewport and covers the initial content.
- A scan of `45` sitemap pages containing `.static-youtube-link` found this top-overlay symptom only on `/lp_femicushion/`.

### 2. The upper proof banner is unstyled on many pages

Severity: High

Live source displays a full-width pink bar with white text:

`18年の実績がある老舗医療機器メーカーが開発　臨床試験で効果を実証済み！40カ国13万人の臓器脱患者が使用`

On staging, the same text appears as tiny plain text near the breadcrumb area instead of the pink banner.

Evidence:

- `audit-screenshots/2026-04-28/compare-femicushion-desktop-top.png`
- `audit-screenshots/2026-04-28/compare-femicushion-mobile-top.png`
- `audit-screenshots/2026-04-28/compare-contact-desktop-top.png`
- `audit-screenshots/2026-04-28/compare-contact-mobile-top.png`

Observed scope:

- `171` local HTML pages contain `upper_banner` / `upper_header`.
- `104` of those appear to be missing the inline/custom CSS block needed to style the banner.
- Sample staging computed style on affected pages: transparent background, `10px` font size, roughly `10px` height.
- Confirmed affected samples: `/femicushion/`, `/contact/`, `/faq/`, `/company/`, `/column/`, `/prolapse/intercourse/`, `/femicushion/howtouse-femicushion/`.

Observed cause:

- The markup was migrated, but the WordPress custom CSS for `.upper_header` / `.upper_banner` was not consistently included on the affected static pages.

### 3. `/item/` campaign banner sequence does not match the live site

Severity: Medium

Live source shows three campaign banners at the top of `/item/`:

- April present campaign.
- Femicushion Happiness launch campaign / clear pouch present.
- Eco bag present campaign.

Staging shows:

- April present campaign.
- Eco bag present campaign.
- Eco bag present campaign again.

Evidence:

- `audit-screenshots/2026-04-28/compare-item-desktop-top.png`
- `audit-screenshots/2026-04-28/compare-item-mobile-top.png`

Observed cause:

- Live HTML currently references `bnr-online-xmascampaign` for the middle banner.
- Staging/local HTML uses `campaignbanner_pouch.png` twice in this area, so the Femicushion Happiness campaign banner is not reproduced.

## Representative Pages With No Major Visual Issue Found In The Captured Area

- `/`: desktop/mobile screenshots were visually close.
- `/option/`: desktop/mobile screenshots were visually close.
- `/lp_xhold/`: desktop/mobile screenshots were visually close.

Evidence:

- `audit-screenshots/2026-04-28/compare-top-desktop-top.png`
- `audit-screenshots/2026-04-28/compare-top-mobile-top.png`
- `audit-screenshots/2026-04-28/compare-option-desktop-top.png`
- `audit-screenshots/2026-04-28/compare-option-mobile-top.png`
- `audit-screenshots/2026-04-28/compare-lp_xhold-desktop-top.png`
- `audit-screenshots/2026-04-28/compare-lp_xhold-mobile-top.png`

## Notes

- The existing `scripts/verify_deployed_site.py` failed in this environment because Python's certificate store rejected the staging certificate chain. Browser and `curl -k` checks loaded the site successfully, so that script result was not treated as a staging rendering failure.
- Live `urogyne.jp` emits several third-party/tracking request failures in headless Chromium. Staging had no browser network failures in the representative screenshot capture. Those live-side tracking failures were not counted as staging reproduction defects.
