#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "_deploy" / "urogyne-static"
MANIFEST = PACKAGE / "deployment-manifest.json"

REQUIRED_ROOT_FILES = {
    ".htaccess",
    "_redirects",
    "404.html",
    "index.html",
    "llms.txt",
    "nginx-redirects.conf",
    "robots.txt",
    "sitemap.xml",
}

FORBIDDEN_PARTS = {
    ".git",
    ".playwright-mcp",
    "_deploy",
    "RELOCATION",
    "dist",
    "drafts",
    "screenshots",
    "scripts",
}

FORBIDDEN_SUFFIXES = {
    ".md",
}


def package_files() -> list[Path]:
    if not PACKAGE.exists():
        return []
    return sorted(path for path in PACKAGE.rglob("*") if path.is_file())


def main() -> int:
    files = package_files()
    rel_files = [path.relative_to(PACKAGE) for path in files]
    rel_set = {path.as_posix() for path in rel_files}

    missing_required = sorted(REQUIRED_ROOT_FILES - rel_set)
    forbidden = sorted(
        path.as_posix()
        for path in rel_files
        if (path.parts and path.parts[0] in FORBIDDEN_PARTS)
        or path.suffix in FORBIDDEN_SUFFIXES
    )

    manifest_errors: list[str] = []
    manifest_payload = {}
    if not MANIFEST.exists():
        manifest_errors.append("deployment-manifest.json is missing")
    else:
        manifest_payload = json.loads(MANIFEST.read_text(encoding="utf-8"))
        manifest_files = manifest_payload.get("files")
        manifest_html_pages = manifest_payload.get("html_pages")
        runtime_files_without_manifest = len(files) - 1
        html_pages = sum(1 for path in rel_files if path.name == "index.html")
        if manifest_files != runtime_files_without_manifest:
            manifest_errors.append(f"manifest files={manifest_files}; expected {runtime_files_without_manifest}")
        if manifest_html_pages != html_pages:
            manifest_errors.append(f"manifest html_pages={manifest_html_pages}; expected {html_pages}")

    print(f"package: {PACKAGE.relative_to(ROOT)}")
    print(f"package_files: {len(files)}")
    print(f"package_html_pages: {sum(1 for path in rel_files if path.name == 'index.html')}")
    print(f"required_root_files_missing: {len(missing_required)}")
    print(f"forbidden_package_files: {len(forbidden)}")
    print(f"manifest_errors: {len(manifest_errors)}")

    for path in missing_required:
        print(f"missing required root file: {path}")
    for path in forbidden[:50]:
        print(f"forbidden package file: {path}")
    for error in manifest_errors:
        print(f"manifest error: {error}")

    return 1 if missing_required or forbidden or manifest_errors else 0


if __name__ == "__main__":
    sys.exit(main())
