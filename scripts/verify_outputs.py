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
    cache_dir = os.environ.get("CACHE_DIR", "translation-cache")
    # 本次运行开始的时间（秒）。译文的修改时间早于它，说明是上一版遗留的旧文件，不算本次写出
    since = float(os.environ.get("SINCE") or 0)
    lang = os.environ.get("TARGET_LANG", "zh").lower()  # Action 会把语言码转成小写
    _, projects = load_config()
    by_key = {p.key: p for p in projects}

    missing = []
    no_cache = []
    for key in keys:
        name = Path(by_key[key].filename)
        expected = ROOT / out_dir / f"{name.stem}.{lang}{name.suffix}"
        exists = expected.exists() and expected.stat().st_size > 0
        if exists and expected.stat().st_mtime >= since:
            print(f"[OK] {expected.relative_to(ROOT)}")
        else:
            if exists:
                print(f"[过期] 译文是上一版遗留的，本次运行没有重新写出：{expected.relative_to(ROOT)}")
            else:
                print(f"[缺失] 预期译文不存在或为空：{expected.relative_to(ROOT)}")
            missing.append(key)
            cache_file = ROOT / cache_dir / key / f"{lang}.json"
            if not cache_file.exists():
                no_cache.append(key)

    if args.soft:
        set_output("missing", "true" if missing else "false")
        return 0

    if missing:
        print("\n仓库中实际存在的译文类文件：")
        for path in sorted(ROOT.rglob(f"*.{lang}*")):
            if ".git" in path.parts:
                continue
            print("  -", path.relative_to(ROOT))
        if no_cache:
            print("\n【没有生成任何翻译缓存】" + "、".join(no_cache))
            print("这说明翻译根本没有开始，通常是模型没连上，而不是校验不合格。")
            print("请打开本任务的 Translate 步骤日志，搜索 'Error connecting to translation model'：")
            print("  - 报错里出现 github:openai/gpt-4o：模型别名没生效，检查三个 Secrets 是否都已创建（OPENAI_API_KEY / OPENAI_API_BASE / OPENAI_MODEL）；")
            print("  - 报错是连接超时、401、404：检查接口地址和密钥是否正确，接口地址是否以 /v1 结尾。")
        else:
            print("\n已有翻译缓存但没有译文：看 Translate 步骤日志汇总表里的 validated 列。")
            print("validated=false 表示 AI 裁判判定译文不合格，Action 不会写文件；缓存已提交，重新运行一次即可直接写出译文。")
        print("如果译文出现在了别的位置，请调整 translate.yml 中的 filename_template。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
