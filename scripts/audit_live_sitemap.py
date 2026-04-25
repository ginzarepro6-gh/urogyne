#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
BASE_SITEMAP = "https://urogyne.jp/sitemap.xml"
IGNORED_DIRS = {"screenshots", ".playwright-mcp", "_deploy",
    "RELOCATION", "dist", "drafts"}
EXPECTED_LIVE_MISSING_IMPLEMENTATION = {"/2024/05/"}
EXPECTED_LIVE_MISSING_LOCAL_SITEMAP = {"/2024/05/", "/add_purchase/", "/first_purchase/"}
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def fetch_xml(url: str) -> ET.Element:
    data = subprocess.check_output(["curl", "-L", "--silent", "--show-error", url])
    return ET.fromstring(data)


def fetch_live_paths(sitemap_url: str) -> tuple[set[str], set[str]]:
    queue = [sitemap_url]
    seen_sitemaps: set[str] = set()
    paths: set[str] = set()
    while queue:
        current = queue.pop(0)
        if current in seen_sitemaps:
            continue
        seen_sitemaps.add(current)
        root = fetch_xml(current)
        if root.tag.endswith("sitemapindex"):
            queue.extend(
                loc.text.strip()
                for loc in root.findall(NS + "sitemap/" + NS + "loc")
                if loc.text
            )
        else:
            paths.update(
                urlparse(loc.text.strip()).path or "/"
                for loc in root.findall(NS + "url/" + NS + "loc")
                if loc.text
            )
    return paths, seen_sitemaps


def implemented_paths() -> set[str]:
    paths: set[str] = set()
    for html_path in ROOT.rglob("index.html"):
        if any(part in IGNORED_DIRS for part in html_path.parts):
            continue
        rel = html_path.parent.relative_to(ROOT).as_posix()
        paths.add("/" if rel == "." else f"/{rel.strip('/')}/")
    return paths


def local_sitemap_paths() -> set[str]:
    root = ET.parse(ROOT / "sitemap.xml").getroot()
    return {
        urlparse(loc.text.strip()).path or "/"
        for loc in root.findall(NS + "url/" + NS + "loc")
        if loc.text
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare live urogyne.jp sitemap URLs with local implementation and generated sitemap.")
    parser.add_argument("--sitemap-url", default=BASE_SITEMAP)
    args = parser.parse_args()

    live_paths, live_sitemaps = fetch_live_paths(args.sitemap_url)
    implementation = implemented_paths()
    local_sitemap = local_sitemap_paths()

    missing_implementation = live_paths - implementation
    missing_local_sitemap = live_paths - local_sitemap
    extra_local_sitemap = local_sitemap - live_paths

    unexpected_missing_implementation = missing_implementation - EXPECTED_LIVE_MISSING_IMPLEMENTATION
    unexpected_missing_local_sitemap = missing_local_sitemap - EXPECTED_LIVE_MISSING_LOCAL_SITEMAP

    print(f"live_sitemaps: {len(live_sitemaps)}")
    print(f"live_paths: {len(live_paths)}")
    print(f"implemented_paths: {len(implementation)}")
    print(f"local_sitemap_paths: {len(local_sitemap)}")
    print(f"live_missing_from_implementation: {len(missing_implementation)}")
    print(f"live_missing_from_local_sitemap: {len(missing_local_sitemap)}")
    print(f"local_sitemap_extra_over_live: {len(extra_local_sitemap)}")
    print(f"unexpected_live_missing_from_implementation: {len(unexpected_missing_implementation)}")
    print(f"unexpected_live_missing_from_local_sitemap: {len(unexpected_missing_local_sitemap)}")

    for path in sorted(unexpected_missing_implementation):
        print(f"unexpected missing implementation: {path}")
    for path in sorted(unexpected_missing_local_sitemap):
        print(f"unexpected missing local sitemap: {path}")

    return 1 if unexpected_missing_implementation or unexpected_missing_local_sitemap else 0


if __name__ == "__main__":
    sys.exit(main())
