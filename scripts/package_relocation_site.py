#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE_PACKAGE = ROOT / "_deploy" / "urogyne-static"
RELOCATION_ROOT = ROOT / "RELOCATION"
TEXT_SUFFIXES = {
    ".css",
    ".conf",
    ".html",
    ".js",
    ".json",
    ".txt",
    ".xml",
}
TEXT_NAMES = {
    ".htaccess",
    "_redirects",
}
OLD_BASES = (
    "https://urogyne.jp",
    "http://urogyne.jp",
    "https://www.urogyne.jp",
    "http://www.urogyne.jp",
)
ENCODED_OLD_BASES = (
    "https%3A%2F%2Furogyne.jp",
    "http%3A%2F%2Furogyne.jp",
    "https%3A%2F%2Fwww.urogyne.jp",
    "http%3A%2F%2Fwww.urogyne.jp",
)
REDIRECTS = [
    ("/add_purchase/", "/option/"),
    ("/first_purchase/", "/item/"),
    ("/prolapse/", "/prolapse/intercourse/"),
    ("/prolapse/urineleak/", "/andropathy/urineleak/"),
    ("/femicushion/uterine_prolapse/", "/prolapse/uterine_prolapse/"),
    ("/femicushion/insurance/", "/prolapse/insurance/"),
]


def normalized_base_path(value: str) -> str:
    path = "/" + value.strip("/")
    return "/" if path == "/" else path


def should_rewrite(path: Path) -> bool:
    return path.name in TEXT_NAMES or path.suffix in TEXT_SUFFIXES


def prefix_root_relative(text: str, base_path: str) -> str:
    if base_path == "/":
        return text
    base_name = re.escape(base_path.strip("/"))
    root_relative_re = re.compile(
        r"(?P<prefix>(?:href|src|action|content|srcset)=['\"]|url\(['\"]?)/"
        rf"(?!(?:/|{base_name}(?:/|$)))"
    )
    return root_relative_re.sub(lambda match: f"{match.group('prefix')}{base_path}/", text)


def rewrite_text(text: str, base_url: str, base_path: str) -> str:
    for old_base in OLD_BASES:
        text = text.replace(old_base, base_url)
    encoded_base_url = base_url.replace(":", "%3A").replace("/", "%2F")
    for old_base in ENCODED_OLD_BASES:
        text = text.replace(old_base, encoded_base_url)
    return prefix_root_relative(text, base_path)


def relocate_path(base_path: str, path: str) -> str:
    return f"{base_path}{path if path.startswith('/') else '/' + path}"


def rewrite_files(output: Path, base_url: str, base_path: str) -> tuple[int, int]:
    files_rewritten = 0
    replacements = 0
    for path in sorted(p for p in output.rglob("*") if p.is_file() and should_rewrite(p)):
        try:
            original = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rewritten = rewrite_text(original, base_url, base_path)
        if rewritten == original:
            continue
        path.write_text(rewritten, encoding="utf-8")
        files_rewritten += 1
        replacements += 1
    return files_rewritten, replacements


def write_relocation_deployment_files(output: Path, base_url: str, base_path: str) -> None:
    redirect_aliases = {src for src, _ in REDIRECTS}
    paths = sorted(
        "/"
        + html_path.parent.relative_to(output).as_posix().strip("/")
        + "/"
        for html_path in output.rglob("index.html")
        if html_path.parent != output
        and (
            "/"
            + html_path.parent.relative_to(output).as_posix().strip("/")
            + "/"
        )
        not in redirect_aliases
    )
    if (output / "index.html").exists():
        paths.insert(0, "/")

    urlset = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    today = datetime.now(timezone.utc).date().isoformat()
    for path in paths:
        url = ET.SubElement(urlset, "url")
        ET.SubElement(url, "loc").text = f"{base_url}{path}"
        ET.SubElement(url, "lastmod").text = today
    ET.ElementTree(urlset).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)

    (output / "robots.txt").write_text(
        f"User-agent: *\nAllow: {base_path}/\n\nSitemap: {base_url}/sitemap.xml\n",
        encoding="utf-8",
    )
    (output / "_redirects").write_text(
        "".join(f"{relocate_path(base_path, src)} {relocate_path(base_path, dst)} 301\n" for src, dst in REDIRECTS)
        + f"{base_path}/* {base_path}/404.html 404\n",
        encoding="utf-8",
    )
    (output / ".htaccess").write_text(
        "RewriteEngine On\n\n"
        f"ErrorDocument 404 {base_path}/404.html\n\n"
        + "".join(f"Redirect 301 {relocate_path(base_path, src)} {relocate_path(base_path, dst)}\n" for src, dst in REDIRECTS),
        encoding="utf-8",
    )
    nginx = [
        "# Include these rules inside the target server block.\n",
        f"error_page 404 {base_path}/404.html;\n",
    ]
    nginx.extend(f"location = {relocate_path(base_path, src)} {{ return 301 {relocate_path(base_path, dst)}; }}\n" for src, dst in REDIRECTS)
    (output / "nginx-redirects.conf").write_text("".join(nginx), encoding="utf-8")


