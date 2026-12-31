#!/usr/bin/env python3
"""把 motionsites_all_prompts.csv 压缩并内嵌进 motionsites_prompts_gallery.html。

更新 CSV 后运行本脚本，生成的 HTML 就是独立单文件：
直接双击（file://）或单独发给别人都能打开，不依赖本地 HTTP 服务。
"""
import base64
import gzip
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "motionsites_all_prompts.csv"
HTML_PATH = ROOT / "motionsites_prompts_gallery.html"

EMBED_PATTERN = re.compile(
    r'(<script id="embedded-data" type="application/octet-stream">)(.*?)(</script>)',
    re.S,
)


def main() -> None:
    raw = CSV_PATH.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
    compressed = gzip.compress(raw, compresslevel=9)
    b64 = base64.b64encode(compressed).decode("ascii")

    html = HTML_PATH.read_text(encoding="utf-8")
    new_html, count = EMBED_PATTERN.subn(
        lambda m: m.group(1) + b64 + m.group(3), html, count=1
    )
    if count != 1:
        raise SystemExit("未找到 <script id=\"embedded-data\"> 占位，未修改 HTML")

    HTML_PATH.write_text(new_html, encoding="utf-8")
    print(
        f"已内嵌 {CSV_PATH.name}：{len(raw):,} 字节 → 压缩 {len(compressed):,} 字节，"
        f"HTML 共 {len(new_html.encode('utf-8')):,} 字节"
    )


if __name__ == "__main__":
    main()
