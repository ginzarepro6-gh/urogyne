#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "_deploy" / "urogyne-static.zip"

REQUIRED_ROOT_FILES = {
    ".htaccess",
    "_redirects",
    "404.html",
    "deployment-manifest.json",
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


def main() -> int:
    if not ARCHIVE.exists():
        raise SystemExit("archive missing: run scripts/archive_deploy_package.py first")

    with zipfile.ZipFile(ARCHIVE) as zf:
        file_infos = [info for info in zf.infolist() if not info.is_dir()]
        names = [info.filename for info in file_infos]
        name_set = set(names)

        missing_required = sorted(REQUIRED_ROOT_FILES - name_set)
        forbidden = sorted(
            name
            for name in names
            if (Path(name).parts and Path(name).parts[0] in FORBIDDEN_PARTS)
            or Path(name).suffix in FORBIDDEN_SUFFIXES
        )

        manifest_errors: list[str] = []
        if "deployment-manifest.json" not in name_set:
            manifest_errors.append("deployment-manifest.json is missing")
        else:
            manifest_payload = json.loads(zf.read("deployment-manifest.json").decode("utf-8"))
            manifest_files = manifest_payload.get("files")
            manifest_html_pages = manifest_payload.get("html_pages")
            runtime_files_without_manifest = len(file_infos) - 1
            html_pages = sum(1 for name in names if name == "index.html" or name.endswith("/index.html"))
            if manifest_files != runtime_files_without_manifest:
                manifest_errors.append(f"manifest files={manifest_files}; expected {runtime_files_without_manifest}")
            if manifest_html_pages != html_pages:
                manifest_errors.append(f"manifest html_pages={manifest_html_pages}; expected {html_pages}")

    print(f"archive: {ARCHIVE.relative_to(ROOT)}")
    print(f"archive_file_entries: {len(file_infos)}")
    print(f"archive_html_pages: {sum(1 for name in names if name == 'index.html' or name.endswith('/index.html'))}")
    print(f"archive_required_files_missing: {len(missing_required)}")
    print(f"forbidden_archive_files: {len(forbidden)}")
    print(f"archive_manifest_errors: {len(manifest_errors)}")

    for path in missing_required:
        print(f"missing required archive file: {path}")
    for path in forbidden[:50]:
        print(f"forbidden archive file: {path}")
    for error in manifest_errors:
        print(f"archive manifest error: {error}")

    return 1 if missing_required or forbidden or manifest_errors else 0


if __name__ == "__main__":
    sys.exit(main())
