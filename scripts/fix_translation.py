"""翻译完成后、提交之前运行（sources/ 保持官方原样，所有改动都只作用于译文）：
  1. 按原文标题的 GitHub 锚点，给译文标题补上英文 <a id>，让目录和“返回顶部”链接继续有效；
  2. 把译文里的相对链接/图片改写成原仓库的绝对地址，否则译文放在 translations/ 下会指向不存在的位置；
  3. 做结构审计和目录链接审计（只警告，不让工作流失败）。
对整篇文档一次性处理，不受翻译分块影响，且可重复运行（已有锚点不会重复添加）。
环境变量：KEYS（逗号分隔）、TRANSLATIONS_DIR、TARGET_LANG。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

from common import ROOT, SOURCES_DIR, load_config
from mdfix import RepoRef, audit, inject_anchors, rewrite_relative_links


def main() -> int:
    keys = [k for k in os.environ.get("KEYS", "").split(",") if k]
    out_dir = os.environ.get("TRANSLATIONS_DIR", "translations")
    lang = os.environ.get("TARGET_LANG", "zh").lower()
    _, projects = load_config()
    by_key = {p.key: p for p in projects}

    summary: list[str] = []
    for key in keys:
        name = Path(by_key[key].filename)
        src_path = SOURCES_DIR / by_key[key].filename
        out_path = ROOT / out_dir / f"{name.stem}.{lang}{name.suffix}"
        if not out_path.exists() or not src_path.exists():
            print(f"[跳过] {key}：译文或原文不存在")
            continue

        source = src_path.read_bytes().decode("utf-8")
        translated = out_path.read_bytes().decode("utf-8")

        fixed, info = inject_anchors(source, translated)
        if info["skipped_reason"]:
            print(f"::warning::{key}：未补锚点，{info['skipped_reason']}")
        print(f"[锚点] {key}：标题 {info['headings']} 个，新增锚点 {info['added']} 个")

        # 相对链接/图片 -> 原仓库绝对地址。翻译不改动链接地址，所以这里的改写和对原文的改写结果一致
        repo = RepoRef(by_key[key].owner, by_key[key].repo, by_key[key].ref, by_key[key].path)
        fixed2, stats = rewrite_relative_links(fixed, repo)
        if stats.unresolved:
            print(f"::warning::{key}：{len(stats.unresolved)} 个相对链接超出仓库根目录，未改写：{'、'.join(stats.unresolved[:5])}")
        if fixed2 != fixed:
            fixed = fixed2
        print(f"[链接] {key}：改写相对链接 {stats.rewritten} 处")
        if fixed != translated:
            out_path.write_bytes(fixed.encode("utf-8"))

        # 审计时，把原文也按同样规则绝对化后再比较，这样网址集合才可比
        expected_source, _ = rewrite_relative_links(source, repo)
        warnings = audit(expected_source, fixed)
        for w in warnings:
            print(f"::warning::{key}：{w}")
        if not warnings:
            print(f"[审计] {key}：未发现问题")

        summary.append(f"### {key}\n- 标题 {info['headings']} 个，新增锚点 {info['added']} 个，改写相对链接 {stats.rewritten} 处"
                       + (f"\n- ⚠️ 未补锚点：{info['skipped_reason']}" if info["skipped_reason"] else "")
                       + "".join(f"\n- ⚠️ {w}" for w in warnings)
                       + ("" if warnings else "\n- 审计未发现问题"))

    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path and summary:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write("## 译文后处理\n\n" + "\n\n".join(summary) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
