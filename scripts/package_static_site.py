#!/usr/bin/env python3
from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "_deploy" / "urogyne-static"
EXCLUDED_DIRS = {
    ".git",
    ".playwright-mcp",
    "_deploy",
    "RELOCATION",
    "dist",
    "drafts",
    "screenshots",
    "scripts",
}
EXCLUDED_SUFFIXES = {
    ".md",
}
EXCLUDED_FILES = {
    ".DS_Store",
}
FORCE_INCLUDED_FILES = {
    ".htaccess",
    "_redirects",
    "llms.txt",
    "nginx-redirects.conf",
    "robots.txt",
    "sitemap.xml",
}


def should_include(path: Path) -> bool:
    rel = path.relative_to(ROOT)
    if rel.parts and rel.parts[0] in EXCLUDED_DIRS:
        return False
    if path.name in EXCLUDED_FILES:
        return False
    if rel.as_posix() in FORCE_INCLUDED_FILES:
        return True
    if path.suffix in EXCLUDED_SUFFIXES:
        return False
    return True


def copy_runtime_files() -> list[Path]:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True)

    copied: list[Path] = []
    for source in sorted(ROOT.rglob("*")):
        if source.is_dir():
            continue
        if not should_include(source):
            continue
        rel = source.relative_to(ROOT)
        target = OUTPUT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        copied.append(rel)
    return copied


def write_manifest(copied: list[Path]) -> None:
    html_pages = sum(1 for path in copied if path.name == "index.html")
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "output": str(OUTPUT.relative_to(ROOT)),
        "files": len(copied),
        "html_pages": html_pages,
        "notes": [
            "This package excludes working docs, screenshots, scripts, drafts, and Playwright traces.",
            "Run scripts/verify_static_site.py and scripts/smoke_http_server.py from the repository root before packaging.",
            "If deploying to Apache, keep .htaccess. If deploying to Nginx or Netlify-style hosting, use the matching redirect file.",
        ],
    }
    (OUTPUT / "deployment-manifest.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    copied = copy_runtime_files()
    write_manifest(copied)
    print(f"output: {OUTPUT.relative_to(ROOT)}")
    print(f"files_copied: {len(copied)}")
    print(f"html_pages: {sum(1 for path in copied if path.name == 'index.html')}")
    print("manifest: _deploy/urogyne-static/deployment-manifest.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
