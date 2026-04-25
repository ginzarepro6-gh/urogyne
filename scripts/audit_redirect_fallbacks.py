#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]

REDIRECTS = [
    ("/add_purchase/", "/option/"),
    ("/first_purchase/", "/item/"),
    ("/prolapse/", "/prolapse/intercourse/"),
    ("/prolapse/urineleak/", "/andropathy/urineleak/"),
    ("/femicushion/uterine_prolapse/", "/prolapse/uterine_prolapse/"),
    ("/femicushion/insurance/", "/prolapse/insurance/"),
]


def package_html_path_for(route: str) -> Path:
    return ROOT / "public" / route.strip("/") / "index.html"


def resolved_path(html_path: Path, url: str) -> str:
    source = "/" + html_path.parent.relative_to(ROOT / "public").as_posix().strip("/") + "/"
    parsed = urlparse(urljoin(source, url))
    return parsed.path


def check_fallback(label: str, html_path: Path, target: str) -> list[str]:
    failures: list[str] = []
    if not html_path.exists():
        return [f"{label} missing fallback: {html_path.relative_to(ROOT)}"]

    soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
    refresh = soup.find("meta", attrs={"http-equiv": re.compile("^refresh$", re.I)})
    refresh_content = (refresh.get("content") or "") if refresh else ""
    canonical = soup.find("link", rel=lambda value: value and "canonical" in value)
    canonical_href = (canonical.get("href") or "") if canonical else ""
    body_link = soup.find("a", href=True)
    body_href = (body_link.get("href") or "") if body_link else ""

    refresh_target = refresh_content.split("url=", 1)[1].strip() if "url=" in refresh_content else ""
    if resolved_path(html_path, refresh_target) != target:
        failures.append(f"{label} refresh mismatch: {html_path.relative_to(ROOT)} -> {refresh_content!r}; expected {target}")
    if canonical_href != target:
        failures.append(f"{label} canonical mismatch: {html_path.relative_to(ROOT)} -> {canonical_href!r}; expected {target}")
    if resolved_path(html_path, body_href) != target:
        failures.append(f"{label} body link mismatch: {html_path.relative_to(ROOT)} -> {body_href!r}; expected {target}")
    return failures


def main() -> int:
    failures: list[str] = []
    for source, target in REDIRECTS:
        failures.extend(check_fallback("package", package_html_path_for(source), target))

    print(f"redirect_fallbacks_checked: {len(REDIRECTS)}")
    print(f"redirect_fallback_failures: {len(failures)}")
    for failure in failures:
        print(f"failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
