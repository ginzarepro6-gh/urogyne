#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from html import escape
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
IGNORED_DIRS = {"screenshots", ".git", ".playwright-mcp", "_deploy",
    "RELOCATION", "dist", "drafts"}

YOUTUBE_IFRAME_RE = re.compile(
    r"<iframe\b(?P<attrs>[^>]*?\bsrc=(?P<quote>['\"])(?P<src>https?://(?:www\.)?youtube\.com/embed/[^'\"]+)(?P=quote)[^>]*)>\s*</iframe>",
    re.IGNORECASE | re.DOTALL,
)
TWITTER_SCRIPT_RE = re.compile(
    r"<script\b[^>]*\bsrc=(['\"])(?:https?:)?//platform\.twitter\.com/widgets\.js\1[^>]*>\s*</script>",
    re.IGNORECASE,
)
TWITTER_DEFER_LINE_RE = re.compile(
    r"^\s*if\s*\(\s*twitterEmbed\.length\s*!==\s*0\s*\)\s*Defer\.js\((['\"])(?:https?:)?//platform\.twitter\.com/widgets\.js\1,\s*['\"]widgets-js['\"],\s*2000\s*\);\s*$\n?",
    re.IGNORECASE | re.MULTILINE,
)
SPECULATION_RULES_RE = re.compile(
    r"<script\b[^>]*\btype=(?P<quote>['\"])speculationrules(?P=quote)[^>]*>.*?</script>\s*",
    re.IGNORECASE | re.DOTALL,
)
INSTAGRAM_FEED_SCRIPT_RE = re.compile(
    r"<script\b[^>]*\bsrc=(['\"])[^'\"]*/instagram-feed/js/sbi-scripts\.min\.js\1[^>]*>\s*</script>",
    re.IGNORECASE,
)
INSTAGRAM_REMOTE_DATA_ATTR_RE = re.compile(
    r"\sdata-(?:full-res|img-src-set|avatar-url)=(?P<quote>['\"])(?:(?!\1).)*?(?P=quote)",
    re.IGNORECASE | re.DOTALL,
)
INSTAGRAM_PLACEHOLDER_IMG_RE = re.compile(
    r"<img\b(?P<attrs>[^>]*\bsrc=(?P<src_quote>['\"])[^'\"]*/instagram-feed/img/placeholder\.png(?P=src_quote)[^>]*)/?>",
    re.IGNORECASE | re.DOTALL,
)
SBI_AJAX_VAR_RE = re.compile(
    r"^\s*var\s+sbiajaxurl\s*=\s*(?P<quote>['\"])(?:(?!(?P=quote)).)*?(?P=quote);\s*$\n?",
    re.IGNORECASE | re.MULTILINE,
)
SBI_OPTIONS_SCRIPT_RE = re.compile(
    r"<script\b[^>]*\bid=(?P<quote>['\"])sbi_scripts-js-extra(?P=quote)[^>]*>\s*"
    r".*?"
    r"</script>\s*",
    re.IGNORECASE | re.DOTALL,
)
WPAPPNINJA_SPAN_RE = re.compile(
    r"<span\b[^>]*\bclass=(?P<quote>['\"])[^'\"]*\bwpappninja\b[^'\"]*\bwpmobileapp\b[^'\"]*(?P=quote)[^>]*>\s*</span>\s*",
    re.IGNORECASE,
)
WPAPPNINJA_CONFIG_SCRIPT_RE = re.compile(
    r"<script>\s*function\s+wpmobile_read_cookie\b.*?var\s+linkIOS\s*=\s*['\"]https://itunes\.apple\.com/app/id['\"];\s*</script>\s*",
    re.IGNORECASE | re.DOTALL,
)
WPAPPNINJA_STYLE_RE = re.compile(
    r"<style\b[^>]*>\s*#wpappninja_banner\b.*?</style>\s*",
    re.IGNORECASE | re.DOTALL,
)
WPAPPNINJA_BANNER_RE = re.compile(
    r"<div\s+id=(?P<quote>['\"])wpappninja_banner(?P=quote)>.*?</div>\s*"
    r"<script>\s*if\s*\(\s*isAndroid\b.*?</script>\s*",
    re.IGNORECASE | re.DOTALL,
)
WPMOBILE_APP_META_RE = re.compile(
    r"<!--\s*WPMobile\.App\s*-->\s*"
    r"<meta\b[^>]*\bname=(['\"])theme-color\1[^>]*>\s*"
    r"<meta\b[^>]*\bname=(['\"])msapplication-navbutton-color\2[^>]*>\s*"
    r"<meta\b[^>]*\bname=(['\"])apple-mobile-web-app-status-bar-style\3[^>]*>\s*"
    r"<!--\s*/\s*WPMobile\.App\s*-->\s*",
    re.IGNORECASE | re.DOTALL,
)
WPAPPNINJA_FRAMEWORK7_STYLE_RE = re.compile(
    r"<style>\s*@font-face\s*\{.*?font-family:\s*['\"]Framework7 Icons['\"].*?</style>\s*",
    re.IGNORECASE | re.DOTALL,
)


def iter_html_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.html")
        if not any(part in IGNORED_DIRS for part in path.parts)
    )


def youtube_watch_url(embed_src: str) -> str:
    parsed = urlparse(embed_src)
    video_id = parsed.path.rstrip("/").split("/")[-1]
    query = parse_qs(parsed.query)
    playlist = query.get("playlist", [""])[0]
    if not video_id and playlist:
        video_id = playlist
    return f"https://www.youtube.com/watch?v={video_id}" if video_id else embed_src


