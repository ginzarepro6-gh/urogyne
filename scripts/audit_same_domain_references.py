#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "_deploy" / "urogyne-static"
OUTPUT = ROOT / "same-domain-references-audit.md"
TEXT_EXTENSIONS = {".html", ".xml", ".txt"}


def iter_text_files(base: Path) -> list[Path]:
    return sorted(path for path in base.rglob("*") if path.is_file() and path.suffix.lower() in TEXT_EXTENSIONS)


def classify(path: Path, text: str, start: int) -> str:
    rel = path.relative_to(PACKAGE).as_posix()
    context = text[max(0, start - 220) : start + 260].lower()
    if rel == "sitemap.xml" and "<loc>" in context:
        return "sitemap loc"
    if rel == "robots.txt" and "sitemap:" in context:
        return "robots sitemap"
    if rel == "llms.txt":
        return "llms URL list"
    if "rel=\"canonical\"" in context or "rel='canonical'" in context:
        return "canonical URL"
    if "og:url" in context:
        return "Open Graph URL"
    if "twitter:" in context:
        return "Twitter card URL"
    if "twitter.com/share" in context or "facebook.com" in context or "line.me/" in context or "b.hatena.ne.jp" in context:
        return "social share parameter"
    if "href=" in context:
        return "same-domain href"
    if "src=" in context:
        return "same-domain src"
    return "other same-domain reference"


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventory same-domain absolute references in the upload package.")
    parser.add_argument("--base-url", default="https://urogyne.jp")
    args = parser.parse_args()

    base_url = args.base_url.rstrip("/")
    parsed = urlparse(base_url)
    if not parsed.scheme or not parsed.netloc:
        print(f"invalid_base_url: {args.base_url}")
        return 1

    if not PACKAGE.exists():
        print(f"package_missing: {PACKAGE.relative_to(ROOT)}")
        return 1

    pattern = re.compile(re.escape(base_url) + r"[^\s\"'<>)]*")
    counts: Counter[str] = Counter()
    file_counts: dict[str, set[str]] = defaultdict(set)
    examples: dict[str, tuple[str, str]] = {}

    for path in iter_text_files(PACKAGE):
        text = path.read_text(encoding="utf-8", errors="ignore")
        for match in pattern.finditer(text):
            category = classify(path, text, match.start())
            rel = path.relative_to(PACKAGE).as_posix()
            counts[category] += 1
            file_counts[category].add(rel)
            examples.setdefault(category, (rel, match.group(0)[:220]))

    lines = [
        "# Same-domain References Audit\n\n",
        "This report inventories absolute references to the expected production domain inside `_deploy/urogyne-static/`.\n\n",
        f"- Expected base URL: `{base_url}`\n",
        f"- Total references: {sum(counts.values())}\n\n",
        "| Category | References | Files | Example |\n",
        "| --- | ---: | ---: | --- |\n",
    ]
    for category, count in counts.most_common():
        example_file, example_url = examples[category]
        safe_example = example_url.replace("|", "\\|")
        lines.append(f"| {category} | {count} | {len(file_counts[category])} | `{example_file}` `{safe_example}` |\n")

    lines.extend(
        [
            "\n## Production Note\n\n",
            "- If the final public domain remains `https://urogyne.jp`, these references are expected.\n",
            "- If deploying under a different final domain, update `BASE_URL` in `scripts/generate_deployment_files.py`, decide whether same-domain HTML/social/canonical references should be replaced, rebuild the package, and rerun this audit.\n",
        ]
    )
    OUTPUT.write_text("".join(lines), encoding="utf-8")

    print(f"same_domain_expected_base_url: {base_url}")
    print(f"same_domain_reference_categories: {len(counts)}")
    print(f"same_domain_references: {sum(counts.values())}")
    print(f"same_domain_report: {OUTPUT.relative_to(ROOT)}")
    for category, count in counts.most_common():
        print(f"same_domain_category: {category} | refs={count} | files={len(file_counts[category])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
