#!/usr/bin/env python3
from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_DIR = ROOT / "_deploy" / "urogyne-static"
SOURCE_DIR = PACKAGE_DIR if PACKAGE_DIR.exists() else ROOT
OUTPUT = ROOT / "external-references-audit.md"
ATTRS = [
    ("a", "href"),
    ("script", "src"),
    ("iframe", "src"),
    ("img", "src"),
    ("link", "href"),
    ("form", "action"),
]


def classify(host: str) -> str:
    if "shopmaker.jp" in host:
        return "Purchase/cart integration"
    if "pro.form-mailer.jp" in host:
        return "Contact form integration"
    if host in {"www.instagram.com", "twitter.com", "www.facebook.com", "line.me", "b.hatena.ne.jp", "platform.twitter.com"}:
        return "SNS static link/share"
    if host in {"www.youtube.com", "youtube.com"}:
        return "Video static link"
    if host == "www.femicushion.com":
        return "External owned/related site"
    if host == "myroad-online.jp":
        return "External article/reference"
    return "Outbound reference"


def iter_html_files() -> list[Path]:
    return sorted(p for p in SOURCE_DIR.rglob("*.html") if p.is_file())


def main() -> int:
    counts: Counter[str] = Counter()
    examples: dict[str, list[tuple[str, str, str, str]]] = defaultdict(list)
    for html_path in iter_html_files():
        soup = BeautifulSoup(html_path.read_text(errors="ignore"), "html.parser")
        rel = html_path.relative_to(SOURCE_DIR).as_posix()
        for tag, attr in ATTRS:
            for element in soup.find_all(tag):
                url = (element.get(attr) or "").strip()
                if url.startswith("//"):
                    url = "https:" + url
                if not url.startswith(("http://", "https://")):
                    continue
                host = urlparse(url).netloc.lower()
                if not host or host == "urogyne.jp":
                    continue
                counts[host] += 1
                if len(examples[host]) < 5:
                    examples[host].append((rel, tag, attr, url[:180]))

    lines: list[str] = []
    lines.append("# External References Audit\n\n")
    lines.append("Generated from `_deploy/urogyne-static/` when present; otherwise from the repository root.\n\n")
    lines.append(f"- HTML files scanned: {len(iter_html_files())}\n")
    lines.append(f"- External hosts: {len(counts)}\n")
    lines.append(f"- External references: {sum(counts.values())}\n\n")
    lines.append("## Host Summary\n\n")
    lines.append("| Host | Count | Classification |\n| --- | ---: | --- |\n")
    for host, count in counts.most_common():
        lines.append(f"| `{host}` | {count} | {classify(host)} |\n")

    lines.append("\n## Examples\n\n")
    for host, count in counts.most_common():
        lines.append(f"### `{host}` ({count})\n\n")
        lines.append(f"Classification: {classify(host)}\n\n")
        lines.append("| File | Tag | Attr | URL |\n| --- | --- | --- | --- |\n")
        for rel, tag, attr, url in examples[host]:
            safe_url = url.replace("|", "%7C")
            lines.append(f"| `{rel}` | `{tag}` | `{attr}` | {safe_url} |\n")
        lines.append("\n")

    OUTPUT.write_text("".join(lines), encoding="utf-8")
    print(f"external_hosts: {len(counts)}")
    print(f"external_references: {sum(counts.values())}")
    print(f"output: {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
