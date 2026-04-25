#!/usr/bin/env python3
from __future__ import annotations

from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://urogyne.jp"
IGNORED_DIRS = {"screenshots", ".git", ".playwright-mcp", "_deploy",
    "RELOCATION", "dist"}
REDIRECTS = [
    ("/add_purchase/", "/option/"),
    ("/first_purchase/", "/item/"),
    ("/prolapse/", "/prolapse/intercourse/"),
    ("/prolapse/urineleak/", "/andropathy/urineleak/"),
    ("/femicushion/uterine_prolapse/", "/prolapse/uterine_prolapse/"),
    ("/femicushion/insurance/", "/prolapse/insurance/"),
]
REDIRECT_ALIASES = {src for src, _ in REDIRECTS}


def implemented_paths() -> list[str]:
    paths: set[str] = set()
    for html_path in ROOT.rglob("index.html"):
        if any(part in IGNORED_DIRS for part in html_path.parts):
            continue
        rel = html_path.parent.relative_to(ROOT).as_posix()
        path = "/" if rel == "." else f"/{rel.strip('/')}/"
        if path not in REDIRECT_ALIASES:
            paths.add(path)
    return sorted(paths)


def write_sitemap(paths: list[str]) -> None:
    today = date.today().isoformat()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>\n']
    lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for path in paths:
        lines.append("  <url>\n")
        lines.append(f"    <loc>{escape(BASE_URL + path)}</loc>\n")
        lines.append(f"    <lastmod>{today}</lastmod>\n")
        lines.append("  </url>\n")
    lines.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("".join(lines), encoding="utf-8")


def write_robots() -> None:
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )


def write_redirects() -> None:
    (ROOT / "_redirects").write_text(
        "".join(f"{src} {dst} 301\n" for src, dst in REDIRECTS) + "/* /404.html 404\n",
        encoding="utf-8",
    )
    (ROOT / ".htaccess").write_text(
        "RewriteEngine On\n\n"
        "ErrorDocument 404 /404.html\n\n"
        + "".join(f"Redirect 301 {src} {dst}\n" for src, dst in REDIRECTS),
        encoding="utf-8",
    )
    nginx = ["# Include these rules inside the target server block.\n", "error_page 404 /404.html;\n"]
    nginx.extend(f"location = {src} {{ return 301 {dst}; }}\n" for src, dst in REDIRECTS)
    (ROOT / "nginx-redirects.conf").write_text("".join(nginx), encoding="utf-8")


def main() -> int:
    paths = implemented_paths()
    write_sitemap(paths)
    write_robots()
    write_redirects()
    print(f"sitemap_urls: {len(paths)}")
    print(f"redirect_rules: {len(REDIRECTS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
