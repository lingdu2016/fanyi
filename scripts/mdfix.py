"""Markdown 的确定性处理（不调用模型、无第三方依赖）：
  1. 把相对链接/图片改写成原仓库的绝对地址（同步原文件时使用）
  2. 按 GitHub 规则计算标题锚点，并给译文标题补上英文锚点（翻译完成后使用）
  3. 对译文做结构审计、目录链接审计（只警告，不阻断）
所有处理都是对整篇文档一次性完成，不受翻译分块影响，大文件也只需毫秒级。
"""
from __future__ import annotations

import html
import posixpath
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from urllib.parse import quote, unquote

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp", ".ico",
              ".avif", ".apng", ".mp4", ".webm", ".mov"}

_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.\-]*:")
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
_ATX = re.compile(r"^( {0,3})(#{1,6})([ \t]+)(.*?)(?:[ \t]+#+)?[ \t]*$")
_COMMENT = re.compile(r"<!--.*?-->", re.S)
_CODE_SPAN = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.S)
_INLINE = re.compile(
    r"\]\(\s*(<[^>\n]*>|(?:[^\s()]|\([^\s()]*\))+)((?:\s+(?:\"[^\"]*\"|'[^']*'))?)\s*\)"
)
_REFDEF = re.compile(r"^( {0,3}\[[^\]\n]+\]:[ \t]*)(<[^>\n]*>|\S+)", re.M)
_HTML_TAG = re.compile(r"<(a|img|source|video|audio)\b([^<>]*)>", re.I)
_ATTR = re.compile(r"(\s)(href|src|poster)(\s*=\s*)([\"'])(.*?)\4", re.I | re.S)
_PH = re.compile("\ue000(\\d+)\ue001")


# ───────────────────────── 代码块 / 标题 ─────────────────────────

def code_mask(lines: list[str]) -> list[bool]:
    """每一行是否处在围栏代码块内（含围栏行本身）。"""
    mask: list[bool] = []
    fence: tuple[str, int] | None = None
    for raw in lines:
        line = raw.rstrip("\r")
        m = _FENCE.match(line)
        if fence is None:
            if m:
                fence = (m.group(1)[0], len(m.group(1)))
                mask.append(True)
            else:
                mask.append(False)
        else:
            mask.append(True)
            stripped = line.strip()
            if m and stripped and set(stripped) <= {fence[0]} and len(stripped) >= fence[1]:
                fence = None
    return mask


def find_headings(text: str) -> tuple[list[str], list[tuple[int, int, str]]]:
    """返回 (按行拆分的文本, [(行号, 级别, 标题文字)])。只识别 ATX 标题（# 开头），跳过代码块。"""
    lines = text.split("\n")
    mask = code_mask(lines)
    heads: list[tuple[int, int, str]] = []
    for i, raw in enumerate(lines):
        if mask[i]:
            continue
        m = _ATX.match(raw.rstrip("\r"))
        if m and m.group(4).strip():
            heads.append((i, len(m.group(2)), m.group(4)))
    return lines, heads


# ───────────────────────── GitHub 锚点规则 ─────────────────────────

def plain_text(s: str) -> str:
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\[([^\]]*)\]\[[^\]]*\]", r"\1", s)
    s = re.sub(r"<[^>]*>", "", s)
    s = re.sub(r"[`*~]", "", s)
    s = re.sub(r"(?<!\w)_+|_+(?!\w)", "", s)
    return html.unescape(s).strip()


def slugify(text: str) -> str:
    out = []
    for ch in plain_text(text).lower():
        if ch == " " or ch == "-":
            out.append("-")
        elif ch == "_" or unicodedata.category(ch)[0] in "LNM":
            out.append(ch)
    return "".join(out)


class Slugger:
    """与 github-slugger 一致的重名处理：foo、foo-1、foo-2 …"""

    def __init__(self) -> None:
        self.occ: dict[str, int] = {}

    def slug(self, text: str) -> str:
        original = slugify(text)
        slug = original
        while slug in self.occ:
            self.occ[original] += 1
            slug = f"{original}-{self.occ[original]}"
        self.occ[slug] = 0
        return slug


def heading_slugs(text: str) -> list[str]:
    _, heads = find_headings(text)
    slugger = Slugger()
    return [slugger.slug(h[2]) for h in heads]


# ───────────────────────── 1. 相对链接改写 ─────────────────────────

