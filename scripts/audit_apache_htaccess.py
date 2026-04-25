#!/usr/bin/env python3
from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "_deploy" / "urogyne-static"
ARCHIVE = ROOT / "_deploy" / "urogyne-static.zip"

EXPECTED_LINES = [
    "RewriteEngine On",
    "ErrorDocument 404 /404.html",
    "Redirect 301 /add_purchase/ /option/",
    "Redirect 301 /first_purchase/ /item/",
    "Redirect 301 /prolapse/ /prolapse/intercourse/",
    "Redirect 301 /prolapse/urineleak/ /andropathy/urineleak/",
    "Redirect 301 /femicushion/uterine_prolapse/ /prolapse/uterine_prolapse/",
    "Redirect 301 /femicushion/insurance/ /prolapse/insurance/",
]


def check_text(label: str, text: str) -> list[str]:
    return [f"{label} missing line: {line}" for line in EXPECTED_LINES if line not in text]


def main() -> int:
    failures: list[str] = []

    root_htaccess = ROOT / ".htaccess"
    package_htaccess = PACKAGE / ".htaccess"
    if not root_htaccess.exists():
        failures.append("root .htaccess missing")
    else:
        failures.extend(check_text("root .htaccess", root_htaccess.read_text(errors="ignore")))

    if not package_htaccess.exists():
        failures.append("package .htaccess missing")
    else:
        failures.extend(check_text("package .htaccess", package_htaccess.read_text(errors="ignore")))

    if not ARCHIVE.exists():
        failures.append("archive missing")
    else:
        with zipfile.ZipFile(ARCHIVE) as zf:
            if ".htaccess" not in zf.namelist():
                failures.append("archive .htaccess missing")
            else:
                failures.extend(check_text("archive .htaccess", zf.read(".htaccess").decode("utf-8", errors="ignore")))

    print("apache_config: .htaccess")
    print(f"apache_redirect_rules_expected: {len(EXPECTED_LINES) - 2}")
    print(f"apache_htaccess_failures: {len(failures)}")
    for failure in failures:
        print(f"failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
