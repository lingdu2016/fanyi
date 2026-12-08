"""只负责同步：读取 projects.json，下载原文件到 sources/，有变化才写入。不调用模型。
下载后会把相对链接/图片改写成原仓库的绝对地址，这样原文放进本仓库后图片和链接仍然有效。
"""
from __future__ import annotations

import argparse
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

from common import SOURCES_DIR, load_config
from mdfix import RepoRef, broken_anchor_links, rewrite_relative_links


def fetch(url: str, retries: int = 3) -> bytes:
    last: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "translation-sync"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read()
        except (urllib.error.URLError, TimeoutError) as exc:
            last = exc
            time.sleep(3 * attempt)
    raise RuntimeError(f"下载失败：{url}（{last}）")


def warn(message: str) -> None:
    print(f"::warning::{message}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--only-on-first-day",
        action="store_true",
        help="仅当 projects.json 时区的当天为 1 日时才执行（用于定时触发）",
    )
    args = parser.parse_args()

    tz, projects = load_config()
    now = datetime.now(tz)
    if args.only_on_first_day and now.day != 1:
        print(f"当前 {now:%Y-%m-%d %H:%M}（{tz.key}）不是 1 日，跳过同步。")
        return 0

    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    changed, unchanged, failed = [], [], []

    for p in projects:
        target = SOURCES_DIR / p.filename
        try:
            data = fetch(p.raw_url)
        except RuntimeError as exc:
            print(f"[失败] {p.key}: {exc}")
            failed.append(p.key)
            continue

        rewritten = 0
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            warn(f"{p.key}：不是 UTF-8 编码，跳过链接改写，按原样保存")
        else:
            text, stats = rewrite_relative_links(text, RepoRef(p.owner, p.repo, p.ref, p.path))
            rewritten = stats.rewritten
            data = text.encode("utf-8")
            if stats.unresolved:
                warn(f"{p.key}：{len(stats.unresolved)} 个相对链接超出仓库根目录，未改写：{'、'.join(stats.unresolved[:5])}")
            broken = broken_anchor_links(text)
            if broken:
                warn(f"{p.key}：原文自身有 {len(broken)} 个页内链接找不到目标（官方原文就已失效）：{'、'.join(broken[:8])}")

        if target.exists() and target.read_bytes() == data:
            print(f"[未变化] {p.filename}")
            unchanged.append(p.key)
            continue
        target.write_bytes(data)
        print(f"[已更新] {p.filename}（{len(data)} 字节，改写相对链接 {rewritten} 处）")
        changed.append(p.key)

    print(f"\n更新 {len(changed)}，未变化 {len(unchanged)}，失败 {len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