@dataclass
class RepoRef:
    owner: str
    repo: str
    ref: str
    path: str  # 文件在仓库中的路径，如 docs/README.md

    @property
    def base_dir(self) -> str:
        return posixpath.dirname(self.path)


@dataclass
class RewriteStats:
    rewritten: int = 0
    unresolved: list[str] = field(default_factory=list)


def _absolutize(target: str, is_image: bool, repo: RepoRef, stats: RewriteStats) -> str | None:
    angle = target.startswith("<") and target.endswith(">")
    t = (target[1:-1] if angle else target).strip()
    if (not t or t.startswith("#") or t.startswith("//") or _SCHEME.match(t)
            or "{{" in t or "${" in t or "$(" in t or "<" in t):
        return None
    m = re.match(r"^([^?#]*)([?#].*)?$", t, re.S)
    path, tail = m.group(1), (m.group(2) or "")
    if not path:
        return None
    trailing = path.endswith("/")
    joined = path.lstrip("/") if path.startswith("/") else posixpath.join(repo.base_dir, path)
    resolved = posixpath.normpath(joined)
    if resolved == ".":
        resolved = ""
    if resolved == ".." or resolved.startswith("../"):
        stats.unresolved.append(t)
        return None
    enc = quote(resolved, safe="/%:@!$&'()*+,;=-._~")
    if is_image:
        url = f"https://raw.githubusercontent.com/{repo.owner}/{repo.repo}/{repo.ref}"
    else:
        kind = "tree" if (trailing or not resolved) else "blob"
        url = f"https://github.com/{repo.owner}/{repo.repo}/{kind}/{repo.ref}"
    if enc:
        url += "/" + enc
    url += tail
    return f"<{url}>" if angle else url


def _is_image_bracket(s: str, close: int) -> bool:
    """s[close] 是 ']'：向前找到配对的 '['，看它前面是不是 '!'。"""
    depth = 0
    i = close - 1
    while i >= 0:
        c = s[i]
        if c == "]":
            depth += 1
        elif c == "[":
            if depth == 0:
                return i > 0 and s[i - 1] == "!"
            depth -= 1
        i -= 1
    return False


def _rewrite_segment(seg: str, repo: RepoRef, stats: RewriteStats) -> str:
    stash: list[str] = []

    def keep(m: re.Match) -> str:
        stash.append(m.group(0))
        return f"\ue000{len(stash) - 1}\ue001"

    s = _COMMENT.sub(keep, seg)
    s = _CODE_SPAN.sub(keep, s)

    def inline(m: re.Match) -> str:
        new = _absolutize(m.group(1), _is_image_bracket(m.string, m.start()), repo, stats)
        if new is None:
            return m.group(0)
        stats.rewritten += 1
        return f"]({new}{m.group(2)})"

    def refdef(m: re.Match) -> str:
        raw = m.group(2)
        inner = (raw[1:-1] if raw.startswith("<") else raw).split("#")[0].split("?")[0]
        is_image = posixpath.splitext(inner)[1].lower() in IMAGE_EXTS
        new = _absolutize(raw, is_image, repo, stats)
        if new is None:
            return m.group(0)
        stats.rewritten += 1
        return f"{m.group(1)}{new}"

    def tag(m: re.Match) -> str:
        name = m.group(1).lower()

        def attr(am: re.Match) -> str:
            new = _absolutize(am.group(5), name != "a", repo, stats)
            if new is None:
                return am.group(0)
            stats.rewritten += 1
            return f"{am.group(1)}{am.group(2)}{am.group(3)}{am.group(4)}{new}{am.group(4)}"

        return "<" + m.group(1) + _ATTR.sub(attr, m.group(2)) + ">"

    s = _INLINE.sub(inline, s)
    s = _REFDEF.sub(refdef, s)
    s = _HTML_TAG.sub(tag, s)

    while _PH.search(s):
        s = _PH.sub(lambda m: stash[int(m.group(1))], s)
    return s


def rewrite_relative_links(text: str, repo: RepoRef) -> tuple[str, RewriteStats]:
    """把相对链接/图片改写成原仓库的绝对地址；代码块、行内代码、注释内不动。"""
    stats = RewriteStats()
    lines = text.split("\n")
    mask = code_mask(lines)
    out: list[str] = []
    buf: list[str] = []

    def flush() -> None:
        if buf:
            out.append(_rewrite_segment("\n".join(buf), repo, stats))
            buf.clear()

    for line, is_code in zip(lines, mask):
        if is_code:
            flush()
            out.append(line)
        else:
            buf.append(line)
    flush()
    return "\n".join(out), stats


