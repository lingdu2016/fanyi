# 定期、分段、增量翻译

翻译本身由 [pelikhan/action-continuous-translation](https://github.com/pelikhan/action-continuous-translation) 完成（分段、增量、校验、缓存）。本仓库只做两件外围的事：

- `sync.yml`：每月 1 日把 `projects.json` 里的 GitHub 文件下载到 `sources/`，有变化才更新。不调用模型。
- `translate.yml`：每天检查一次，翻译“本月到期且本月尚未翻译”的项目，译文放在 `translations/`。

## 目录

```
projects.json                 项目 URL + 每个项目的翻译日期（Cron）
translation-instructions.md   通用翻译规则
glossary.md                   术语表
translation-log.json          每个项目最近一次翻译成功的月份（自动维护）
sources/                      原文件（sync.yml 维护）
translations/                 中文译文
.genaiscript/cache/           翻译缓存（需提交进仓库）
scripts/                      调度脚本（Python 标准库，无依赖）
.github/workflows/            sync.yml、translate.yml
```

## 首次部署

1. 仓库 Settings → Actions → General → Workflow permissions，选 **Read and write permissions**。
2. Settings → Secrets and variables → Actions：
   - Secret：`OPENAI_API_KEY`
   - Variable：`OPENAI_API_BASE`（你的 OpenAI 兼容接口地址）
   - Variable：`MODEL_ALIAS`，格式为 `别名: 模型ID`，官方示例的别名是 `translation`，例如 `translation: openai:你的模型名`（校验模型的别名写法见官方 Models 文档）
3. 手动运行 **Sync Sources**，确认 `sources/` 下出现原文件。
4. 手动运行 **Translate**，勾选 `force`，`only` 填一个项目 key（如 `docker_compose_README`）。
5. 检查三件事：译文是否在 `translations/xxx.zh-CN.md`；`.genaiscript/cache/` 是否已提交；再跑一次时原文没变是否不再调用模型。
6. 没问题后，其余项目靠定时自动运行。

## 日常使用

- 新增项目：在 `projects.json` 的 `projects` 里加一条 `{url, cron}`，不改工作流。
- Cron 只支持“每月固定某日某时”：`分 时 日 * *`，按 `timezone` 解释。
- translate.yml 每天北京时间 03:30 检查一次，所以到期时间设在 03:30 之前，当天就会翻译；晚于 03:30 则顺延到次日检查。
- 翻译失败不会写入记录，第二天自动重试。
- 项目的 key 由 `owner_repo_文件名` 组成，如 `docker_compose_README`，用于记录和手动指定。
