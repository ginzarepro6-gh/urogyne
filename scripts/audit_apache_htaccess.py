#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "public"

EXPECTED_LINES = [
    "RewriteEngine On",
    "ErrorDocument 404 /404.html",
    "RedirectMatch 301 ^/add_purchase/?$ /option/",
    "RedirectMatch 301 ^/first_purchase/?$ /item/",
    "RedirectMatch 301 ^/prolapse/?$ /prolapse/intercourse/",
    "RedirectMatch 301 ^/prolapse/urineleak/?$ /andropathy/urineleak/",
    "RedirectMatch 301 ^/femicushion/uterine_prolapse/?$ /prolapse/uterine_prolapse/",
    "RedirectMatch 301 ^/femicushion/insurance/?$ /prolapse/insurance/",
]


def check_text(label: str, text: str) -> list[str]:
    return [f"{label} missing line: {line}" for line in EXPECTED_LINES if line not in text]


def main() -> int:
    failures: list[str] = []

    package_htaccess = PACKAGE / ".htaccess"
    if not package_htaccess.exists():
        failures.append("package .htaccess missing")
    else:
        failures.extend(check_text("package .htaccess", package_htaccess.read_text(errors="ignore")))

    print("apache_config: .htaccess")
    print(f"apache_redirect_rules_expected: {len(EXPECTED_LINES) - 2}")
    print(f"apache_htaccess_failures: {len(failures)}")
    for failure in failures:
        print(f"failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
