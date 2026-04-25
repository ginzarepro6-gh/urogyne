#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote, urljoin, urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = ROOT / "public"
REDIRECTS = [
    ("/add_purchase/", "/option/"),
    ("/first_purchase/", "/item/"),
    ("/prolapse/", "/prolapse/intercourse/"),
    ("/prolapse/urineleak/", "/andropathy/urineleak/"),
    ("/femicushion/uterine_prolapse/", "/prolapse/uterine_prolapse/"),
    ("/femicushion/insurance/", "/prolapse/insurance/"),
]
EXTRA_PATHS = [
    "/404.html",
    "/robots.txt",
    "/sitemap.xml",
    "/llms.txt",
    "/wp-content/themes/urogyne-jp_0.1/pdf/femicushion_pamphlet_2023.pdf",
    "/wp-content/themes/urogyne-jp_0.1/pdf/xhold_2023.pdf",
    "/wp-content/themes/urogyne-jp_0.1/pdf/xhold_order_2024.pdf",
]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        return None


def sitemap_paths() -> list[str]:
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    root = ET.parse(SITE_ROOT / "sitemap.xml").getroot()
    return sorted(
        {
            urlparse(node.find(ns + "loc").text).path or "/"
            for node in root.findall(ns + "url")
            if node.find(ns + "loc") is not None and node.find(ns + "loc").text
        }
    )


def encode_url(base_url: str, path: str) -> str:
    return urljoin(base_url.rstrip("/") + "/", quote(path.lstrip("/"), safe="/%#?=&"))


def fetch_status(base_url: str, path: str, timeout: float, follow_redirects: bool = True) -> tuple[int | None, str | None, str | None]:
    opener = build_opener() if follow_redirects else build_opener(NoRedirect)
    req = Request(
        encode_url(base_url, path),
        method="HEAD",
        headers={"User-Agent": "MMJHP-deployed-verify/1.0"},
    )
    try:
        with opener.open(req, timeout=timeout) as response:
            return response.status, response.geturl(), None
    except Exception as exc:  # noqa: BLE001 - report deployment failure exactly.
        status = getattr(getattr(exc, "fp", None), "status", None) or getattr(exc, "code", None)
        location = None
        headers = getattr(exc, "headers", None)
        if headers:
            location = headers.get("Location")
        return status, location, str(exc)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a deployed/staging static site.")
    parser.add_argument("--base-url", required=True, help="Example: https://example.com")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--skip-redirects", action="store_true")
    args = parser.parse_args()

    paths = sorted(set(sitemap_paths() + EXTRA_PATHS))
    failures: list[str] = []
    for path in paths:
        status, final_url, error = fetch_status(args.base_url, path, args.timeout, follow_redirects=True)
        if status != 200:
            failures.append(f"path failure: {path} | status={status} | final={final_url} | error={error}")

    redirect_failures: list[str] = []
    if not args.skip_redirects:
        for source, target in REDIRECTS:
            status, location, error = fetch_status(args.base_url, source, args.timeout, follow_redirects=False)
            if status not in (301, 302, 307, 308):
                redirect_failures.append(f"redirect status failure: {source} | status={status} | error={error}")
                continue
            if not location:
                redirect_failures.append(f"redirect missing location: {source}")
                continue
            resolved_path = urlparse(urljoin(args.base_url, location)).path
            if resolved_path.rstrip("/") != target.rstrip("/"):
                redirect_failures.append(f"redirect target failure: {source} -> {location}; expected {target}")

    print(f"base_url: {args.base_url.rstrip('/')}")
    print(f"deployed_paths_checked: {len(paths)}")
    print(f"deployed_path_failures: {len(failures)}")
    print(f"redirects_checked: {0 if args.skip_redirects else len(REDIRECTS)}")
    print(f"redirect_failures: {len(redirect_failures)}")
    for failure in failures[:50]:
        print(failure)
    for failure in redirect_failures[:50]:
        print(failure)
    return 1 if failures or redirect_failures else 0


if __name__ == "__main__":
    sys.exit(main())
