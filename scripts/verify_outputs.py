"""翻译 Action 跑完后，确认译文确实出现在预期位置，再允许记录“本月已完成”。
环境变量：KEYS（逗号分隔）、TRANSLATIONS_DIR、TARGET_LANG。
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from common import ROOT, load_config, set_output


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--soft",
        action="store_true",
        help="只检查并写出 missing=true/false，不让步骤失败（用于决定是否补跑一次）",
    )
    args = parser.parse_args()

    keys = [k for k in os.environ.get("KEYS", "").split(",") if k]
    out_dir = os.environ.get("TRANSLATIONS_DIR", "translations")
    lang = os.environ.get("TARGET_LANG", "zh").lower()  # Action 会把语言码转成小写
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

    if args.soft:
        set_output("missing", "true" if missing else "false")
        return 0

    if missing:
        print("\n仓库中实际存在的译文类文件：")
        for path in sorted(ROOT.rglob(f"*.{lang}*")):
            if ".git" in path.parts:
                continue
            print("  -", path.relative_to(ROOT))
        print("\n如果上面没有任何译文文件：看 Translate 步骤日志汇总表里的 validated 列。")
        print("validated=false 表示 AI 裁判判定译文不合格，Action 不会写文件；翻译缓存已提交，重新运行一次即可直接写出译文。")
        print("如果译文出现在了别的位置，请调整 translate.yml 中的 filename_template。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
