#!/usr/bin/env python3
from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlparse

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SITE_HOST = "urogyne.jp"
IGNORED_DIRS = {"screenshots", ".git", ".playwright-mcp", "_deploy",
    "RELOCATION", "dist", "drafts"}
REDIRECT_ALIASES = {
    "/add_purchase/",
    "/first_purchase/",
    "/prolapse/",
    "/prolapse/urineleak/",
    "/femicushion/uterine_prolapse/",
    "/femicushion/insurance/",
}
FORBIDDEN_PATTERNS = [
    "wp-json",
    "api.w.org",
    "oembed/1.0",
    "wp-admin",
    "googletagmanager",
    "clarity.ms",
    "yjtag",
    "ytag",
    "s.yimg.jp",
    "a8.net",
    "typesquare",
    "<!<",
]
ASSET_ATTRS = [
    ("img", "src"),
    ("script", "src"),
    ("link", "href"),
    ("source", "src"),
    ("video", "src"),
    ("iframe", "src"),
]


def iter_html_files() -> list[Path]:
    return sorted(
        p
        for p in ROOT.rglob("*.html")
        if not any(part in IGNORED_DIRS for part in p.parts)
    )


def local_page_path(path: str, base: Path) -> Path:
    decoded = unquote(path)
    target = ROOT / decoded.lstrip("/") if decoded.startswith("/") else (base / decoded).resolve()
    if decoded.endswith("/") or not Path(decoded).suffix:
        target = target / "index.html"
    return target


def check_internal_links(html_files: list[Path]) -> tuple[int, list[tuple[str, str]]]:
    checked = 0
    missing: set[tuple[str, str]] = set()
    for html_path in html_files:
        soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
        base = html_path.parent
        for anchor in soup.find_all("a", href=True):
            href = anchor["href"].strip()
            if not href or href.startswith(("#", "mailto:", "tel:", "javascript:")):
                continue
            if href.startswith("//"):
                href = "https:" + href
            parsed = urlparse(href)
            if parsed.scheme in ("http", "https") and parsed.netloc and parsed.netloc != SITE_HOST:
                continue
            raw_path = parsed.path if parsed.scheme else href.split("#", 1)[0].split("?", 1)[0]
            if not raw_path or raw_path.startswith(("/wp-json", "/xmlrpc.php")):
                continue
            checked += 1
            target = local_page_path(raw_path, base)
            if not target.exists():
                missing.add((raw_path, str(html_path.relative_to(ROOT))))
    return checked, sorted(missing)


def check_local_assets(html_files: list[Path]) -> tuple[int, list[tuple[str, str, str, str]]]:
    checked = 0
    missing: list[tuple[str, str, str, str]] = []
    for html_path in html_files:
        soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
        base = html_path.parent
        for tag, attr in ASSET_ATTRS:
            for element in soup.find_all(tag):
                if getattr(element, "attrs", None) is None:
                    continue
                url = (element.get(attr) or "").strip()
                if not url or url.startswith(("#", "data:", "mailto:", "tel:", "javascript:", "http://", "https://", "//")):
                    continue
                path = unquote(url.split("#", 1)[0].split("?", 1)[0])
                if not path:
                    continue
                checked += 1
                target = ROOT / path.lstrip("/") if path.startswith("/") else (base / path).resolve()
                if not target.exists():
                    missing.append((str(html_path.relative_to(ROOT)), tag, attr, url))
    return checked, missing


def check_forbidden_patterns(html_files: list[Path]) -> list[tuple[str, str]]:
    hits: list[tuple[str, str]] = []
    for html_path in html_files:
        text = html_path.read_text(errors="ignore").lower()
        for pattern in FORBIDDEN_PATTERNS:
            if pattern in text:
                hits.append((str(html_path.relative_to(ROOT)), pattern))
    return hits


def check_external_scripts(html_files: list[Path]) -> list[tuple[str, str]]:
    refs: list[tuple[str, str]] = []
    for html_path in html_files:
        soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
        for script in soup.find_all("script", src=True):
            src = script["src"].strip()
            if src.startswith(("http://", "https://", "//")):
                refs.append((str(html_path.relative_to(ROOT)), src))
    return refs