def write_manifest(output: Path, base_url: str, base_path: str) -> None:
    files = sorted(path for path in output.rglob("*") if path.is_file())
    html_pages = sum(1 for path in files if path.name == "index.html")
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": str(SOURCE_PACKAGE.relative_to(ROOT)),
        "output": str(output.relative_to(ROOT)),
        "base_url": base_url,
        "base_path": base_path,
        "files": len(files) - 1,
        "html_pages": html_pages,
        "notes": [
            "Relocation package for subdirectory deployment.",
            "Upload the directory named by base_path under the target web root.",
            "Root-relative internal links are rewritten to include base_path.",
        ],
    }
    (output / "deployment-manifest.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def audit_output(output: Path, base_url: str, base_path: str) -> list[str]:
    failures: list[str] = []
    old_domain_hits = 0
    unprefixed_root_relative_attrs = 0
    external_script_refs = 0

    attr_re = re.compile(r"\\b(?:href|src|action|content)=['\"](?P<value>[^'\"]+)['\"]")
    for path in sorted(p for p in output.rglob("*") if p.is_file() and should_rewrite(p)):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for old_base in OLD_BASES:
            old_domain_hits += text.count(old_base)
        if path.suffix == ".html":
            for match in attr_re.finditer(text):
                value = match.group("value").strip()
                if value.startswith(("http://", "https://", "//")):
                    parsed = urlparse(value if not value.startswith("//") else "https:" + value)
                    if path.suffix == ".html" and "<script" in text[max(0, match.start() - 20):match.start()].lower():
                        external_script_refs += 1
                    continue
                if value.startswith("/") and not value.startswith(base_path + "/") and value != base_path:
                    unprefixed_root_relative_attrs += 1

    if old_domain_hits:
        failures.append(f"old urogyne domain refs remain: {old_domain_hits}")
    if unprefixed_root_relative_attrs:
        failures.append(f"unprefixed root-relative attrs remain: {unprefixed_root_relative_attrs}")
    if external_script_refs:
        failures.append(f"external script refs remain: {external_script_refs}")
    if not (output / "index.html").exists():
        failures.append("index.html missing")
    if not (output / "assets").exists():
        failures.append("assets directory missing")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a subdirectory deployment copy under RELOCATION/.")
    parser.add_argument("--base-path", default="/mmj", help="URL path prefix, for example /mmj")
    parser.add_argument("--base-url", default="https://toaoptics.com/mmj", help="Public base URL")
    args = parser.parse_args()

    base_path = normalized_base_path(args.base_path)
    base_url = args.base_url.rstrip("/")
    output = RELOCATION_ROOT / base_path.strip("/")

    if not SOURCE_PACKAGE.exists():
        raise SystemExit("source package missing: run scripts/release_check.py first")
    if output.exists():
        shutil.rmtree(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE_PACKAGE, output)

    files_rewritten, replacement_batches = rewrite_files(output, base_url, base_path)
    write_relocation_deployment_files(output, base_url, base_path)
    write_manifest(output, base_url, base_path)
    failures = audit_output(output, base_url, base_path)

    files = sum(1 for path in output.rglob("*") if path.is_file())
    html_pages = sum(1 for path in output.rglob("index.html"))
    print(f"relocation_output: {output.relative_to(ROOT)}")
    print(f"relocation_base_url: {base_url}")
    print(f"relocation_base_path: {base_path}")
    print(f"relocation_files: {files}")
    print(f"relocation_html_pages: {html_pages}")
    print(f"relocation_files_rewritten: {files_rewritten}")
    print(f"relocation_rewrite_batches: {replacement_batches}")
    print(f"relocation_audit_failures: {len(failures)}")
    for failure in failures:
        print(f"relocation audit failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
