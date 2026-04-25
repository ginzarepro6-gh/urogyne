#!/usr/bin/env python3
from __future__ import annotations

import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_DIR = ROOT / "_deploy" / "urogyne-static"
ARCHIVE_BASE = ROOT / "_deploy" / "urogyne-static"
ARCHIVE_PATH = ARCHIVE_BASE.with_suffix(".zip")
REQUIRED_FILES = [
    "index.html",
    "sitemap.xml",
    "robots.txt",
    "llms.txt",
    "_redirects",
    ".htaccess",
    "nginx-redirects.conf",
    "deployment-manifest.json",
]


def main() -> int:
    if not PACKAGE_DIR.exists():
        raise SystemExit("package directory missing: run scripts/package_static_site.py first")

    if ARCHIVE_PATH.exists():
        ARCHIVE_PATH.unlink()

    archive = shutil.make_archive(str(ARCHIVE_BASE), "zip", root_dir=PACKAGE_DIR)
    archive_path = Path(archive)

    with zipfile.ZipFile(archive_path) as zf:
        names = set(zf.namelist())
        missing = [name for name in REQUIRED_FILES if name not in names]
        html_pages = sum(1 for name in names if name.endswith("index.html"))
        if missing:
            raise SystemExit(f"archive missing required files: {missing}")

    size_mb = archive_path.stat().st_size / 1024 / 1024
    print(f"archive: {archive_path.relative_to(ROOT)}")
    print(f"archive_size_mb: {size_mb:.1f}")
    print(f"archive_entries: {len(names)}")
    print(f"archive_html_pages: {html_pages}")
    print("archive_required_files_missing: 0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
