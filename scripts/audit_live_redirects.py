#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
from urllib.parse import urlparse

BASE_URL = "https://urogyne.jp"
REDIRECTS = [
    ("/add_purchase/", "/option/"),
    ("/first_purchase/", "/item/"),
    ("/prolapse/", "/prolapse/intercourse/"),
    ("/prolapse/urineleak/", "/andropathy/urineleak/"),
    ("/femicushion/uterine_prolapse/", "/prolapse/uterine_prolapse/"),
    ("/femicushion/insurance/", "/prolapse/insurance/"),
]


def curl_effective_url(base_url: str, path: str, timeout: float) -> tuple[str | None, str | None]:
    command = [
        "curl",
        "-L",
        "-I",
        "-s",
        "-o",
        "/dev/null",
        "--max-time",
        str(timeout),
        "-w",
        "%{http_code}\t%{url_effective}",
        base_url.rstrip("/") + path,
    ]
    result = subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode != 0:
        return None, result.stderr.strip() or f"curl exited {result.returncode}"
    parts = result.stdout.strip().split("\t", 1)
    if len(parts) != 2:
        return None, f"unexpected curl output: {result.stdout!r}"
    return parts[1], None


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare live urogyne.jp redirect aliases to the static deployment redirect plan.")
    parser.add_argument("--base-url", default=BASE_URL)
    parser.add_argument("--timeout", type=float, default=20.0)
    args = parser.parse_args()

    failures: list[str] = []
    for source, expected_target in REDIRECTS:
        effective_url, error = curl_effective_url(args.base_url, source, args.timeout)
        if error:
            failures.append(f"{source} | error={error}")
            continue
        effective_path = urlparse(effective_url or "").path
        if effective_path.rstrip("/") != expected_target.rstrip("/"):
            failures.append(f"{source} | effective={effective_url} | expected={expected_target}")

    print(f"base_url: {args.base_url.rstrip('/')}")
    print(f"live_redirects_checked: {len(REDIRECTS)}")
    print(f"live_redirect_failures: {len(failures)}")
    for failure in failures:
        print(f"failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
