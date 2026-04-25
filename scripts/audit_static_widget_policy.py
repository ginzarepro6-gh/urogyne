#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = ROOT / "public"

FORBIDDEN_WIDGET_PATTERNS = {
    "youtube iframe embed": "youtube.com/embed",
    "twitter widget loader": "platform.twitter.com/widgets.js",
    "wordpress speculation rules": "speculationrules",
    "instagram feed script": "instagram-feed/js/sbi-scripts.min.js",
    "instagram ajax variable": "sbiajaxurl",
    "instagram ajax options": "sb_instagram_js_options",
    "wordpress ajax endpoint": "wp-admin/admin-ajax.php",
    "instagram cdn data": "cdninstagram.com",
    "instagram scontent data": "scontent-",
    "instagram placeholder image": "instagram-feed/img/placeholder.png",
    "wpappninja mobile app banner": "wpappninja_banner",
    "wpappninja placeholder android package": "id=.wpapp",
    "wpappninja plugin residue": "wpappninja",
}


def iter_html_files() -> list[Path]:
    return sorted(SITE_ROOT.rglob("*.html"))


def main() -> int:
    html_files = iter_html_files()
    hits: list[tuple[str, str, int]] = []
    for path in html_files:
        text = path.read_text(errors="ignore")
        for label, pattern in FORBIDDEN_WIDGET_PATTERNS.items():
            count = text.count(pattern)
            if count:
                hits.append((path.relative_to(SITE_ROOT).as_posix(), label, count))

    print(f"html_files_scanned: {len(html_files)}")
    print(f"dynamic_widget_pattern_hits: {len(hits)}")
    for path, label, count in hits[:50]:
        print(f"dynamic widget: {path} | {label} | {count}")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