# ───────────────────────── 2. 目录/锚点 ─────────────────────────

def _prose(text: str) -> str:
    """去掉围栏代码块、HTML 注释和行内代码后的正文。"""
    lines = text.split("\n")
    mask = code_mask(lines)
    body = "\n".join(l for l, c in zip(lines, mask) if not c)
    return _CODE_SPAN.sub("", _COMMENT.sub("", body))


def available_ids(text: str) -> set[str]:
    ids = set(heading_slugs(text))
    ids.update(re.findall(r"""\b(?:id|name)\s*=\s*["']([^"']+)["']""", _prose(text), re.I))
    return {i.lower() for i in ids}


def anchor_links(text: str) -> list[str]:
    body = _prose(text)
    found = re.findall(r"\]\(\s*<?#([^)\s>]+)", body)
    found += re.findall(r"""href\s*=\s*["']#([^"']+)["']""", body, re.I)
    found += re.findall(r"^ {0,3}\[[^\]\n]+\]:[ \t]*<?#(\S+?)>?\s*$", body, re.M)
    return found


def broken_anchor_links(text: str) -> list[str]:
    ids = available_ids(text)
    return sorted({a for a in anchor_links(text) if unquote(a).lower() not in ids})


def inject_anchors(source: str, translated: str) -> tuple[str, dict]:
    """按标题顺序，把“原文标题的 GitHub 锚点”以 <a id> 形式补进译文标题。
    要求原文与译文的标题数量、级别完全一致，否则不改动并返回原因。"""
    _, s_heads = find_headings(source)
    t_lines, t_heads = find_headings(translated)
    info = {"headings": len(s_heads), "added": 0, "skipped_reason": None}
    if len(s_heads) != len(t_heads):
        info["skipped_reason"] = f"标题数量不一致：原文 {len(s_heads)}，译文 {len(t_heads)}"
        return translated, info
    if [h[1] for h in s_heads] != [h[1] for h in t_heads]:
        info["skipped_reason"] = "标题级别与原文不一致"
        return translated, info

    slugger = Slugger()
    for (idx, _lvl, _txt), (_, _, s_txt) in zip(t_heads, s_heads):
        slug = slugger.slug(s_txt)  # 无论是否写入，都要推进计数，保证重名标题的 -1、-2 正确
        if not slug:
            continue
        raw = t_lines[idx]
        cr = "\r" if raw.endswith("\r") else ""
        body = raw[:-1] if cr else raw
        if f'id="{slug}"' in body:
            continue
        m = _ATX.match(body)
        t_lines[idx] = f'{m.group(1)}{m.group(2)}{m.group(3)}<a id="{slug}"></a>{m.group(4)}{cr}'
        info["added"] += 1
    return "\n".join(t_lines), info


# ───────────────────────── 3. 审计（只警告） ─────────────────────────

def _fence_count(lines: list[str]) -> int:
    mask = code_mask(lines)
    return sum(1 for i, c in enumerate(mask) if c and (i == 0 or not mask[i - 1]))


def _code_lines(text: str) -> Counter:
    lines = text.split("\n")
    mask = code_mask(lines)
    return Counter(l.strip() for l, c in zip(lines, mask) if c and l.strip())


# Markdown（CommonMark）规则：反斜杠 + 任意 ASCII 标点 = 该标点本身，渲染后反斜杠消失。
# Action 用 remark 重新生成译文时会自动加这种转义（如 \( \) \& \: \#），不改变链接的实际地址。
_ESCAPED = re.compile(r"\\([!-/:-@\[-`{-~])")
# 链接/图片的目标地址：<...> 形式，或不含空白、允许一层括号、允许反斜杠转义的形式
_DEST = re.compile(r"\]\(\s*(<(?:\\.|[^>\\\n])*>|(?:\\.|[^\s()\\]|\((?:\\.|[^\s()\\])*\))+)")
_REFDEF_URL = re.compile(r"^( {0,3}\[[^\]\n]+\]:[ \t]*)(<(?:\\.|[^>\\\n])*>|\S+)", re.M)
_ATTR_URL = re.compile(r"""\b(?:href|src|poster)\s*=\s*["']([^"']+)["']""", re.I)
_AUTOLINK = re.compile(r"<(https?://[^>\s]+)>")
# 正文里直接写出的网址：遇到空白、括号引号、中日韩文字或全角标点就结束
_BARE = re.compile(r"https?://[^\s<>\"'\])\u3000-\u303f\uff00-\uffef\u4e00-\u9fff]+")


