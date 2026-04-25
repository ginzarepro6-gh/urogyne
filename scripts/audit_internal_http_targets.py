#!/usr/bin/env python3
from __future__ import annotations

import argparse
import contextlib
import http.server
import socketserver
import sys
import threading
import time
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlparse
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SITE_HOSTS = {"urogyne.jp", "www.urogyne.jp"}
IGNORED_DIRS = {"screenshots", ".git", ".playwright-mcp", "_deploy",
    "RELOCATION", "dist", "drafts"}


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return

    def handle(self) -> None:
        with contextlib.suppress(BrokenPipeError, ConnectionResetError):
            super().handle()


def iter_html_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.html")
        if not any(part in IGNORED_DIRS for part in path.parts)
    )


def source_url_for(html_path: Path) -> str:
    if html_path == ROOT / "index.html":
        return "/"
    return "/" + html_path.parent.relative_to(ROOT).as_posix().strip("/") + "/"


def normalize_internal_path(raw_url: str, source_url: str) -> str | None:
    href = raw_url.strip()
    if not href or href.startswith(("#", "mailto:", "tel:", "javascript:")):
        return None

    parsed = urlparse(href)
    if parsed.netloc and parsed.netloc not in SITE_HOSTS:
        return None
    if parsed.scheme and parsed.scheme not in {"http", "https"}:
        return None

    if parsed.scheme in {"http", "https"} and parsed.netloc in SITE_HOSTS:
        path = parsed.path or "/"
    elif href.startswith("/"):
        path = parsed.path or "/"
    else:
        path = urlparse(urljoin(source_url, href)).path or "/"

    path = unquote(path)
    if path.startswith(("/wp-json", "/xmlrpc.php")):
        return None
    return path


def collect_internal_targets(html_files: list[Path]) -> set[str]:
    targets: set[str] = set()
    for html_path in html_files:
        soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
        source_url = source_url_for(html_path)
        for tag, attr in (("a", "href"), ("form", "action")):
            for element in soup.find_all(tag):
                path = normalize_internal_path(element.get(attr) or "", source_url)
                if path is not None:
                    targets.add(path)
    return targets


def collect_side_menu_targets() -> list[str]:
    soup = BeautifulSoup((ROOT / "index.html").read_text(errors="ignore"), "html.parser")
    paths: list[str] = []
    for anchor in soup.select(".sideNavi a[href]"):
        path = normalize_internal_path(anchor.get("href") or "", "/")
        if path is not None and path not in paths:
            paths.append(path)
    return paths


def fetch(base_url: str, path: str, timeout: float) -> tuple[int | None, str | None]:
    encoded_path = quote(path, safe="/%#?=&-._~")
    url = base_url.rstrip("/") + encoded_path
    try:
        request = Request(url, headers={"User-Agent": "MMJHP-internal-link-audit/1.0"}, method="HEAD")
        with urlopen(request, timeout=timeout) as response:
            return response.status, None
    except Exception as exc:  # noqa: BLE001 - exact request failure is audit output.
        return None, str(exc)


def run_server(port: int) -> tuple[socketserver.TCPServer, threading.Thread]:
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(ROOT), **kwargs)
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, thread


def audit_paths(base_url: str, paths: list[str], timeout: float) -> list[tuple[str, int | None, str | None]]:
    failures: list[tuple[str, int | None, str | None]] = []
    for path in paths:
        status, error = fetch(base_url, path, timeout)
        if status is None or not (200 <= status < 400):
            failures.append((path, status, error))
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit side-menu and internal HTML targets over local HTTP.")
    parser.add_argument("--port", type=int, default=4176)
    parser.add_argument("--timeout", type=float, default=10.0)
    args = parser.parse_args()

    html_files = iter_html_files()
    side_menu_paths = collect_side_menu_targets()
    internal_paths = sorted(collect_internal_targets(html_files))
    base_url = f"http://127.0.0.1:{args.port}"

    httpd, thread = run_server(args.port)
    try:
        time.sleep(0.2)
        side_failures = audit_paths(base_url, side_menu_paths, args.timeout)
        internal_failures = audit_paths(base_url, internal_paths, args.timeout)
    finally:
        httpd.shutdown()
        httpd.server_close()
        with contextlib.suppress(Exception):
            thread.join(timeout=1)

    print(f"html_files_scanned: {len(html_files)}")
    print(f"side_menu_http_paths: {len(side_menu_paths)}")
    print(f"side_menu_http_failures: {len(side_failures)}")
    print(f"unique_internal_http_targets: {len(internal_paths)}")
    print(f"internal_http_failures: {len(internal_failures)}")

    for path, status, error in side_failures[:50]:
        print(f"side menu failure: {path} | status={status} | error={error}")
    for path, status, error in internal_failures[:50]:
        print(f"internal failure: {path} | status={status} | error={error}")

    return 1 if side_failures or internal_failures else 0


if __name__ == "__main__":
    sys.exit(main())
