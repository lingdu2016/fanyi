<div align="center" width="100%">
    <img src="https://raw.githubusercontent.com/louislam/uptime-kuma/master/public/icon.svg" width="128" alt="Uptime Kuma Logo" />
</div>

# <a id="uptime-kuma"></a>Uptime Kuma

Uptime Kuma 是一款易于使用的自托管监控工具。

<a target="_blank" href="https://github.com/louislam/uptime-kuma"><img src="https://img.shields.io/github/stars/louislam/uptime-kuma?style=flat" /></a> <a target="_blank" href="https://hub.docker.com/r/louislam/uptime-kuma"><img src="https://img.shields.io/docker/pulls/louislam/uptime-kuma" /></a> <a target="_blank" href="https://hub.docker.com/r/louislam/uptime-kuma"><img src="https://img.shields.io/docker/v/louislam/uptime-kuma/2?label=docker%20image%20ver." /></a> <a target="_blank" href="https://github.com/louislam/uptime-kuma"><img src="https://img.shields.io/github/last-commit/louislam/uptime-kuma" /></a> <a target="_blank" href="https://opencollective.com/uptime-kuma"><img src="https://opencollective.com/uptime-kuma/total/badge.svg?label=Open%20Collective%20Backers&color=brightgreen" /></a>
[![GitHub Sponsors](https://img.shields.io/github/sponsors/louislam?label=GitHub%20Sponsors)](https://github.com/sponsors/louislam)

<img src="https://user-images.githubusercontent.com/1336778/212262296-e6205815-ad62-488c-83ec-a5b0d0689f7c.jpg" width="700" alt="Uptime Kuma Dashboard Screenshot" />

## <a id="-live-demo"></a>🥔 在线演示

立即体验！

演示服务器（位置：德国法兰克福）：<https://demo.kuma.pet/start-demo>

这是一个临时在线演示环境，所有数据将在 10 分钟后删除。由 [Uptime Kuma 赞助商](https://github.com/louislam/uptime-kuma#%EF%B8%8F-sponsors) 提供支持。

> [!WARNING]
> 请注意：Google 搜索结果中排名第一的 uptimekuma.co 并非我们的官方网站，我们也不负责运营该网站。建议按照本 GitHub 仓库中的安装指南进行安装。

## <a id="-features"></a>⭐ 功能特性

* 支持监控以下服务的运行状态：HTTP(s) / TCP / HTTP(s) 关键词 / HTTP(s) JSON 查询 / WebSocket / Ping / DNS 记录 / Push / Steam 游戏服务器 / Docker 容器
* 美观、响应迅速且流畅的 UI/UX
* 支持通过 Telegram、Discord、Gotify、Slack、Pushover、电子邮件（SMTP）以及 [90 多种通知服务发送通知，点击此处查看完整列表](https://github.com/louislam/uptime-kuma/tree/master/src/components/notifications)
* 20 秒监控间隔
* [多语言支持](https://github.com/louislam/uptime-kuma/tree/master/src/lang)
* 支持多个状态页面
* 可将状态页面绑定到指定域名
* Ping 图表
* 证书信息
* 支持代理
* 支持双因素认证（2FA）

## <a id="-how-to-install"></a>🔧 安装方法

### <a id="-docker-compose"></a>🐳 Docker Compose

```bash
mkdir uptime-kuma
cd uptime-kuma
curl -o compose.yaml https://raw.githubusercontent.com/louislam/uptime-kuma/master/compose.yaml
docker compose up -d
```

Uptime Kuma 现已在所有网络接口上运行（例如 <http://localhost:3001> 或 <http://your-ip:3001>）。

> [!WARNING]
> **不支持** NFS（Network File System，网络文件系统）等文件系统。请将数据映射到本地目录或卷。

### <a id="-docker-command"></a>🐳 Docker 命令

```bash
docker run -d --restart=always -p 3001:3001 -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:2
```

Uptime Kuma 现已在所有网络接口上运行（例如 <http://localhost:3001> 或 <http://your-ip:3001>）。

如果只希望将服务开放给 localhost 访问：

```bash
docker run ... -p 127.0.0.1:3001:3001 ...
```

### <a id="-non-docker"></a>💪🏻 非 Docker 安装

Requirements:

* 平台
  * ✅ Debian、Ubuntu、Fedora 和 ArchLinux 等主流 Linux 发行版
  * ✅ Windows 10 (x64)、Windows Server 2012 R2 (x64) 或更高版本
  * ❌ FreeBSD / OpenBSD / NetBSD
  * ❌ Replit / Heroku
* [Node.js](https://nodejs.org/en/download/) >= 20.4
* [Git](https://git-scm.com/downloads)
* [pm2](https://pm2.keymetrics.io/) - 用于在后台运行 Uptime Kuma

```bash
git clone https://github.com/louislam/uptime-kuma.git
cd uptime-kuma
npm run setup

# Option 1. Try it
node server/server.js

# (Recommended) Option 2. Run in the background using PM2
# Install PM2 if you don't have it:
npm install pm2 -g && pm2 install pm2-logrotate

# Start Server
pm2 start server/server.js --name uptime-kuma
```

Uptime Kuma 现已在所有网络接口上运行（例如 <http://localhost:3001> 或 <http://your-ip:3001>）。

更多实用的 PM2 命令

```bash
# If you want to see the current console output
pm2 monit

# If you want to add it to startup
pm2 startup && pm2 save
```

### <a id="advanced-installation"></a>高级安装

如果需要更多配置选项，或需要通过反向代理访问，请阅读：

<https://github.com/louislam/uptime-kuma/wiki/%F0%9F%94%A7-How-to-Install>

## <a id="-how-to-update"></a>🆙 更新方法

请阅读：

<https://github.com/louislam/uptime-kuma/wiki/%F0%9F%86%99-How-to-Update>

## <a id="-whats-next"></a>🆕 接下来会做什么？

我会将请求和 Issue 分配到下一个里程碑。

<https://github.com/louislam/uptime-kuma/milestones>

## <a id="️-sponsors"></a>❤️ 赞助商

非常感谢大家对本项目的支持！

### <a id="special-sponsors"></a>特别赞助商

[<img src="https://avatars.githubusercontent.com/u/249862100?s=200&v=4">](https://www.atlascloud.ai/?ref=UZCYBN)

Atlas Cloud（[https://www.atlascloud.ai](https://www.atlascloud.ai/?ref=UZCYBN)）每月赞助本项目 400 美元，以支持我们使用其 AI 模型。

[![由 Atlas Cloud 提供支持](https://www.atlascloud.ai/oss-program/powered-by-atlas-cloud.svg)](https://www.atlascloud.ai/?ref=UZCYBN)

### <a id="open-collective-and-github-sponsors"></a>Open Collective 和 GitHub Sponsors

（此列表会由 GitHub 缓存，更新可能需要长达 24 小时。）

<img src="https://raw.githubusercontent.com/louislam/uptime-kuma-website/refs/heads/master/sponsors.svg?version=2" alt="Uptime Kuma Sponsors" />

## <a id="-more-screenshots"></a>🖼 更多截图

浅色模式：

<img src="https://uptime.kuma.pet/img/light.jpg" width="512" alt="Uptime Kuma Light Mode Screenshot of how the Dashboard looks" />

状态页面：

<img src="https://user-images.githubusercontent.com/1336778/134628766-a3fe0981-0926-4285-ab46-891a21c3e4cb.png" width="512" alt="Uptime Kuma Status Page Screenshot" />

设置页面：

<img src="https://github.com/user-attachments/assets/61415d47-c7b6-4a8d-bc7a-14f692697b86" width="400" alt="Uptime Kuma Settings Page Screenshot" />

Telegram 通知示例：

<img src="https://github.com/user-attachments/assets/97fed671-26d4-4239-91f3-cfa70fdf9d5f" width="400" alt="Uptime Kuma Telegram Notification Sample Screenshot" />

## <a id="motivation"></a>开发动机

* 我一直在寻找类似于 "Uptime Robot" 的自托管监控工具，但很难找到合适的选择。其中比较接近的是 statping。遗憾的是，它不够稳定，而且已经停止维护。
* 希望打造一个美观的 UI。
* 学习 Vue 3 和 vite.js。
* 展示 Bootstrap 5 的强大功能。
* 尝试在 SPA 中使用 WebSocket，而不是 REST API。
* 将我的第一个 Docker 镜像发布到 Docker Hub。

如果你喜欢这个项目，请考虑给它点一个 ⭐。

## <a id="️-discussion--ask-for-help"></a>🗣️ 讨论 / 寻求帮助

⚠️ 如果你有任何一般性或技术性问题，请不要给我发送电子邮件，因为我无法通过这种方式提供支持。如果你通过邮件提问，我将不会回复。

建议通过 Google、GitHub Issues 或 Uptime Kuma 的 subreddit 查找问题的答案。如果仍然找不到所需的信息，欢迎在以下平台提问：

* [GitHub Issues](https://github.com/louislam/uptime-kuma/issues)
* [Subreddit（r/UptimeKuma）](https://www.reddit.com/r/UptimeKuma/)

我的 Reddit 账号：[u/louislamlam](https://reddit.com/u/louislamlam)
如果你在 subreddit 上提问，可以提及我。

## <a id="contributions"></a>参与贡献

### <a id="create-pull-requests"></a>创建 Pull Request

欢迎提交 Pull Request！
为了确保审查过程快速高效，请务必先[阅读我们的 Pull Request 指南](https://github.com/louislam/uptime-kuma/blob/master/CONTRIBUTING.md#can-i-create-a-pull-request-for-uptime-kuma)。

### <a id="test-pull-requests"></a>测试 Pull Request

目前有很多 Pull Request，但我没有足够的时间逐一测试。

如果你愿意提供帮助，可以查看以下内容：
<https://github.com/louislam/uptime-kuma/wiki/Test-Pull-Requests>

### <a id="test-beta-version"></a>测试 Beta 版本

在此查看最新的 Beta 版本：<https://github.com/louislam/uptime-kuma/releases>

### <a id="bug-reports--feature-requests"></a>Bug 报告 / 功能请求

如果你想报告 Bug 或请求新功能，欢迎提交一个[新的 Issue](https://github.com/louislam/uptime-kuma/issues)。

### <a id="translations"></a>翻译

如果你想将 Uptime Kuma 翻译成自己的语言，请访问 [Weblate Readme](https://github.com/louislam/uptime-kuma/blob/master/src/lang/README.md)。

### <a id="spelling--grammar"></a>拼写与语法

欢迎修正文档或代码中的语法错误。
我的母语不是英语，因此英语语法水平并不算好。
