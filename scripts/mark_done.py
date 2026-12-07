"""翻译成功后，把本月写入 translation-log.json。手动强制运行时不写入。
环境变量：KEYS、MONTH、FORCE。
"""
from __future__ import annotations

import os
import sys

from common import load_log, save_log, truthy


def main() -> int:
    if truthy(os.environ.get("FORCE")):
        print("强制运行，不更新 translation-log.json")
        return 0
    keys = [k for k in os.environ.get("KEYS", "").split(",") if k]
    month = os.environ["MONTH"]
    log = load_log()
    for key in keys:
        log[key] = month
        print(f"记录：{key} → {month}")
    save_log(log)
    return 0


if __name__ == "__main__":
    sys.exit(main())
