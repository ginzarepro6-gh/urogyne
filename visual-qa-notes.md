# Visual QA Notes

Date: 2026-04-25

This file records visual spot-check notes for the static `urogyne.jp` migration. Screenshots are working QA artifacts and are intentionally excluded from the upload package.

## Package Pre-upload Screenshot Review

Review sheet:

- `screenshots/package-preupload-review.html`

Generation commands:

```sh
python3 scripts/capture_package_screenshots.py
python3 scripts/generate_package_screenshot_review.py
```

Current result:

```text
package_screenshot_pages: 7
package_screenshot_files: 14
package_screenshot_failures: 0
package_screenshot_files_checked: 14
package_screenshot_invalid_or_missing: 0
```

## Representative Pages Checked

| Page | Desktop screenshot | Mobile screenshot | Notes |
| --- | --- | --- | --- |
| `/` | `screenshots/urogyne-top-package-1280-preupload.png` | `screenshots/urogyne-top-package-375-preupload.png` | Desktop screenshot shows the expected left fixed navigation, hero image, product sections, static YouTube cards, CTA, and footer. |
| `/item/` | `screenshots/urogyne-item-package-1280-preupload.png` | `screenshots/urogyne-item-package-375-preupload.png` | Included in package review sheet for pre-upload visual spot-check. |
| `/femicushion/` | `screenshots/urogyne-femicushion-package-1280-preupload.png` | `screenshots/urogyne-femicushion-package-375-preupload.png` | Included in package review sheet for pre-upload visual spot-check. |
| `/option/` | `screenshots/urogyne-option-package-1280-preupload.png` | `screenshots/urogyne-option-package-375-preupload.png` | Included in package review sheet for pre-upload visual spot-check. |
| `/contact/` | `screenshots/urogyne-contact-package-1280-preupload.png` | `screenshots/urogyne-contact-package-375-preupload.png` | Mobile screenshot shows the upper blue text banner. This is source-site content, not a local-only artifact; the live `/contact/` HTML contains the same `upper_banner` text. Form operation remains a Pro Form Mailer integration item. |
| `/lp_femicushion/` | `screenshots/urogyne-lp_femicushion-package-1280-preupload.png` | `screenshots/urogyne-lp_femicushion-package-375-preupload.png` | Included in package review sheet for pre-upload visual spot-check. |
| `/lp_xhold/` | `screenshots/urogyne-lp_xhold-package-1280-preupload.png` | `screenshots/urogyne-lp_xhold-package-375-preupload.png` | Desktop screenshot shows expected LP hero, purchase CTA, content sections, comparison table, usage steps, FAQ, and repeated CTA. |

## Open Visual QA Items

- After staging upload, rerun visual spot checks against the staging URL, not only the local package.
- Confirm that Apache `.htaccess` behavior does not alter page rendering on the target server.
- Test purchase and contact flows separately; screenshots confirm visual reproduction only.
- If the source site changes before production cutover, refresh live/package screenshots for the representative pages.
