#!/usr/bin/env python3
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

STEPS = [
    ("generate deployment files", ["python3", "scripts/generate_deployment_files.py"], False),
    ("verify static site", ["python3", "scripts/verify_static_site.py"], False),
    ("audit static widget policy", ["python3", "scripts/audit_static_widget_policy.py"], False),
    ("audit form policy", ["python3", "scripts/audit_form_policy.py"], False),
    ("smoke HTTP server", ["python3", "scripts/smoke_http_server.py"], False),
    ("audit internal HTTP targets", ["python3", "scripts/audit_internal_http_targets.py"], False),
    ("build upload package", ["python3", "scripts/package_static_site.py"], False),
    ("audit upload package", ["python3", "scripts/audit_upload_package.py"], False),
    ("audit production domain", ["python3", "scripts/audit_production_domain.py"], False),
    ("audit same-domain references", ["python3", "scripts/audit_same_domain_references.py"], False),
    ("smoke upload package", ["python3", "scripts/smoke_upload_package.py"], False),
    ("create upload archive", ["python3", "scripts/archive_deploy_package.py"], False),
    ("audit upload archive", ["python3", "scripts/audit_upload_archive.py"], False),
    ("audit Apache .htaccess", ["python3", "scripts/audit_apache_htaccess.py"], False),
    ("audit redirect fallbacks", ["python3", "scripts/audit_redirect_fallbacks.py"], False),
    ("generate checksums", ["python3", "scripts/generate_checksums.py"], False),
    ("verify checksums", ["shasum", "-a", "256", "-c", "_deploy/SHA256SUMS"], True),
]


def run_step(label: str, command: list[str], quiet: bool) -> None:
    print(f"\n==> {label}")
    kwargs = {"cwd": ROOT, "text": True}
    if quiet:
        kwargs.update({"stdout": subprocess.PIPE, "stderr": subprocess.STDOUT})
    result = subprocess.run(command, **kwargs)
    if result.returncode != 0:
        if quiet and result.stdout:
            print(result.stdout)
        raise SystemExit(result.returncode)
    if quiet:
        print("OK")


def main() -> int:
    for label, command, quiet in STEPS:
        run_step(label, command, quiet)

    package = ROOT / "_deploy" / "urogyne-static"
    archive = ROOT / "_deploy" / "urogyne-static.zip"
    checksums = ROOT / "_deploy" / "SHA256SUMS"

    print("\n==> release summary")
    print(f"package: {package.relative_to(ROOT)}")
    print(f"package_files: {sum(1 for p in package.rglob('*') if p.is_file())}")
    print(f"package_html_pages: {sum(1 for p in package.rglob('index.html'))}")
    print(f"archive: {archive.relative_to(ROOT)}")
    print(f"archive_size_mb: {archive.stat().st_size / 1024 / 1024:.1f}")
    print(f"checksums: {checksums.relative_to(ROOT)}")
    print(f"checksum_entries: {sum(1 for _ in checksums.open())}")
    print("release_check: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