def iframe_title(attrs: str) -> str:
    match = re.search(r"\btitle=(['\"])(?P<title>.*?)\1", attrs, flags=re.IGNORECASE | re.DOTALL)
    return match.group("title").strip() if match else "YouTube video"


def static_youtube_link(match: re.Match[str]) -> str:
    src = match.group("src")
    title = iframe_title(match.group("attrs"))
    url = youtube_watch_url(src)
    label = escape(title if title and title != "YouTube video player" else "YouTubeで動画を見る", quote=True)
    href = escape(url, quote=True)
    return (
        f'<a class="static-youtube-link" href="{href}" target="_blank" rel="noopener nofollow" '
        'style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;'
        'box-sizing:border-box;padding:1.5em;text-align:center;background:#1f1f1f;color:#fff;'
        'text-decoration:none;font-weight:700;line-height:1.6;">'
        f'<span>{label}<br><small style="font-weight:400;">外部サイトで動画を開く</small></span></a>'
    )


def static_instagram_card(match: re.Match[str]) -> str:
    attrs = match.group("attrs")
    alt_match = re.search(r"\balt=(?P<quote>['\"])(?P<alt>.*?)(?P=quote)", attrs, flags=re.IGNORECASE | re.DOTALL)
    alt = re.sub(r"\s+", " ", alt_match.group("alt")).strip() if alt_match else ""
    title_attr = f' title="{escape(alt[:120], quote=True)}"' if alt else ""
    return (
        f'<span class="static-instagram-card" aria-label="Instagramで投稿を見る"{title_attr} '
        'style="display:flex;align-items:center;justify-content:center;width:100%;aspect-ratio:1/1;'
        'box-sizing:border-box;padding:14px;text-align:center;background:#f6f1f1;color:#7a4b59;'
        'border:1px solid #ead9dd;font-size:13px;font-weight:700;line-height:1.5;">'
        "Instagramで投稿を見る</span>"
    )


def transform_html(text: str) -> tuple[str, dict[str, int]]:
    counts = {
        "youtube_iframes": 0,
        "twitter_scripts": 0,
        "twitter_defer_lines": 0,
        "speculation_rules": 0,
        "instagram_feed_scripts": 0,
        "instagram_remote_data_attrs": 0,
        "instagram_placeholder_images": 0,
        "instagram_ajax_vars": 0,
        "instagram_options_scripts": 0,
        "wpappninja_spans": 0,
        "wpappninja_config_scripts": 0,
        "wpappninja_styles": 0,
        "wpappninja_banners": 0,
        "wpmobile_app_meta": 0,
        "wpappninja_framework7_styles": 0,
    }

    text, counts["youtube_iframes"] = YOUTUBE_IFRAME_RE.subn(static_youtube_link, text)
    text, counts["twitter_scripts"] = TWITTER_SCRIPT_RE.subn("", text)
    text, counts["twitter_defer_lines"] = TWITTER_DEFER_LINE_RE.subn("", text)
    text, counts["speculation_rules"] = SPECULATION_RULES_RE.subn("", text)
    text, counts["instagram_feed_scripts"] = INSTAGRAM_FEED_SCRIPT_RE.subn("", text)
    text, counts["instagram_remote_data_attrs"] = INSTAGRAM_REMOTE_DATA_ATTR_RE.subn("", text)
    text, counts["instagram_placeholder_images"] = INSTAGRAM_PLACEHOLDER_IMG_RE.subn(static_instagram_card, text)
    text, counts["instagram_ajax_vars"] = SBI_AJAX_VAR_RE.subn("", text)
    text, counts["instagram_options_scripts"] = SBI_OPTIONS_SCRIPT_RE.subn("", text)
    text, counts["wpappninja_spans"] = WPAPPNINJA_SPAN_RE.subn("", text)
    text, counts["wpappninja_config_scripts"] = WPAPPNINJA_CONFIG_SCRIPT_RE.subn("", text)
    text, counts["wpappninja_styles"] = WPAPPNINJA_STYLE_RE.subn("", text)
    text, counts["wpappninja_banners"] = WPAPPNINJA_BANNER_RE.subn("", text)
    text, counts["wpmobile_app_meta"] = WPMOBILE_APP_META_RE.subn("", text)
    text, counts["wpappninja_framework7_styles"] = WPAPPNINJA_FRAMEWORK7_STYLE_RE.subn("", text)
    return text, counts


def main() -> int:
    totals = {
        "files_changed": 0,
        "youtube_iframes": 0,
        "twitter_scripts": 0,
        "twitter_defer_lines": 0,
        "speculation_rules": 0,
        "instagram_feed_scripts": 0,
        "instagram_remote_data_attrs": 0,
        "instagram_placeholder_images": 0,
        "instagram_ajax_vars": 0,
        "instagram_options_scripts": 0,
        "wpappninja_spans": 0,
        "wpappninja_config_scripts": 0,
        "wpappninja_styles": 0,
        "wpappninja_banners": 0,
        "wpmobile_app_meta": 0,
        "wpappninja_framework7_styles": 0,
    }
    for path in iter_html_files():
        original = path.read_text(errors="ignore")
        updated, counts = transform_html(original)
        if updated == original:
            continue
        path.write_text(updated, encoding="utf-8")
        totals["files_changed"] += 1
        for key, value in counts.items():
            totals[key] += value

    for key, value in totals.items():
        print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
