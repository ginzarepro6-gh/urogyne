#!/usr/bin/env python3
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEPLOY_DIR = ROOT / "_deploy" / "urogyne-static"
ARCHIVE = ROOT / "_deploy" / "urogyne-static.zip"
OUTPUT = ROOT / "_deploy" / "SHA256SUMS"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    if not DEPLOY_DIR.exists():
        raise SystemExit("package directory missing: run scripts/package_static_site.py first")
    if not ARCHIVE.exists():
        raise SystemExit("archive missing: run scripts/archive_deploy_package.py first")

    lines: list[str] = []
    for path in sorted(DEPLOY_DIR.rglob("*")):
        if path.is_file():
            rel = path.relative_to(ROOT).as_posix()
            lines.append(f"{sha256(path)}  {rel}\n")

    lines.append(f"{sha256(ARCHIVE)}  {ARCHIVE.relative_to(ROOT).as_posix()}\n")
    OUTPUT.write_text("".join(lines), encoding="utf-8")

    print(f"checksums: {OUTPUT.relative_to(ROOT)}")
    print(f"checksum_entries: {len(lines)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
