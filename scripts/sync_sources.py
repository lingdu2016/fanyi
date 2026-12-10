"""只负责同步：读取 projects.json，下载原文件到 sources/，有变化才写入。不调用模型。
sources/ 里保存的是官方原文，逐字一致，不做任何改写（改写会让翻译缓存失效、触发不必要的重翻）。
相对链接/图片的绝对化，在翻译完成后由 fix_translation.py 对译文处理。
"""
from __future__ import annotations

import argparse
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

from common import SOURCES_DIR, load_config
from mdfix import broken_anchor_links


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
    parser.add_argument(
        "--missing-only",
        action="store_true",
        help="只下载 sources/ 里还没有原文件的项目（用于 projects.json 被修改后的自动同步，不更新已有项目）",
    )
    args = parser.parse_args()

    # 在 GitHub Actions 里按触发方式自动选择模式（本地运行没有这个变量，等同于手动全量同步）：
    #   schedule → 仅 1 日执行；push（projects.json 被修改）→ 只补下载缺少的；其他（手动）→ 全量
    event = os.environ.get("GITHUB_EVENT_NAME", "")
    args.only_on_first_day = args.only_on_first_day or event == "schedule"
    args.missing_only = args.missing_only or event == "push"

    tz, projects = load_config()
    now = datetime.now(tz)
    if args.only_on_first_day and now.day != 1:
        print(f"当前 {now:%Y-%m-%d %H:%M}（{tz.key}）不是 1 日，跳过同步。")
        return 0

    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    changed, unchanged, failed = [], [], []

    for p in projects:
        target = SOURCES_DIR / p.filename
        if args.missing_only and target.exists():
            print(f"[已存在，跳过] {p.filename}")
            unchanged.append(p.key)
            continue
        try:
            data = fetch(p.raw_url)
        except RuntimeError as exc:
            print(f"[失败] {p.key}: {exc}")
            failed.append(p.key)
            continue

        # 只做检查、不改内容：原文自身失效的页内链接，提前提示，免得误以为是翻译造成的
        try:
            broken = broken_anchor_links(data.decode("utf-8"))
        except UnicodeDecodeError:
            broken = []
        if broken:
            warn(f"{p.key}：原文自身有 {len(broken)} 个页内链接找不到目标（官方原文就已失效）：{'、'.join(broken[:8])}")

        if target.exists() and target.read_bytes() == data:
            print(f"[未变化] {p.filename}")
            unchanged.append(p.key)
            continue
        target.write_bytes(data)
        print(f"[已更新] {p.filename}（{len(data)} 字节）")
        changed.append(p.key)

    print(f"\n更新 {len(changed)}，未变化 {len(unchanged)}，失败 {len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
