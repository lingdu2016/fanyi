<div align="center">

<img src="https://raw.githubusercontent.com/0xfurai/peekaping/main/apps/landing/public/logo-mascot.png" alt="Peekaping mascot" width="120" height="120" />

# <a id="peekaping"></a>Peekaping

**开源、自托管的运行状态监控工具。基于 Go 和 React 构建的现代化、API 优先的 Uptime Kuma 替代方案。**

[Website](https://peekaping.com) · [Docs](https://docs.peekaping.com) · [Discord](https://discord.gg/Xuv8b5AhPF)

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Go](https://img.shields.io/badge/go-%23007d9c.svg?style=flat\&logo=go\&logoColor=white)
![React](https://img.shields.io/badge/react-%2320232a.svg?style=flat\&logo=react\&logoColor=%2361dafb)
![TypeScript](https://img.shields.io/badge/typescript-%23007acc.svg?style=flat\&logo=typescript\&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/postgresql-%23336791.svg?style=flat\&logo=postgresql\&logoColor=white)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=flat\&logo=sqlite\&logoColor=white)
![Docker Pulls](https://img.shields.io/docker/pulls/0xfurai/peekaping-web)

</div>

Peekaping 可以监控网站、API、数据库和消息队列，在服务发生故障时，通过团队日常使用的通信渠道发送告警，并为用户提供状态页面。它运行在你自己的服务器上，数据存储在 SQLite 或 PostgreSQL 中。

![Peekaping 监控页面，展示服务状态、心跳条、运行时间和响应时间图表](https://raw.githubusercontent.com/0xfurai/peekaping/main/pictures/monitor.png)

> [!WARNING]
> **Peekaping 目前处于 Beta 阶段。** 项目仍在积极开发中，部分功能可能会发生变化。请先在非生产环境中试用。如果发现问题，请及时[提交问题反馈](https://github.com/0xfurai/peekaping/issues)：你的反馈将帮助 Peekaping 达到生产环境可用的标准。

## <a id="quick-start-docker--sqlite"></a>快速开始（Docker + SQLite）

```bash
docker run -d --restart=always \
  -p 8383:8383 \
  -e DB_NAME=/app/data/peekaping.db \
  -v $(pwd)/.data/sqlite:/app/data \
  --name peekaping \
  0xfurai/peekaping:latest
```

接下来，打开 <http://localhost:8383>。该镜像以单机模式运行 Peekaping：使用单个进程，以非 root 用户身份运行，无需 Redis。Web 应用和 API 均通过 8383 端口提供服务。如需启用 HTTPS，请在前端配置反向代理。

| 部署方式                | 指南                                                                                                                   |
| ------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Docker + SQLite     | [docs.peekaping.com/self-hosting/docker-with-sqlite](https://docs.peekaping.com/self-hosting/docker-with-sqlite)     |
| Docker + PostgreSQL | [docs.peekaping.com/self-hosting/docker-with-postgres](https://docs.peekaping.com/self-hosting/docker-with-postgres) |
| Kubernetes（Helm）    | [docs.peekaping.com/self-hosting/kubernetes-helm](https://docs.peekaping.com/self-hosting/kubernetes-helm)           |

这些镜像默认以单机模式运行，这是全新安装时采用的默认模式。集群模式（使用 Helm 的 Kubernetes 部署，或 Docker Compose）适用于需要横向扩展的部署。请参阅[部署模式](https://docs.peekaping.com/self-hosting/deployment-modes)，选择适合的模式。

已移除 MongoDB 存储支持。如果你之前使用 MongoDB 运行 Peekaping，请在升级前[将数据迁移到 SQLite 或 PostgreSQL](https://docs.peekaping.com/self-hosting/docker-with-mongo#move-to-sqlite-or-postgresql)。

更倾向于使用托管主机？[![在 RepoCloud 上部署](https://d16t0pc4846x52.cloudfront.net/deploylobe.svg)](https://repocloud.io/details/peekaping/) [![在 Elestio 上部署](https://elest.io/images/logos/deploy-to-elestio-btn.svg)](https://dash.elest.io/deploy?soft=Peekaping\&id=554)

## <a id="features"></a>功能特性

### <a id="monitors"></a>监控项

| 类别      | 监控项                                                         |
| ------- | ----------------------------------------------------------- |
| Web 与网络 | HTTP/HTTPS、TCP、Ping（ICMP）、DNS、SMTP                          |
| 应用与基础设施 | Push（接收心跳）、Docker 容器、gRPC、SNMP                              |
| 数据库与缓存  | PostgreSQL、MySQL/MariaDB、Microsoft SQL Server、MongoDB、Redis |
| 消息与流处理  | MQTT Broker、RabbitMQ、Kafka Producer                         |

### <a id="alert-channels"></a>告警渠道

| 类别               | 渠道                                                                                                              |
| ---------------- | --------------------------------------------------------------------------------------------------------------- |
| 聊天与协作            | Slack、Discord、Telegram、Microsoft Teams、Google Chat、Mattermost、Matrix、Signal、WhatsApp（WAHA）、LINE Messenger、WeCom |
| 值班与事件管理          | PagerDuty、Opsgenie、Grafana OnCall、PagerTree                                                                     |
| 电子邮件、短信与 Webhook | 电子邮件（SMTP）、SendGrid、Twilio、Webhook                                                                              |
| 推送通知             | ntfy、Gotify、Pushover、Pushbullet                                                                                 |

### <a id="everything-else"></a>其他功能

* **状态页面**：支持公开或私有访问，可使用你自己的域名
* **SVG 状态徽章**：可用于 README 和仪表板
* **维护时段**：支持一次性设置或定期计划，避免计划内维护触发告警
* **双因素身份验证**和**暴力破解登录防护**
* **TLS 证书到期**通知
* **API 密钥**以及涵盖应用全部功能的 REST API，并提供 OpenAPI 规范
* **代理**和**标签**，用于组织和管理监控项
* 社区维护的 **[Terraform Provider](https://registry.terraform.io/providers/tafaust/peekaping/latest)**

## <a id="why-peekaping"></a>为什么选择 Peekaping

Peekaping 源于我们使用 [Uptime Kuma](https://github.com/louislam/uptime-kuma) 的经验。我们尊重这个项目，也感谢它为社区所做的贡献。与此同时，我们希望解决团队在扩展 Uptime Kuma，以及将监控集成到 DevOps 流程中时遇到的局限性。

* **API 优先。** 应用中的所有功能都可以通过 REST API 使用，因此你可以借助 CI/CD 和基础设施即代码（Infrastructure as Code）工具实现自动化。
* **快速轻量。** 服务端使用 Go 编写，即使监控项数量众多，也能保持较低的 CPU 和内存占用。
* **端到端类型安全。** 编译型 Go 服务端与采用类型系统的 React + TypeScript 客户端相结合，使系统更加稳定、可预测。
* **易于扩展。** 模块化服务端可以在不修改核心代码的情况下添加新的监控类型和通知渠道。
* **存储方式由你选择。** 入门使用 SQLite，生产环境使用 PostgreSQL。

## <a id="roadmap"></a>路线图

### <a id="general"></a>通用功能

* [ ] 事件管理
* [ ] Uptime Kuma 迁移工具
* [ ] 多用户、用户组和访问级别
* [ ] 监控项分组
* [ ] 主页小组件支持（开发中）
* [ ] 类似 Gatus 的条件配置

### <a id="monitors-1"></a>监控项

* [ ] HTTP(S) 关键词和 JSON 查询
* [ ] Steam
* [ ] GameDig
* [ ] Playwright

### <a id="notification-channels"></a>通知渠道

* [ ] WhatsApp（Whapi）
* [ ] CallMeBot（WhatsApp、Telegram Call、Facebook Messenger）
* [ ] AliyunSMS（阿里云短信服务）
* [ ] DingDing（钉钉）
* [ ] ClickSend SMS
* [ ] Rocket.Chat

![Repobeats 分析数据](https://repobeats.axiom.co/api/embed/747c845fe0118082b51a1ab2fc6f8a4edd73c016.svg "Repobeats analytics image")

## <a id="contributing"></a>参与贡献

欢迎参与项目贡献！请按照以下步骤操作：

1. Fork 本仓库
2. 根据[开发指南](https://docs.peekaping.com/development)配置开发环境。你需要安装 Go、Node.js 和 Bun，安装方式不限；运行 `make setup` 即可检查这些工具是否已安装。
3. 创建功能分支
4. 进行代码修改
5. 根据需要添加测试
6. 提交 Pull Request

## <a id="community-and-support"></a>社区与支持

* **Bug 反馈与功能请求：** [GitHub Issues](https://github.com/0xfurai/peekaping/issues)
* **交流社区：** [Discord](https://discord.gg/Xuv8b5AhPF)
* **开发日志与技巧：** [X 上的 @0xfurai](https://x.com/0xfurai)

[![在 X 上关注 @0xfurai](https://img.shields.io/twitter/follow/0xfurai?label=Follow\&style=social)](https://x.com/0xfurai)

## <a id="license"></a>许可证

本项目采用 MIT License 授权。详情请参阅 [LICENSE](https://github.com/0xfurai/peekaping/blob/main/LICENSE) 文件。

## <a id="acknowledgments"></a>致谢

* 灵感来自 [Uptime Kuma](https://github.com/louislam/uptime-kuma)
* 基于优秀的开源技术构建
* 感谢所有贡献者和用户

***

## <a id="choosing-an-uptime-kuma-alternative"></a>如何选择 Uptime Kuma 的替代方案

### <a id="what-to-look-for"></a>需要关注的要点

首先关注技术栈和架构。使用编译型语言（Go、Rust）构建的工具运行速度更快，资源占用也更少。API 优先的设计对于自动化和 CI/CD 集成至关重要。

确保工具支持你需要监控的协议（HTTP/HTTPS、TCP、数据库、Docker、gRPC）以及团队使用的通知渠道。此外，灵活的存储方案（SQLite 或 PostgreSQL）、安全功能（双因素登录、API 密钥）、可扩展的模块化架构，以及活跃的社区和完善的文档也同样重要。

### <a id="how-to-choose"></a>如何选择

首先确定部署方式。自托管工具让你能够完全掌控数据，并支持深度定制，但需要自行运行和维护。云服务部署快捷，能够自动更新，但定制能力有限，而且需要按月付费。

接下来进行实际测试：部署工具，创建不同类型的真实监控任务，模拟故障并观察检测速度。检查高负载下的资源占用情况、API 集成的难易程度，以及界面的易用性。当团队需要高性能、API 优先的架构且不希望被供应商锁定时，Peekaping 是一个合适的选择。

<div align="center">

**由 Peekaping 团队倾情打造 💜**

</div>
