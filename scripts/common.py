"""翻译流水线的公共函数：读取配置、解析 URL、解析 Cron、读写翻译记录。"""
from __future__ import annotations

import calendar
import json
import os
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
PROJECTS_FILE = ROOT / "projects.json"
LOG_FILE = ROOT / "translation-log.json"
SOURCES_DIR = ROOT / "sources"

# https://github.com/{owner}/{repo}/blob/{ref}/{path}   （ref 按单段处理，如 main、master）
_BLOB_RE = re.compile(r"^https://github\.com/([^/]+)/([^/]+)/blob/([^/]+)/(.+)$")


@dataclass(frozen=True)
class Project:
    url: str
    cron: str
    raw_url: str
    key: str        # 例如 veggiemonk_awesome-docker_README
    filename: str   # 例如 veggiemonk_awesome-docker_README.md
    owner: str      # 原仓库所有者
    repo: str       # 原仓库名
    ref: str        # 分支（单段，如 main、master）
    path: str       # 文件在原仓库中的路径，如 docs/README.md

    @property
    def source_path(self) -> str:
        """相对仓库根目录的原文件路径，传给翻译 Action 的 files 参数。"""
        return f"sources/{self.filename}"


def parse_cron(expr: str) -> tuple[int, int, int]:
    """只支持“每月固定某日某时”的写法：分 时 日 * *"""
    fields = expr.split()
    if len(fields) != 5 or fields[3] != "*" or fields[4] != "*":
        raise ValueError(f"Cron 只支持 '分 时 日 * *' 格式：{expr!r}")
    try:
        minute, hour, day = int(fields[0]), int(fields[1]), int(fields[2])
    except ValueError as exc:
        raise ValueError(f"Cron 的 分/时/日 必须是具体数字：{expr!r}") from exc
    if not (0 <= minute <= 59 and 0 <= hour <= 23 and 1 <= day <= 31):
        raise ValueError(f"Cron 数值超出范围：{expr!r}")
    return minute, hour, day


def parse_project(item: dict) -> Project:
    url = item["url"].strip()
    cron = item["cron"].strip()
    parse_cron(cron)  # 提前校验

    clean = url.split("#", 1)[0].split("?", 1)[0]
    match = _BLOB_RE.match(clean)
    if not match:
        raise ValueError(f"不是有效的 GitHub 文件 URL（需要 /blob/分支/路径）：{url}")
    owner, repo, ref, path = match.groups()

    name = Path(path).name
    stem, suffix = Path(name).stem, Path(name).suffix
    key = f"{owner}_{repo}_{stem}"
    return Project(
        url=url,
        cron=cron,
        raw_url=f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{path}",
        key=key,
        filename=f"{key}{suffix}",
        owner=owner,
        repo=repo,
        ref=ref,
        path=path,
    )


def load_config() -> tuple[ZoneInfo, list[Project]]:
    cfg = json.loads(PROJECTS_FILE.read_text(encoding="utf-8"))
    tz = ZoneInfo(cfg.get("timezone", "UTC"))
    projects = [parse_project(item) for item in cfg.get("projects", [])]
    keys = [p.key for p in projects]
    if len(keys) != len(set(keys)):
        raise ValueError("projects.json 中存在重复的项目（生成的文件名相同）")
    return tz, projects


def due_time(cron: str, now: datetime, tz: ZoneInfo) -> datetime:
    """本月的翻译到期时间。日期超过当月天数时取当月最后一天。"""
    minute, hour, day = parse_cron(cron)
    last_day = calendar.monthrange(now.year, now.month)[1]
    return datetime(now.year, now.month, min(day, last_day), hour, minute, tzinfo=tz)


def load_log() -> dict:
    if not LOG_FILE.exists():
        return {}
    text = LOG_FILE.read_text(encoding="utf-8").strip()
    return json.loads(text) if text else {}


def save_log(log: dict) -> None:
    LOG_FILE.write_text(
        json.dumps(log, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def set_output(name: str, value: str) -> None:
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(f"{name}={value}\n")
    else:
        print(f"[output] {name}={value}")


def truthy(value: str | None) -> bool:
    return str(value or "").strip().lower() in {"1", "true", "yes", "y"}
