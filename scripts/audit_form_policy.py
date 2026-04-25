#!/usr/bin/env python3
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
IGNORED_DIRS = {"screenshots", ".git", ".playwright-mcp", "_deploy",
    "RELOCATION", "dist", "drafts"}

SHOPMAKER_ACTION = "https://www.shopmaker.jp/pro/nc031342/cart/add"
FORM_MAILER_ACTION = "https://pro.form-mailer.jp/fm/service/Forms/complete"

EXPECTED_COUNTS = {
    (SHOPMAKER_ACTION, "get"): 251,
    (SHOPMAKER_ACTION, "post"): 2,
    (FORM_MAILER_ACTION, "post"): 1,
    ("", "post"): 1,
}


def iter_html_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.html")
        if not any(part in IGNORED_DIRS for part in path.parts)
    )


def main() -> int:
    counts: Counter[tuple[str, str]] = Counter()
    pages: defaultdict[tuple[str, str], set[str]] = defaultdict(set)

    for html_path in iter_html_files():
        soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
        for form in soup.find_all("form"):
            action = (form.get("action") or "").strip()
            method = (form.get("method") or "get").strip().lower()
            key = (action, method)
            counts[key] += 1
            pages[key].add(html_path.relative_to(ROOT).as_posix())

    failures: list[str] = []
    for key, expected in EXPECTED_COUNTS.items():
        actual = counts.get(key, 0)
        if actual != expected:
            failures.append(f"count mismatch: action={key[0] or '(empty)'} method={key[1]} expected={expected} actual={actual}")
    for key, actual in counts.items():
        if key not in EXPECTED_COUNTS:
            failures.append(f"unexpected form target: action={key[0] or '(empty)'} method={key[1]} count={actual}")

    print(f"forms_total: {sum(counts.values())}")
    print(f"form_target_groups: {len(counts)}")
    print(f"shopmaker_forms: {counts[(SHOPMAKER_ACTION, 'get')] + counts[(SHOPMAKER_ACTION, 'post')]}")
    print(f"form_mailer_forms: {counts[(FORM_MAILER_ACTION, 'post')]}")
    print(f"empty_action_forms: {counts[('', 'post')]}")
    print(f"form_policy_failures: {len(failures)}")

    for failure in failures:
        print(f"failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
