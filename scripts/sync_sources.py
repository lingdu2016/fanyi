"""只负责同步：读取 projects.json，下载原文件到 sources/，有变化才写入。不调用模型。"""
from __future__ import annotations

import argparse
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

from common import SOURCES_DIR, load_config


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
