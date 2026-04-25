#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "_deploy" / "urogyne-static"
TEXT_EXTENSIONS = {".html", ".xml", ".txt", ".conf", ""}


def text_files(base: Path) -> list[Path]:
    if not base.exists():
        return []
    files = []
    for path in base.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() in TEXT_EXTENSIONS:
            files.append(path)
    return files


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def count_occurrences(base: Path, pattern: re.Pattern[str]) -> tuple[int, int]:
    file_count = 0
    hit_count = 0
    for path in text_files(base):
        text = read_text(path)
        hits = len(pattern.findall(text))
        if hits:
            file_count += 1
            hit_count += hits
    return file_count, hit_count


def check_generated_files(base: Path, expected_base_url: str) -> list[str]:
    failures = []
    sitemap = base / "sitemap.xml"
    robots = base / "robots.txt"
    if not sitemap.exists():
        failures.append(f"missing sitemap: {sitemap.relative_to(ROOT)}")
    else:
        sitemap_text = read_text(sitemap)
        bad_locs = [
            line.strip()
            for line in sitemap_text.splitlines()
            if "<loc>" in line and not line.strip().startswith(f"<loc>{expected_base_url}/")
        ]
        if bad_locs:
            failures.append(f"sitemap base-url mismatch: {sitemap.relative_to(ROOT)} has {len(bad_locs)} non-matching loc entries")
    if not robots.exists():
        failures.append(f"missing robots: {robots.relative_to(ROOT)}")
    else:
        robots_text = read_text(robots)
        expected_sitemap = f"Sitemap: {expected_base_url}/sitemap.xml"
        if expected_sitemap not in robots_text:
            failures.append(f"robots sitemap mismatch: {robots.relative_to(ROOT)} expected {expected_sitemap}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit production-domain references in generated static files.")
    parser.add_argument("--base-url", default="https://urogyne.jp", help="Expected production base URL.")
    args = parser.parse_args()

    expected_base_url = args.base_url.rstrip("/")
    parsed = urlparse(expected_base_url)
    if not parsed.scheme or not parsed.netloc:
        print(f"invalid_base_url: {args.base_url}")
        return 1

    host_pattern = re.compile(re.escape(expected_base_url))
    http_host_pattern = re.compile(rf"https?://{re.escape(parsed.netloc)}")
    wp_ajax_pattern = re.compile(rf"https?://{re.escape(parsed.netloc)}/wp-admin/admin-ajax\.php")

    failures = []
    failures.extend(check_generated_files(ROOT, expected_base_url))
    if PACKAGE.exists():
        failures.extend(check_generated_files(PACKAGE, expected_base_url))

    root_files, root_hits = count_occurrences(ROOT, host_pattern)
    package_files, package_hits = count_occurrences(PACKAGE, host_pattern)
    package_http_files, package_http_hits = count_occurrences(PACKAGE, http_host_pattern)
    wp_ajax_files, wp_ajax_hits = count_occurrences(PACKAGE, wp_ajax_pattern)

    print(f"expected_base_url: {expected_base_url}")
    print(f"root_expected_domain_files: {root_files}")
    print(f"root_expected_domain_hits: {root_hits}")
    print(f"package_expected_domain_files: {package_files}")
    print(f"package_expected_domain_hits: {package_hits}")
    print(f"package_same_host_http_url_files: {package_http_files}")
    print(f"package_same_host_http_url_hits: {package_http_hits}")
    print(f"package_wp_ajax_refs_files: {wp_ajax_files}")
    print(f"package_wp_ajax_refs: {wp_ajax_hits}")
    print(f"production_domain_failures: {len(failures)}")
    for failure in failures:
        print(f"failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
