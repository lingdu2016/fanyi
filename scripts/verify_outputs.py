"""翻译 Action 跑完后，确认译文确实出现在预期位置，再允许记录“本月已完成”。
环境变量：KEYS（逗号分隔）、TRANSLATIONS_DIR、TARGET_LANG。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

from common import ROOT, load_config


def main() -> int:
    keys = [k for k in os.environ.get("KEYS", "").split(",") if k]
    out_dir = os.environ.get("TRANSLATIONS_DIR", "translations")
    lang = os.environ.get("TARGET_LANG", "zh-CN")
    _, projects = load_config()
    by_key = {p.key: p for p in projects}

    missing = []
    for key in keys:
        name = Path(by_key[key].filename)
        expected = ROOT / out_dir / f"{name.stem}.{lang}{name.suffix}"
        if expected.exists() and expected.stat().st_size > 0:
            print(f"[OK] {expected.relative_to(ROOT)}")
        else:
            print(f"[缺失] 预期译文不存在或为空：{expected.relative_to(ROOT)}")
            missing.append(key)

    if missing:
        print("\n仓库中实际存在的译文类文件：")
        for path in sorted(ROOT.rglob(f"*.{lang}*")):
            if ".git" in path.parts:
                continue
            print("  -", path.relative_to(ROOT))
        print("\n请对照上面的实际路径，调整 translate.yml 中的 filename_template / translations_dir。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
