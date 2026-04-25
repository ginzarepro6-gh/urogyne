#!/usr/bin/env python3
from __future__ import annotations

import argparse
import contextlib
import http.server
import socketserver
import sys
import threading
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote, urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "_deploy" / "urogyne-static"

EXTRA_PATHS = [
    "/404.html",
    "/robots.txt",
    "/sitemap.xml",
    "/llms.txt",
    "/wp-content/themes/urogyne-jp_0.1/pdf/femicushion_pamphlet_2023.pdf",
    "/wp-content/themes/urogyne-jp_0.1/pdf/xhold_2023.pdf",
    "/wp-content/themes/urogyne-jp_0.1/pdf/xhold_order_2024.pdf",
]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def sitemap_paths() -> list[str]:
    sitemap = PACKAGE / "sitemap.xml"
    tree = ET.parse(sitemap)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    paths = []
    for node in tree.getroot().findall(ns + "url"):
        loc = node.find(ns + "loc")
        if loc is not None and loc.text:
            paths.append(urlparse(loc.text).path or "/")
    return sorted(set(paths))


def fetch(base_url: str, path: str, timeout: float) -> tuple[int | None, str | None]:
    encoded_path = quote(path, safe="/%#?=&")
    url = base_url.rstrip("/") + encoded_path
    try:
        req = Request(url, headers={"User-Agent": "MMJHP-package-smoke/1.0"}, method="HEAD")
        with urlopen(req, timeout=timeout) as response:
            return response.status, None
    except Exception as exc:  # noqa: BLE001 - report exact HTTP smoke failure.
        return None, str(exc)


def run_server(port: int) -> tuple[ReusableTCPServer, threading.Thread]:
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(PACKAGE), **kwargs)
    httpd = ReusableTCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, thread


def main() -> int:
    parser = argparse.ArgumentParser(description="Smoke test the generated upload package over local HTTP.")
    parser.add_argument("--port", type=int, default=4175)
    parser.add_argument("--timeout", type=float, default=10.0)
    args = parser.parse_args()

    if not PACKAGE.exists():
        print(f"package_missing: {PACKAGE.relative_to(ROOT)}")
        return 1

    paths = sorted(set(sitemap_paths() + EXTRA_PATHS))
    base_url = f"http://127.0.0.1:{args.port}"

    httpd, thread = run_server(args.port)
    failures: list[tuple[str, int | None, str | None]] = []
    try:
        time.sleep(0.2)
        for path in paths:
            status, error = fetch(base_url, path, args.timeout)
            if status != 200:
                failures.append((path, status, error))
    finally:
        httpd.shutdown()
        httpd.server_close()
        with contextlib.suppress(Exception):
            thread.join(timeout=1)

    print(f"package_http_paths_checked: {len(paths)}")
    print(f"package_http_failures: {len(failures)}")
    print("package_redirects_checked: 0")
    for path, status, error in failures[:50]:
        print(f"failure: {path} | status={status} | error={error}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