def check_duplicate_ids(html_files: list[Path]) -> list[tuple[str, str, int]]:
    duplicates: list[tuple[str, str, int]] = []
    for html_path in html_files:
        soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
        counts: dict[str, int] = {}
        for element in soup.find_all(True):
            id_value = element.get("id")
            if not id_value:
                continue
            counts[id_value] = counts.get(id_value, 0) + 1
        for id_value, count in sorted(counts.items()):
            if count > 1:
                duplicates.append((str(html_path.relative_to(ROOT)), id_value, count))
    return duplicates


def check_internal_fragments(html_files: list[Path]) -> list[tuple[str, str, str]]:
    missing: list[tuple[str, str, str]] = []
    ids_by_path: dict[Path, set[str]] = {}
    for html_path in html_files:
        soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
        for anchor in soup.find_all("a", href=True):
            href = anchor["href"].strip()
            if not href or href == "#" or href.startswith(("mailto:", "tel:", "javascript:")):
                continue
            parsed = urlparse(href)
            if not parsed.fragment:
                continue
            if parsed.scheme in ("http", "https") and parsed.netloc and parsed.netloc != SITE_HOST:
                continue
            raw_path = parsed.path if parsed.scheme else href.split("#", 1)[0].split("?", 1)[0]
            target = html_path if not raw_path else local_page_path(raw_path, html_path.parent)
            if not target.exists():
                continue
            if target not in ids_by_path:
                target_soup = BeautifulSoup(target.read_text(errors="ignore"), "html.parser")
                ids_by_path[target] = {
                    element.get("id") for element in target_soup.find_all(True) if element.get("id")
                }
            fragment = unquote(parsed.fragment)
            ids = ids_by_path[target]
            if fragment not in ids:
                missing.append((
                    str(html_path.relative_to(ROOT)),
                    href,
                    str(target.relative_to(ROOT)),
                ))
    return missing


def check_sitemap() -> tuple[int, list[str]]:
    sitemap = ROOT / "sitemap.xml"
    if not sitemap.exists():
        return 0, ["sitemap.xml is missing"]
    errors: list[str] = []
    tree = ET.parse(sitemap)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    locs = [node.find(ns + "loc").text for node in tree.getroot().findall(ns + "url")]
    for loc in locs:
        path = urlparse(loc).path
        if path in REDIRECT_ALIASES:
            errors.append(f"redirect alias included in sitemap: {path}")
    return len(locs), errors


def main() -> int:
    html_files = iter_html_files()
    internal_checked, missing_routes = check_internal_links(html_files)
    assets_checked, missing_assets = check_local_assets(html_files)
    forbidden_hits = check_forbidden_patterns(html_files)
    external_scripts = check_external_scripts(html_files)
    duplicate_ids = check_duplicate_ids(html_files)
    missing_fragments = check_internal_fragments(html_files)
    sitemap_count, sitemap_errors = check_sitemap()

    print(f"html_pages: {len(html_files)}")
    print(f"internal_links_checked: {internal_checked}")
    print(f"missing_internal_routes: {len(missing_routes)}")
    print(f"local_asset_refs_checked: {assets_checked}")
    print(f"missing_local_asset_refs: {len(missing_assets)}")
    print(f"forbidden_pattern_hits: {len(forbidden_hits)}")
    print(f"external_script_refs: {len(external_scripts)}")
    print(f"duplicate_id_hits: {len(duplicate_ids)}")
    print(f"missing_internal_fragment_targets: {len(missing_fragments)}")
    print(f"sitemap_urls: {sitemap_count}")
    print(f"sitemap_errors: {len(sitemap_errors)}")

    for path, source in missing_routes[:50]:
        print(f"missing route: {path} <- {source}")
    for source, tag, attr, url in missing_assets[:50]:
        print(f"missing asset: {source} | {tag} | {attr} | {url}")
    for source, pattern in forbidden_hits[:50]:
        print(f"forbidden pattern: {source} | {pattern}")
    for source, src in external_scripts[:50]:
        print(f"external script: {source} | {src}")
    for source, id_value, count in duplicate_ids[:50]:
        print(f"duplicate id: {source} | {id_value} | {count}")
    for source, href, target in missing_fragments[:50]:
        print(f"missing internal fragment target: {source} | {href} | {target}")
    for error in sitemap_errors:
        print(f"sitemap error: {error}")

    failed = bool(
        missing_routes
        or missing_assets
        or forbidden_hits
        or external_scripts
        or duplicate_ids
        or missing_fragments
        or sitemap_errors
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
