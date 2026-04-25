#!/usr/bin/env python3
from __future__ import annotations

import html
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCREENSHOTS = ROOT / "screenshots"
OUTPUT = SCREENSHOTS / "package-preupload-review.html"

PAGES = [
    ("top", "/"),
    ("item", "/item/"),
    ("femicushion", "/femicushion/"),
    ("option", "/option/"),
    ("contact", "/contact/"),
    ("lp_femicushion", "/lp_femicushion/"),
    ("lp_xhold", "/lp_xhold/"),
]

VIEWPORTS = ["1280", "375"]


def png_dimensions(path: Path) -> tuple[int, int] | None:
    try:
        with path.open("rb") as file:
            header = file.read(24)
    except OSError:
        return None
    if len(header) < 24 or not header.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    return struct.unpack(">II", header[16:24])


def screenshot_name(slug: str, viewport: str) -> str:
    return f"urogyne-{slug}-package-{viewport}-preupload.png"


def build_html(rows: list[dict[str, object]]) -> str:
    cards = []
    for row in rows:
        cells = []
        for viewport in VIEWPORTS:
            item = row["screenshots"][viewport]  # type: ignore[index]
            if item["ok"]:  # type: ignore[index]
                cells.append(
                    f"""
                    <td>
                      <a href="{html.escape(item['filename'])}"><img src="{html.escape(item['filename'])}" alt="{html.escape(row['path'])} {viewport}px"></a>
                      <p>{viewport}px / {item['width']} x {item['height']}</p>
                    </td>
                    """
                )
            else:
                cells.append(f"<td class=\"missing\">missing or invalid: {html.escape(item['filename'])}</td>")
        cards.append(
            f"""
            <section class="page-card">
              <h2>{html.escape(row['path'])}</h2>
              <table>
                <thead><tr><th>Desktop 1280px</th><th>Mobile 375px</th></tr></thead>
                <tbody><tr>{''.join(cells)}</tr></tbody>
              </table>
            </section>
            """
        )

    return f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>urogyne.jp package pre-upload screenshot review</title>
  <style>
    body {{
      margin: 0;
      background: #f7f1ef;
      color: #322;
      font-family: "Hiragino Mincho ProN", "Yu Mincho", serif;
    }}
    header {{
      padding: 32px;
      background: #fff;
      border-bottom: 1px solid #ead8d4;
    }}
    h1 {{
      margin: 0 0 8px;
      font-size: 28px;
    }}
    main {{
      padding: 24px;
    }}
    .page-card {{
      margin: 0 0 28px;
      padding: 20px;
      background: #fff;
      border-radius: 12px;
      box-shadow: 0 8px 24px rgba(100, 50, 45, 0.08);
    }}
    h2 {{
      margin: 0 0 16px;
      color: #9d4f58;
      font-size: 20px;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      table-layout: fixed;
    }}
    th {{
      padding: 8px;
      text-align: left;
      color: #6c4a47;
      border-bottom: 1px solid #ead8d4;
    }}
    td {{
      padding: 12px 8px;
      vertical-align: top;
    }}
    img {{
      display: block;
      width: 100%;
      max-height: 760px;
      object-fit: contain;
      object-position: top;
      border: 1px solid #ead8d4;
      background: #fafafa;
    }}
    p {{
      margin: 8px 0 0;
      font-size: 13px;
      color: #7c6763;
    }}
    .missing {{
      color: #a00;
      background: #fff0f0;
    }}
  </style>
</head>
<body>
  <header>
    <h1>urogyne.jp package pre-upload screenshot review</h1>
    <p>Generated from <code>_deploy/urogyne-static/</code> screenshots. These files are for visual QA and are not included in the upload package.</p>
  </header>
  <main>
    {''.join(cards)}
  </main>
</body>
</html>
"""


def main() -> int:
    SCREENSHOTS.mkdir(exist_ok=True)
    rows = []
    failures = []
    checked = 0
    for slug, page_path in PAGES:
        row = {"path": page_path, "screenshots": {}}
        for viewport in VIEWPORTS:
            filename = screenshot_name(slug, viewport)
            path = SCREENSHOTS / filename
            dimensions = png_dimensions(path)
            checked += 1
            if dimensions:
                width, height = dimensions
                row["screenshots"][viewport] = {
                    "ok": True,
                    "filename": filename,
                    "width": width,
                    "height": height,
                }
            else:
                failures.append(filename)
                row["screenshots"][viewport] = {
                    "ok": False,
                    "filename": filename,
                    "width": 0,
                    "height": 0,
                }
        rows.append(row)

    OUTPUT.write_text(build_html(rows), encoding="utf-8")
    print(f"package_screenshot_files_checked: {checked}")
    print(f"package_screenshot_invalid_or_missing: {len(failures)}")
    print(f"package_screenshot_review: {OUTPUT.relative_to(ROOT)}")
    for failure in failures:
        print(f"failure: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
