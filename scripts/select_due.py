"""判断今天要翻译哪些项目。
条件：本月到期时间已过，且 translation-log.json 显示本月还没翻译成功。
环境变量：FORCE=true 忽略日期和记录；ONLY=key1,key2 只处理指定项目。
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime

from common import SOURCES_DIR, due_time, load_config, load_log, set_output, truthy


def main() -> int:
    tz, projects = load_config()
    now = datetime.now(tz)
    month = now.strftime("%Y-%m")
    log = load_log()
    force = truthy(os.environ.get("FORCE"))
    only = {s.strip() for s in os.environ.get("ONLY", "").split(",") if s.strip()}

    print(f"当前时间 {now:%Y-%m-%d %H:%M}（{tz.key}），本月 {month}，强制={force}\n")

    due = []
    for p in projects:
        if only and p.key not in only:
            continue
        if not (SOURCES_DIR / p.filename).exists():
            print(f"[跳过] {p.key}：sources/ 中没有原文件，请先运行 Sync Sources")
            continue

        due_at = due_time(p.cron, now, tz)
        done = log.get(p.key) == month

        if force:
            print(f"[翻译] {p.key}（强制）")
            due.append(p)
        elif now < due_at:
            print(f"[未到期] {p.key}：本月到期时间 {due_at:%m-%d %H:%M}")
        elif done:
            print(f"[已完成] {p.key}：本月已翻译")
        else:
            print(f"[翻译] {p.key}：已过到期时间 {due_at:%m-%d %H:%M}，本月未翻译")
            due.append(p)

    # 每个到期项目对应 matrix 的一项，translate.yml 会逐个项目单独调用翻译 Action
    matrix = {"include": [{"key": p.key, "file": p.source_path} for p in due]}
    set_output("has_due", "true" if due else "false")
    set_output("matrix", json.dumps(matrix, separators=(",", ":")))
    set_output("month", month)
    return 0


if __name__ == "__main__":
    sys.exit(main())