def unescape_md(s: str) -> str:
    return _ESCAPED.sub(r"\1", s)


def _clean_url(raw: str, bare: bool = False) -> str | None:
    u = raw.strip()
    if u.startswith("<") and u.endswith(">"):
        u = u[1:-1]
    u = html.unescape(unescape_md(u))
    if bare:
        u = u.rstrip(".,;:!?*_~")
    return u if re.match(r"^https?://", u) else None


def _urls(text: str) -> set[str]:
    """抽取正文中的所有网址，并把 Markdown 转义还原后再比较。
    只还原转义字符，不改动路径、参数、协议和锚点；不改动任何文件内容。"""
    body = _prose(text)
    found: set[str] = set()

    def add(raw: str, bare: bool = False) -> None:
        u = _clean_url(raw, bare)
        if u:
            found.add(u)

    def dest(m: re.Match) -> str:
        add(m.group(1))
        return "]("  # 取出后抹掉，免得被“正文网址”规则重复截取

    def refdef(m: re.Match) -> str:
        add(m.group(2))
        return m.group(1)

    def autolink(m: re.Match) -> str:
        add(m.group(1))
        return " "

    body = _DEST.sub(dest, body)
    body = _REFDEF_URL.sub(refdef, body)
    for m in _ATTR_URL.finditer(body):
        add(m.group(1))
    body = _AUTOLINK.sub(autolink, body)
    for m in _BARE.finditer(body):
        add(m.group(0), bare=True)
    return found


def audit(source: str, translated: str) -> list[str]:
    """返回警告列表。不抛异常、不改文件。"""
    msgs: list[str] = []
    sl, tl = source.split("\n"), translated.split("\n")

    sf, tf = _fence_count(sl), _fence_count(tl)
    if sf != tf:
        msgs.append(f"代码块数量不一致：原文 {sf}，译文 {tf}")

    diff = _code_lines(source) - _code_lines(translated)
    if diff:
        ex = "；".join(list(diff)[:3])
        msgs.append(f"代码块内容有 {sum(diff.values())} 行与原文不同（可能被改写或翻译），例如：{ex}")

    row = re.compile(r"^\s*\|.*\|\s*$", re.M)
    sr, tr = len(row.findall(_prose(source))), len(row.findall(_prose(translated)))
    if sr != tr:
        msgs.append(f"表格行数不一致：原文 {sr}，译文 {tr}")

    alert = re.compile(r"^\s*>\s*\[!([^\]\n]+)\]", re.M)
    sa, ta = Counter(a.upper() for a in alert.findall(_prose(source))), \
        Counter(a.upper() for a in alert.findall(_prose(translated)))
    if sa != ta:
        msgs.append(f"提示框标记不一致：原文 {dict(sa)}，译文 {dict(ta)}")

    su, tu = _urls(source), _urls(translated)
    if su - tu:
        msgs.append(f"译文缺少 {len(su - tu)} 个原文网址（已排除 Markdown 转义的差异），例如：{'；'.join(sorted(su - tu)[:5])}")
    if tu - su:
        msgs.append(f"译文多出 {len(tu - su)} 个原文没有的网址（已排除 Markdown 转义的差异），例如：{'；'.join(sorted(tu - su)[:5])}")

    body = re.sub(r"https?://\S+|<[^>]*>", "", _prose(translated))
    cjk = len(re.findall(r"[\u4e00-\u9fff]", body))
    latin = len(re.findall(r"[A-Za-z]", body))
    if cjk + latin > 200 and cjk / (cjk + latin) < 0.10:
        msgs.append(f"译文中文字符占比只有 {cjk / (cjk + latin):.0%}，可能有大段内容没有翻译")

    ids = available_ids(translated)
    src_broken = {unquote(a).lower() for a in broken_anchor_links(source)}
    bad = [a for a in sorted(set(anchor_links(translated))) if unquote(a).lower() not in ids]
    own = [a for a in bad if unquote(a).lower() in src_broken]
    new = [a for a in bad if unquote(a).lower() not in src_broken]
    if new:
        msgs.append(f"译文中有 {len(new)} 个页内链接找不到目标锚点：{'、'.join(new[:8])}")
    if own:
        msgs.append(f"另有 {len(own)} 个页内链接在原文里就已失效（不是翻译造成的）：{'、'.join(own[:8])}")
    return msgs
