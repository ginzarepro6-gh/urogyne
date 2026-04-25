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
SITE_ROOT = ROOT / "public"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


def sitemap_paths() -> list[str]:
    sitemap = SITE_ROOT / "sitemap.xml"
    tree = ET.parse(sitemap)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    paths = []
    for node in tree.getroot().findall(ns + "url"):
        loc = node.find(ns + "loc")
        if loc is not None and loc.text:
            paths.append(urlparse(loc.text).path or "/")
    return sorted(set(paths))


def extra_paths() -> list[str]:
    paths = [
        "/404.html",
        "/robots.txt",
        "/sitemap.xml",
        "/llms.txt",
        "/wp-content/themes/urogyne-jp_0.1/pdf/femicushion_pamphlet_2023.pdf",
        "/wp-content/themes/urogyne-jp_0.1/pdf/xhold_2023.pdf",
        "/wp-content/themes/urogyne-jp_0.1/pdf/xhold_order_2024.pdf",
    ]
    for path in [
        SITE_ROOT / "assets/live/wp-content/themes/urogyne-jp_0.1/pdf/femicushion_handling_instructions.pdf",
        SITE_ROOT / "assets/live/wp-content/themes/urogyne-jp_0.1/pdf/order.pdf",
        SITE_ROOT / "assets/live/wp-content/themes/urogyne-jp_0.1/pdf/0502_A3pamphlet_Naka_2025.pdf",
        SITE_ROOT / "assets/live/wp-content/themes/urogyne-jp_0.1/pdf/femicushion_pamphlet_2022.pdf",
    ]:
        if path.exists():
            paths.append("/" + path.relative_to(SITE_ROOT).as_posix())
    return paths


def fetch(base_url: str, path: str, timeout: float) -> tuple[int | None, str | None]:
    encoded_path = quote(path, safe="/%#?=&")
    url = base_url.rstrip("/") + encoded_path
    try:
        req = Request(url, headers={"User-Agent": "MMJHP-static-smoke/1.0"}, method="HEAD")
        with urlopen(req, timeout=timeout) as response:
            return response.status, None
    except Exception as exc:  # noqa: BLE001 - reporting exact request failure is the goal.
        return None, str(exc)


def run_server(port: int) -> tuple[socketserver.TCPServer, threading.Thread]:
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(SITE_ROOT), **kwargs)
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, thread


def main() -> int:
    parser = argparse.ArgumentParser(description="Smoke test the static site over HTTP.")
    parser.add_argument("--port", type=int, default=4173)
    parser.add_argument("--timeout", type=float, default=10.0)
    args = parser.parse_args()

    paths = sitemap_paths() + extra_paths()
    paths = sorted(set(paths))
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

    print(f"http_paths_checked: {len(paths)}")
    print(f"http_failures: {len(failures)}")
    for path, status, error in failures[:50]:
        print(f"failure: {path} | status={status} | error={error}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
