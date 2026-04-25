#!/usr/bin/env python3
from __future__ import annotations

import argparse
import contextlib
import http.server
import re
import socketserver
import sys
import threading
import time
from pathlib import Path
from urllib.parse import quote

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "_deploy" / "urogyne-static"
SCREENSHOTS = ROOT / "screenshots"

PAGES = [
    ("/", "top"),
    ("/item/", "item"),
    ("/femicushion/", "femicushion"),
    ("/option/", "option"),
    ("/contact/", "contact"),
    ("/lp_femicushion/", "lp_femicushion"),
    ("/lp_xhold/", "lp_xhold"),
]

VIEWPORTS = [
    ("1280", 1280, 1800),
    ("375", 375, 1200),
]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def run_server(port: int) -> tuple[ReusableTCPServer, threading.Thread]:
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(PACKAGE), **kwargs)
    httpd = ReusableTCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, thread


def safe_name(value: str) -> str:
    value = value.strip("/").replace("/", "-") or "top"
    return re.sub(r"[^a-zA-Z0-9_.-]+", "-", value)


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture representative screenshots from the upload package.")
    parser.add_argument("--port", type=int, default=4176)
    parser.add_argument("--timeout-ms", type=int, default=15000)
    args = parser.parse_args()

    if not PACKAGE.exists():
        print(f"package_missing: {PACKAGE.relative_to(ROOT)}")
        return 1

    SCREENSHOTS.mkdir(exist_ok=True)
    base_url = f"http://127.0.0.1:{args.port}"
    httpd, thread = run_server(args.port)
    captured: list[Path] = []
    failures: list[str] = []

    try:
        time.sleep(0.2)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            try:
                for path, label in PAGES:
                    encoded_path = quote(path, safe="/%#?=&")
                    for width_label, width, height in VIEWPORTS:
                        page = browser.new_page(viewport={"width": width, "height": height})
                        try:
                            page.goto(base_url + encoded_path, wait_until="domcontentloaded", timeout=args.timeout_ms)
                            page.wait_for_timeout(1000)
                            output = SCREENSHOTS / f"urogyne-{safe_name(label)}-package-{width_label}-preupload.png"
                            page.screenshot(path=str(output), full_page=True)
                            captured.append(output)
                        except Exception as exc:  # noqa: BLE001 - screenshot failures need exact reporting.
                            failures.append(f"{path} {width_label}: {exc}")
                        finally:
                            page.close()
            finally:
                browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()
        with contextlib.suppress(Exception):
            thread.join(timeout=1)

    print(f"package_screenshot_pages: {len(PAGES)}")
    print(f"package_screenshot_files: {len(captured)}")
    print(f"package_screenshot_failures: {len(failures)}")
    for path in captured:
        print(f"captured: {path.relative_to(ROOT)}")
    for failure in failures:
        print(f"failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
