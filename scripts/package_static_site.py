#!/usr/bin/env python3
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "public"
EXCLUDED_FILES = {
    ".DS_Store",
    ".gitignore",
    "deployment-manifest.json",
}


def runtime_files() -> list[Path]:
    if not OUTPUT.exists():
        raise SystemExit("public directory missing")
    return sorted(
        path.relative_to(OUTPUT)
        for path in OUTPUT.rglob("*")
        if path.is_file() and path.name not in EXCLUDED_FILES
    )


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
    copied = runtime_files()
    write_manifest(copied)
    print(f"output: {OUTPUT.relative_to(ROOT)}")
    print(f"files_copied: {len(copied)}")
    print(f"html_pages: {sum(1 for path in copied if path.name == 'index.html')}")
    print("manifest: public/deployment-manifest.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
