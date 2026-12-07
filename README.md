# 定期、分段、增量翻译

翻译本身由 [pelikhan/action-continuous-translation](https://github.com/pelikhan/action-continuous-translation) 完成（分段、增量、校验、缓存）。本仓库只做两件外围的事：

- `sync.yml`：每月 1 日把 `projects.json` 里的 GitHub 文件下载到 `sources/`，有变化才更新。不调用模型。
- `translate.yml`：每天检查一次，找出“本月到期且本月尚未翻译”的项目，**每个项目单独调用一次** Action，译文放在 `translations/`。

## 目录

```
projects.json                 项目 URL + 每个项目的翻译日期（Cron）
translation-instructions.md   通用翻译规则
glossary.md                   术语表
translation-log.json          每个项目最近一次翻译成功的月份（自动维护）
sources/                      原文件（sync.yml 维护）
translations/                 中文译文（每个项目一个 .md）
translation-cache/<项目key>/  每个项目独立的 Action 内部文件
    zh.json                     翻译缓存（原文段落哈希 → 译文，增量的依据）
    usage.jsonl                 用量记录
scripts/                      调度脚本（Python 标准库，无依赖）
.github/workflows/            sync.yml、translate.yml
```

项目 key 由 `owner_repo_文件名` 组成，如 `docker_compose_README`。

## 首次部署

1. Settings → Actions → General → Workflow permissions，选 **Read and write permissions**。
2. Settings → Secrets and variables → Actions → **Secrets** 标签页，新建三个 Repository secret（都不要写进代码）：

   | 名称 | 内容 | 示例 |
   |---|---|---|
   | `OPENAI_API_KEY` | 模型密钥 | `sk-...` |
   | `OPENAI_API_BASE` | OpenAI 兼容接口地址 | `https://your-host/v1` |
   | `OPENAI_MODEL` | 模型名，不带 `openai:` 前缀 | `qwen3.7-plus` |

   Secret 在日志里会显示为 `***`。如果以前把接口地址、模型别名放在 Variables 里，可以删掉（Variables 不会被遮盖）。
3. 手动运行 **Sync Sources**，确认 `sources/` 下出现原文件。
4. 手动运行 **Translate**，勾选 `force`，`only` 填一个项目 key（如 `docker_compose_README`）。
5. 检查三件事：译文是否在 `translations/xxx.zh.md`；`translation-cache/<key>/zh.json` 是否已提交；再跑一次时原文没变是否不再调用模型。
6. 没问题后，其余项目靠定时自动运行。

## 校验不合格时会怎样

Action 内置一个 AI 裁判，只有判定合格才会写出译文。大文件分块多，更容易被判不合格。流程已经处理：

1. 第一遍翻译后，翻译缓存已写入 `translation-cache/<key>/zh.json`；
2. 如果没有写出译文，工作流在同一个任务里自动再跑一遍，此时全部命中缓存，Action 跳过校验并直接写出译文；
3. 无论成功与否，缓存都会先提交，下次不重复花额度。

## 日常使用

- 新增项目：在 `projects.json` 的 `projects` 里加一条 `{url, cron}`，不改工作流。
- Cron 只支持“每月固定某日某时”：`分 时 日 * *`，按 `timezone` 解释。
- translate.yml 每天北京时间 03:30 检查一次，所以到期时间设在 03:30 之前，当天就会翻译；晚于 03:30 则顺延到次日检查。
- 想让某个项目重新翻译：删掉 `translation-cache/<key>/` 目录（和对应的译文），再手动运行并勾选 `force`。
- 翻译失败不会写入记录，第二天自动重试。
- 不要在 Action 里打开 `debug`，调试日志可能输出环境信息。

## 从旧结构迁移

如果之前已经翻译过一个项目，缓存还在共用位置，需要挪到该项目自己的目录，否则下次会整篇重翻：

```
mkdir -p translation-cache/<项目key>
git mv translation-cache/zh.json translation-cache/<项目key>/zh.json         # 或 translations/zh.json
git mv translation-cache/usage.jsonl translation-cache/<项目key>/usage.jsonl # 或 translations/usage.jsonl
git rm -r --cached .genaiscript/cache   # 可选：模型调用缓存不需要提交
```
