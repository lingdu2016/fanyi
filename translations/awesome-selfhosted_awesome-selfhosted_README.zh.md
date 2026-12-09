# <a id="awesome-selfhosted"></a>Awesome-Selfhosted

[![Awesome](https://raw.githubusercontent.com/awesome-selfhosted/awesome-selfhosted/master/_static/awesome.png)](https://github.com/sindresorhus/awesome) [![](https://github.com/awesome-selfhosted/awesome-selfhosted-data/actions/workflows/check-dead-links.yml/badge.svg)](https://github.com/awesome-selfhosted/awesome-selfhosted-data/issues/1) [![](https://github.com/awesome-selfhosted/awesome-selfhosted-data/actions/workflows/check-unmaintained-projects.yml/badge.svg)](https://github.com/awesome-selfhosted/awesome-selfhosted-data/issues/1) [![](https://img.shields.io/liberapay/goal/awesome-selfhosted.svg?logo=liberapay)](https://liberapay.com/awesome-selfhosted/)

自托管是指在自己的服务器上托管和管理应用程序，而不是使用 [SaaSS](https://www.gnu.org/philosophy/who-does-that-server-really-serve.html) 提供商的服务。

这是一个可以部署在自己的服务器上的[自由](https://en.wikipedia.org/wiki/Free_software)软件[网络服务](https://en.wikipedia.org/wiki/Network_service)和[Web 应用程序](https://en.wikipedia.org/wiki/Web_application)列表。非自由软件列在 [Non-Free](https://github.com/awesome-selfhosted/awesome-selfhosted/blob/master/non-free.md) 页面中。

**[HTML 版本](https://awesome-selfhosted.net/)（推荐）**，[Markdown 版本](https://github.com/awesome-selfhosted/awesome-selfhosted)（旧版）。

请参阅[贡献指南](#contributing)。

***

## <a id="table-of-contents"></a>目录

* [软件](#software)
  * [分析](#analytics)
  * [归档与数字保存（DP）](#archiving-and-digital-preservation-dp)
  * [自动化](#automation)
  * [备份](#backup)
  * [博客平台](#blogging-platforms)
  * [预订与日程安排](#booking-and-scheduling)
  * [书签与链接分享](#bookmarks-and-link-sharing)
  * [日历与联系人](#calendar--contacts)
  * [通信 - 自定义通信系统](#communication---custom-communication-systems)
  * [通信 - 电子邮件 - 完整解决方案](#communication---email---complete-solutions)
  * [通信 - 电子邮件 - 邮件投递代理](#communication---email---mail-delivery-agents)
  * [通信 - 电子邮件 - 邮件传输代理](#communication---email---mail-transfer-agents)
  * [通信 - 电子邮件 - 邮件列表和新闻通讯](#communication---email---mailing-lists-and-newsletters)
  * [通信 - 电子邮件 - Webmail 客户端](#communication---email---webmail-clients)
  * [通信 - IRC](#communication---irc)
  * [通信 - SIP](#communication---sip)
  * [通信 - 社交网络和论坛](#communication---social-networks-and-forums)
  * [通信 - 视频会议](#communication---video-conferencing)
  * [通信 - XMPP - 服务器](#communication---xmpp---servers)
  * [通信 - XMPP - Web 客户端](#communication---xmpp---web-clients)
  * [社区支持农业（CSA）](#community-supported-agriculture-csa)
  * [会议管理](#conference-management)
  * [内容管理系统 (CMS)](#content-management-systems-cms)
  * [客户关系管理（CRM）](#customer-relationship-management-crm)
  * [数据库管理](#database-management)
  * [DNS](#dns)
  * [文档管理](#document-management)
  * [文档管理 - 电子书](#document-management---e-books)
  * [文档管理 - 机构知识库和数字图书馆软件](#document-management---institutional-repository-and-digital-library-software)
  * [文档管理 - 集成图书馆系统（ILS）](#document-management---integrated-library-systems-ils)
  * [电子商务](#e-commerce)
  * [联合身份与身份验证](#federated-identity--authentication)
  * [订阅源阅读器](#feed-readers)
  * [文件传输与同步](#file-transfer--synchronization)
  * [文件传输 - 分布式文件系统](#file-transfer---distributed-filesystems)
  * [文件传输 - 对象存储与文件服务器](#file-transfer---object-storage--file-servers)
  * [文件传输 - 点对点文件共享](#file-transfer---peer-to-peer-filesharing)
  * [文件传输 - 一键式与拖放上传](#file-transfer---single-click--drag-n-drop-upload)
  * [文件传输 - 基于 Web 的文件管理器](#file-transfer---web-based-file-managers)
  * [游戏](#games)
  * [游戏 - 管理工具与控制面板](#games---administrative-utilities--control-panels)
  * [家谱](#genealogy)
  * [生成式人工智能（GenAI）](#generative-artificial-intelligence-genai)
  * [群件](#groupware)
  * [健康与健身](#health-and-fitness)
  * [人力资源管理（HRM）](#human-resources-management-hrm)
  * [身份管理](#identity-management)
  * [物联网（IoT）](#internet-of-things-iot)
  * [库存管理](#inventory-management)
  * [知识管理工具](#knowledge-management-tools)
  * [学习与课程](#learning-and-courses)
  * [制造业](#manufacturing)
  * [地图与全球定位系统（GPS）](#maps-and-global-positioning-system-gps)
  * [媒体管理](#media-management)
  * [媒体流](#media-streaming)
  * [媒体流媒体 - 音频流媒体](#media-streaming---audio-streaming)
  * [媒体流 - 多媒体流](#media-streaming---multimedia-streaming)
  * [媒体流 - 视频流](#media-streaming---video-streaming)
  * [其他](#miscellaneous)
  * [资金、预算与管理](#money-budgeting--management)
  * [监控与状态页面](#monitoring--status-pages)
  * [网络工具](#network-utilities)
  * [笔记与编辑器](#note-taking--editors)
  * [办公套件](#office-suites)
  * [密码管理器](#password-managers)
  * [粘贴板](#pastebins)
  * [个人仪表板](#personal-dashboards)
  * [照片图库](#photo-galleries)
  * [投票与活动](#polls-and-events)
  * [代理](#proxy)
  * [食谱管理](#recipe-management)
  * [远程访问](#remote-access)
  * [资源规划](#resource-planning)
  * [搜索引擎](#search-engines)
  * [自托管解决方案](#self-hosting-solutions)
  * [软件开发](#software-development)
  * [软件开发 - API 管理](#software-development---api-management)
  * [软件开发 - 持续集成与持续部署](#software-development---continuous-integration--deployment)
  * [软件开发 - FaaS 与无服务器](#software-development---faas--serverless)
  * [软件开发 - 功能开关](#software-development---feature-toggle)
  * [软件开发 - IDE 与工具](#software-development---ide--tools)
  * [软件开发 - 本地化](#software-development---localization)
  * [软件开发 - 低代码](#software-development---low-code)
  * [软件开发 - 项目管理](#software-development---project-management)
  * [软件开发 - 测试](#software-development---testing)
  * [静态站点生成器](#static-site-generators)
  * [任务管理与待办事项列表](#task-management--to-do-lists)
  * [工单系统](#ticketing)
  * [时间跟踪](#time-tracking)
  * [旅行规划](#travel-organization)
  * [URL 缩短工具](#url-shorteners)
  * [视频监控](#video-surveillance)
  * [VPN](#vpn)
  * [Web 服务器](#web-servers)
  * [Wiki](#wikis)
* [许可证列表](#list-of-licenses)
* [反功能特性](#anti-features)
* [外部链接](#external-links)
* [参与贡献](#contributing)
* [许可证](#license)

***

## <a id="software"></a>软件

### <a id="analytics"></a>分析

**[`^        back to top        ^`](#awesome-selfhosted)**

[数据分析](https://en.wikipedia.org/wiki/Analytics)是对数据或统计信息进行系统性的计算分析。它用于发现、解读和传达数据中有意义的模式。

*Related: [数据库管理](#database-management), [个人仪表板](#personal-dashboards)*

* [ANALOG](https://github.com/orangecoloured/analog) - 轻量级分析工具，可在 10-30 天的时间范围内跟踪事件。`MIT` `Nodejs/Docker`
* [Apache Superset](https://superset.apache.org/) - 现代化数据探索平台，提供数据可视化和商业智能功能。([源代码](https://github.com/apache/superset)) `Apache-2.0` `Python/K8S/Docker`
* [Aptabase](https://aptabase.com/) - 注重隐私且简单易用的移动端和桌面应用分析工具。([源代码](https://github.com/aptabase/aptabase)) `AGPL-3.0` `Docker`
* [Countly Community Edition](https://count.ly) - 实时移动端和 Web 分析、崩溃报告及推送通知平台。([源代码](https://github.com/Countly/countly-server)) `AGPL-3.0` `Nodejs/Docker`
* [d8a.tech](https://d8a.tech) - 数据收集服务，可与现有的 Google Analytics 配置配合使用，捕获用户活动数据并直接发送到自己的私有数据库。([演示](https://lookerstudio.google.com/u/0/reporting/0e4102b6-c38b-4f55-aa25-c1fe91d1c1e9), [源代码](https://github.com/d8a-tech/d8a)) `MIT` `Go/Docker`
* [Daily Stars Explorer](https://emanuelef.github.io/daily-stars-explorer) `⚠` - 通过每日 Star 数据追踪 GitHub 仓库趋势，了解仓库的增长情况和社区关注度随时间的变化。([演示](https://emanuelef.github.io/daily-stars-explorer), [源代码](https://github.com/emanuelef/daily-stars-explorer)) `MIT` `Go/Nodejs/Docker`
* [Dreeve](https://dreeve.app/) `⚠` - 基于 Strava 数据生成的统计信息仪表板。([演示](https://statistics-for-strava.robiningelbrecht.be/), [源代码](https://github.com/dreeveapp/dreeve)) `AGPL-3.0` `Docker/K8S`
* [Druid](https://druid.apache.org) - 分布式、面向列的实时分析型数据存储系统。([源代码](https://github.com/apache/druid)) `Apache-2.0` `Java/Docker`
* [EDA](https://github.com/jortilles/EDA) - 用于数据分析和可视化的 Web 应用程序。`AGPL-3.0` `Nodejs/Docker`
* [GoAccess](http://goaccess.io/) - 实时 Web 日志分析器和交互式查看工具，可在终端中运行。([源代码](https://github.com/allinurl/goaccess)) `GPL-2.0` `C`
* [GoatCounter](https://www.goatcounter.com) - 无需跟踪个人数据即可轻松获取网站统计信息。([源代码](https://github.com/arp242/goatcounter)) `EUPL-1.2` `Go`
* [HitKeep](https://hitkeep.com/) - 注重隐私的 Web 分析工具，支持目标、转化漏斗、电商跟踪和团队管理。采用单个二进制文件，并内置 DuckDB（可替代 Google Analytics、Plausible 和 Umami）。([源代码](https://github.com/HitKeep/hitkeep)) `MIT` `Go/Docker`
* [Litlyx](https://litlyx.com) - 一站式分析解决方案，可在 30 秒内完成配置，并通过 AI 驱动的仪表板展示所有数据。完全支持自托管，并符合 GDPR 要求。([源代码](https://github.com/Litlyx/litlyx)) `Apache-2.0` `Docker`
* [Liwan](https://liwan.dev/) - 注重隐私的 Web 分析工具。([演示](https://demo.liwan.dev/p/liwan.dev), [源代码](https://github.com/explodingcamera/liwan)) `Apache-2.0` `Rust/Docker`
* [Matomo](https://matomo.org/) - 保护自身数据和客户隐私的 Web 分析工具（可替代 Google Analytics）。([源代码](https://github.com/matomo-org/matomo)) `GPL-3.0` `PHP`
* [Metabase](https://metabase.com/) - 让公司中的每个人都能轻松提出问题并从数据中获取洞察。([源代码](https://github.com/metabase/metabase)) `AGPL-3.0` `Java/Docker`
* [Middleware](https://middlewarehq.com/) - 利用 DORA 指标帮助工程管理者衡量和分析团队效能的工具。([源代码](https://github.com/middlewarehq/middleware)) `Apache-2.0` `Docker/Python/Nodejs`
* [Netron](https://netron.app/) - 用于可视化神经网络和机器学习模型的工具。([源代码](https://github.com/lutzroeder/netron)) `MIT` `Python/Nodejs`
* [Offen](https://www.offen.dev/) - 公平、轻量且开放的 Web 分析工具。在获取数据洞察的同时，让用户能够完全访问自己的数据。([演示](https://www.offen.dev/try-demo/), [源代码](https://github.com/offen/offen)) `Apache-2.0` `Go/Docker`
* [Plausible Analytics](https://plausible.io/) - 简单、轻量（小于 1 KB）且注重隐私的 Web 分析工具。([源代码](https://github.com/plausible/analytics/)) `AGPL-3.0` `Elixir`
* [PostHog](https://posthog.com) - 支持自托管的产品分析、会话录制、功能开关和 A/B 测试工具（可替代 Mixpanel、Amplitude 和 Heap）。([源代码](https://github.com/posthog/posthog)) `MIT` `Python`
* [Postiz](https://postiz.com) `⚠` - 用于安排帖子发布、跟踪内容表现以及集中管理所有社交媒体账号的平台（可替代 Buffer、Hootsuite 和 Sprout Social）。([源代码](https://github.com/gitroomhq/postiz-app)) `AGPL-3.0` `Docker`
* [Prisme Analytics](https://www.prismeanalytics.com) - 基于 Grafana 构建的注重隐私、渐进式分析服务。([源代码](https://github.com/prismelabs/analytics)) `AGPL-3.0/MIT` `Docker`
* [Redash](http://redash.io) - 连接并查询数据源，构建数据可视化仪表板，并与公司成员共享。([源代码](https://github.com/getredash/redash)) `BSD-2-Clause` `Docker`
* [Rybbit](https://rybbit.com/) - 易于配置且更直观的 Web 和产品分析工具（可替代 Google Analytics）。([演示](https://demo.rybbit.com/1), [源代码](https://github.com/rybbit-io/rybbit)) `AGPL-3.0` `Docker`
* [Shaper](https://taleshape.com/shaper/docs) - 完全通过 SQL 构建数据仪表板，由 DuckDB 提供支持。([演示](https://demo.taleshape.com/view/pvggvdpiwb9wlyppuqbyx0nt), [源代码](https://github.com/taleshape-com/shaper)) `MPL-2.0` `Docker/Nodejs/Python/Go`
* [Socioboard](https://github.com/Socioboard-developers/Socioboard-5.0) `⚠` - 社交媒体管理、分析和报告平台，开箱即支持九个社交媒体网络。`GPL-3.0` `Nodejs`
* [Swetrix](https://swetrix.com/) - Web 分析工具，可跟踪网站流量、监控网站速度、分析用户会话和页面流转、查看用户行为路径等（可替代 Google Analytics）。([演示](https://swetrix.com/projects/STEzHcB1rALV), [源代码](https://github.com/Swetrix/selfhosting)) `AGPL-3.0` `Docker`
* [Umami](https://umami.is/) - 简单、快速且注重隐私的分析工具（可替代 Google Analytics）。([演示](https://cloud.umami.is/share/LGazGOecbDtaIwDr), [源代码](https://github.com/umami-software/umami)) `MIT` `Nodejs/Docker`

### <a id="archiving-and-digital-preservation-dp"></a>归档与数字保存（DP）

**[`^        back to top        ^`](#awesome-selfhosted)**

用于数字[归档](https://en.wikipedia.org/wiki/Archival_science)和[长期保存](https://en.wikipedia.org/wiki/Digital_preservation)的软件。

*Related: [备份](#backup), [内容管理系统 (CMS)](#content-management-systems-cms)*

*另请参阅： [awesome-web-archiving](https://github.com/iipc/awesome-web-archiving)*

* [ArchiveBox](https://archivebox.io/) - 从书签、浏览历史记录、RSS 订阅源或其他来源创建网站的 HTML 和截图归档（Wayback Machine 的替代方案）。([Source Code](https://github.com/ArchiveBox/ArchiveBox)) `MIT` `Python/Docker`
* [ArchivesSpace](https://archivesspace.org/) - 档案信息管理应用程序，用于管理档案、手稿和数字对象，并提供 Web 访问功能。([Demo](https://archivesspace.org/application/sandbox), [Source Code](https://github.com/archivesspace/archivesspace)) `ECL-2.0` `Ruby`
* [Bichon](https://github.com/rustmailer/bichon) - 电子邮件归档服务器，可同步 IMAP 账户中的邮件，为邮件建立索引以支持全文搜索，并提供 REST API。无需外部数据库，内置支持多账户的 Web UI。 `AGPL-3.0` `Rust/Docker`
* [bitmagnet](https://bitmagnet.io) - BitTorrent 索引器、DHT 爬虫、内容分类器和种子搜索引擎，提供 Web UI、GraphQL API，并支持与 Servarr 技术栈集成。([Source Code](https://github.com/bitmagnet-io/bitmagnet)) `MIT` `Go/Docker`
* [CKAN](https://ckan.org) - 用于构建开放数据网站。([Source Code](https://github.com/ckan/ckan)) `AGPL-3.0` `Python`
* [Collective Access - Providence](https://collectiveaccess.org/) - 高度可配置的 Web 框架，用于管理、描述和检索数字及实体藏品，支持多种元数据标准、数据类型和媒体格式。([Source Code](https://github.com/collectiveaccess/providence)) `GPL-3.0` `PHP`
* [Eonvelope](https://dacid99.gitlab.io/eonvelope) - 电子邮件归档软件，可帮助你长期保存电子邮件。([Source Code](https://gitlab.com/dacid99/eonvelope)) `AGPL-3.0` `K8S/Docker`
* [Ganymede](https://github.com/Zibbp/ganymede) `⚠` - Twitch VOD 和直播归档平台。每个归档都包含经过渲染的聊天记录。 `GPL-3.0` `Docker`
* [mail-archiver](https://github.com/s1t5/mail-archiver) - Web 应用程序，用于归档、搜索和导出多个账户（IMAP、M365 或导入）的电子邮件。支持文件夹同步、附件管理、邮箱迁移和仪表板。 `GPL-3.0` `Docker`
* [Omeka S](https://omeka.org/s/) - 新一代 Web 发布平台，面向希望将数字文化遗产藏品与其他在线资源关联起来的机构。([Source Code](https://github.com/omeka/omeka-s)) `GPL-3.0` `Nodejs`
* [Open Archiver](https://openarchiver.com/) - 电子邮件归档解决方案，支持全文搜索和电子取证（eDiscovery）搜索功能。([Demo](https://github.com/LogicLabs-OU/OpenArchiver?tab=readme-ov-file#-live-demo), [Source Code](https://github.com/LogicLabs-OU/OpenArchiver)) `AGPL-3.0` `Docker`
* [Piler](https://www.mailpiler.org/) - 功能丰富的电子邮件归档解决方案。([Source Code](https://github.com/jsuto/piler/)) `GPL-3.0` `C/Docker/deb`
* [Wallabag](https://www.wallabag.org) - 原名 Poche 的 Web 应用程序，可保存文章以便稍后阅读，并提供更舒适的阅读体验。([Source Code](https://github.com/wallabag/wallabag)) `MIT` `PHP`
* [Wayback](https://github.com/wabarc/wayback) - 用于将网页归档到 Internet Archive、archive.today、IPFS 和本地文件系统的工具集。 `GPL-3.0` `Go`

### <a id="automation"></a>自动化

**[`^        back to top        ^`](#awesome-selfhosted)**

[自动化](https://en.wikipedia.org/wiki/Automation) 软件，旨在减少流程中对人工干预的需求。

*Related: [物联网（IoT）](#internet-of-things-iot), [软件开发 - 持续集成与持续部署](#software-development---continuous-integration--deployment), [媒体管理](#media-management)*

* [Activepieces](https://www.activepieces.com) - 类似 Zapier 或 Tray 的无代码业务自动化工具。例如，可以在每创建一张 Trello 卡片时发送 Slack 通知。([Source Code](https://github.com/activepieces/activepieces)) `MIT` `Docker`
* [Apache Airflow](https://airflow.apache.org/) - 用于以编程方式创建、调度和监控工作流的平台。([Source Code](https://github.com/apache/airflow/)) `Apache-2.0` `Python/Docker`
* [Automatisch](https://automatisch.io) - 业务自动化工具，可连接 Twitter、Slack 等不同服务，实现业务流程自动化（Zapier 的替代方案）。([Source Code](https://github.com/automatisch/automatisch)) `AGPL-3.0` `Docker`
* [BookBounty](https://github.com/TheWicklowWolf/BookBounty) `⚠` - 从 Library Genesis 获取 Readarr 中缺失的书籍。 `MPL-2.0` `Docker`
* [changedetection.io](https://changedetection.io/) - 随时掌握网站内容的变化。([Source Code](https://github.com/dgtlmoon/changedetection.io)) `Apache-2.0` `Python/Docker`
* [ChiefOnboarding](https://chiefonboarding.com) - 员工入职管理平台，可用于创建用户账户，并设置包含待办事项、资源、文本/电子邮件/Slack 消息等内容的入职流程！提供 Web 门户和 Slack 机器人。([Source Code](https://github.com/chiefonboarding/ChiefOnboarding)) `AGPL-3.0` `Docker`
* [Cronicle](https://cronicle.net/) - 简单的分布式任务调度与执行工具，提供基于 Web 的 UI。([Source Code](https://github.com/jhuckaby/Cronicle)) `MIT` `Nodejs`
* [Cronmaster](https://github.com/fccview/cronmaster) - Cron 任务管理 UI，支持易于阅读的语法、实时日志记录以及 Cron 任务的历史日志。 `AGPL-3.0` `Docker`
* [Dagu](https://docs.dagu.cloud/) - 功能强大的 Cron 替代工具，提供 Web UI。它允许使用声明式 YAML 格式，将命令之间的依赖关系定义为有向无环图（DAG）。([Source Code](https://github.com/dagucloud/dagu)) `GPL-3.0` `Go/Docker`
* [Discount Bandit](https://discount-bandit.cybrarist.com/) `⚠` - 跟踪 Amazon、Ebay、Walmart 等多个商店中商品的价格和库存状态。([Source Code](https://github.com/Cybrarist/Discount-Bandit)) `GPL-3.0` `PHP/Docker`
* [Dittofeed](https://www.dittofeed.com) - 全渠道客户互动与消息自动化平台（Braze、Customer.io 和 Iterable 的替代方案）。([Demo](https://demo.dittofeed.com/dashboard/journeys), [Source Code](https://github.com/dittofeed/dittofeed)) `MIT` `Docker`
* [flowctl](https://flowctl.net) - 自助式工作流执行平台，支持审批、远程执行和调度。([Demo](https://demo.flowctl.net), [Source Code](https://github.com/cvhariharan/flowctl)) `Apache-2.0` `Go/Docker`
* [Fredy](https://fredy.orange-coding.net/) `⚠` - 在 ImmoScout24、Immowelt 等平台上搜索德国的新公寓、住宅和房屋，并通过 Slack、Telegram 等即时推送搜索结果。([Demo](https://fredy-demo.orange-coding.net), [Source Code](https://github.com/orangecoding/fredy)) `Apache-2.0` `Nodejs/Docker`
* [gocron](https://github.com/flohoss/gocron) - 任务调度器，允许用户通过简单的 YAML 配置文件指定定期执行的任务。 `MIT` `Docker`
* [HandBrake Web](https://github.com/TheNickOfTime/handbrake-web) - 通过 Web 界面，在无头设备上使用一个或多个 HandBrake 视频转码器实例。 `AGPL-3.0` `Docker`
* [Healthchecks](https://healthchecks.io/) - 监听 ping 请求，并在未按时收到 ping 时发送告警。([Source Code](https://github.com/healthchecks/healthchecks)) `BSD-3-Clause` `Python/Docker`
* [Huginn](https://github.com/huginn/huginn) - 构建能够代替你监控并执行操作的代理。 `MIT` `Ruby`
* [Kestra](https://kestra.io) - 事件驱动、与编程语言无关的工作流创建、调度和监控平台。支持通过代码定义工作流，协调数据管道以及 ETL、ELT 等任务。([Source Code](https://github.com/kestra-io/kestra)) `Apache-2.0` `Docker`
* [Kibitzr](https://kibitzr.github.io) - 轻量级个人 Web 助手，提供强大的集成功能。([Source Code](https://github.com/kibitzr/kibitzr)) `MIT` `Python`
* [LazyLibrarian](https://gitlab.com/LazyLibrarian/LazyLibrarian) `⚠` - 关注作者，并获取数字阅读所需的各类元数据。它结合使用 Goodreads、Librarything，以及可选的 GoogleBooks 作为作者和书籍信息的数据来源。 `GPL-3.0` `Python`
* [Leon](https://getleon.ai) - 可运行在你自己的服务器上的个人助手。([Source Code](https://github.com/leon-ai/leon)) `MIT` `Nodejs`
* [Matchering](https://github.com/sergree/matchering) - 自动化音乐母带处理工具（LANDR、eMastered 和 MajorDecibel 的替代方案）。 `GPL-3.0` `Docker`
* [Mylar3](https://mylar.nerdfirehurricane.com/) - 用于 NZB 和 torrent 的漫画书（cbr/cbz）自动下载程序。([Source Code](https://github.com/MylarComics/mylar3)) `GPL-3.0` `Python/Docker`
* [OliveTin](https://www.olivetin.app/) - 用于执行 Linux shell 命令的 Web 界面。([Source Code](https://github.com/OliveTin/OliveTin)) `AGPL-3.0` `Go`
* [pyLoad](https://pyload.net/) - 轻量级、可自定义且支持远程管理的下载器，适用于 rapidshare.com 或 uploaded.to 等一键文件托管网站。([Source Code](https://github.com/pyload/pyload)) `AGPL-3.0` `Python`
* [StackStorm](https://stackstorm.com) - StackStorm（又称面向运维的 IFTTT）是一款事件驱动的自动化工具，可用于自动故障修复、安全响应、故障排查、部署等场景。包含规则引擎、工作流、160 个集成包（提供 6000 多项操作）以及 ChatOps 功能。([Source Code](https://github.com/StackStorm/st2)) `Apache-2.0` `Python`
* [µTask](https://github.com/ovh/utask) - 自动化引擎，用于对以 yaml 声明的业务流程进行建模和执行。 `BSD-3-Clause` `Go/Docker`

### <a id="backup"></a>备份

**[`^        back to top        ^`](#awesome-selfhosted)**

[备份](https://en.wikipedia.org/wiki/Backup) 软件。

**请访问 [awesome-sysadmin/Backups](https://github.com/awesome-foss/awesome-sysadmin#backups)**

*Related: [归档与数字保存（DP）](#archiving-and-digital-preservation-dp)*

### <a id="blogging-platforms"></a>博客平台

**[`^        back to top        ^`](#awesome-selfhosted)**

[博客](https://en.wikipedia.org/wiki/Blog)是一种讨论或信息类网站，由一系列独立的日记式文本条目（文章）组成。

*Related: [静态站点生成器](#static-site-generators), [内容管理系统 (CMS)](#content-management-systems-cms)*

*另请参阅： [WeblogMatrix](https://www.weblogmatrix.org/)*

* [Antville](https://antville.org) - 功能丰富的博客托管软件，可托管数万个博客。([Source Code](https://github.com/antville/antville)) `Apache-2.0` `Javascript`
* [bloglite](https://github.com/rikhuijzer/bloglite) - 微博客工具，内置语法高亮、移动端发布等功能（Twitter、Bluesky 的替代方案）。 `MIT` `Docker`
* [Chyrp Lite](https://chyrplite.net) - 功能强大且极其轻量的博客引擎。([Source Code](https://github.com/xenocrat/chyrp-lite)) `BSD-3-Clause` `PHP`
* [Dotclear](https://git.dotclear.org/dev/dotclear) - 掌控自己的博客。 `GPL-2.0` `PHP`
* [Ech0](https://ech0.app/) - 轻量级联邦式发布平台，专注于个人想法分享（提供中文文档）。([Demo](https://memo.vaaat.com/), [Source Code](https://github.com/lin-snow/Ech0)) `AGPL-3.0` `Docker/K8S`
* [FlatPress](https://flatpress.org/) - 轻量、易于部署的纯文件博客引擎。([Source Code](https://github.com/flatpressblog/flatpress)) `GPL-2.0` `PHP`
* [Ghost](https://ghost.org/) - 一款博客平台。([Source Code](https://github.com/TryGhost/Ghost)) `MIT` `Nodejs`
* [Haven](https://havenweb.org/) - 私有博客系统，支持 Markdown 编辑，并内置 RSS 阅读器。([Demo](https://havenweb.org/demo.html), [Source Code](https://github.com/havenweb/haven)) `MIT` `Ruby`
* [HTMLy](https://www.htmly.com/) - 无需数据库的 PHP 博客平台。这是一款纯文件 CMS，可让你在几秒钟内创建快速、安全且功能强大的网站或博客。([Demo](http://demo.htmly.com/), [Source Code](https://github.com/danpros/htmly)) `GPL-2.0` `PHP`
* [Known](https://withknown.com/) - 协作式社交内容发布平台。([Source Code](https://github.com/idno/idno)) `Apache-2.0` `PHP`
* [Mataroa](https://mataroa.blog/) - 面向极简主义者的纯粹博客平台。([Source Code](https://github.com/mataroablog/mataroa)) `MIT` `Python`
* [PluXml](https://pluxml.org) - 基于 XML 的博客/CMS 平台。([Source Code](https://github.com/pluxml/PluXml)) `GPL-3.0` `PHP`
* [Serendipity](https://docs.s9y.org/) - 使用 Smarty 模板引擎的 PHP 博客引擎，具有高度的可扩展性和可定制性（s9y）。([Source Code](https://github.com/s9y/serendipity)) `BSD-3-Clause` `PHP`
* [WriteFreely](https://writefreely.org) - 用于搭建极简联邦式博客或整个社区的写作软件。([Source Code](https://github.com/writefreely/writefreely)) `AGPL-3.0` `Go`

### <a id="booking-and-scheduling"></a>预订与日程安排

**[`^        back to top        ^`](#awesome-selfhosted)**

用于活动日程安排、预订和预约管理的软件。

*Related: [投票与活动](#polls-and-events), [群件](#groupware)*

* [Alf.io](https://alf.io/) - 门票预订系统。([Demo](https://demo.alf.io/authentication), [Source Code](https://github.com/alfio-event/alf.io)) `GPL-3.0` `Java`
* [Cal.diy](https://cal.diy/) - 在线预约日程安排系统。([Source Code](https://github.com/calcom/cal.diy)) `MIT` `Nodejs`
* [Chobble Tickets](https://tickets.chobble.com) - 活动票务系统，支持 QR 码签到和参会者记录加密。完整产品采用 AGPL-3.0 许可证，不设开放核心，也无品牌标识要求；可作为边缘脚本运行，无需持续运行的服务器（Eventbrite 的替代方案）。([Demo](https://tickets.crumpsallfolkclub.co.uk), [Source Code](https://github.com/chobbledotcom/tickets)) `AGPL-3.0` `Deno/Docker`
* [Easy!Appointments](https://easyappointments.org/) - 允许客户通过 Web 与你预约。([Demo](https://demo.easyappointments.org/), [Source Code](https://github.com/alextselegidis/easyappointments)) `GPL-3.0` `PHP`
* [Hi.Events](https://hi.events) - 面向会议、音乐会等活动的管理与票务平台，提供可定制的活动页面和可嵌入的票务组件。([Demo](https://demo.hi.events/event/1/dog-conf-2030), [Source Code](https://github.com/HiEventsDev/hi.events)) `AGPL-3.0` `Docker`
* [LibreBooking](https://librebooking.readthedocs.io/) - 资源日程安排解决方案，提供灵活、适配移动设备且可扩展的界面，帮助组织管理资源预订。([Demo](https://librebooking-demo.fly.dev/), [Source Code](https://github.com/LibreBooking/librebooking)) `GPL-3.0` `PHP/Docker`
* [QloApps](https://qloapps.com/) - 可定制且易于使用的 Web 酒店预订系统及预订引擎。([Demo](https://demo.qloapps.com/), [Source Code](https://github.com/Qloapps/QloApps)) `OSL-3.0` `PHP/Nodejs`
* [Rallly](https://rallly.co) - 创建投票，让参与者选择日期和时间（Doodle 的替代方案）。([Demo](https://app.rallly.co), [Source Code](https://github.com/lukevella/rallly)) `AGPL-3.0` `Nodejs/Docker`
* [Seatsurfing](https://seatsurfing.app/) - 用于办公室工位、办公桌和会议室预订的 Web 应用。([Source Code](https://github.com/seatsurfing/seatsurfing)) `GPL-3.0` `Docker`

### <a id="bookmarks-and-link-sharing"></a>书签与链接分享

**[`^        back to top        ^`](#awesome-selfhosted)**

允许用户添加、注释、编辑和分享 Web 文档[书签](https://en.wikipedia.org/wiki/Bookmark_\(digital\))的软件。

*Related: [个人仪表板](#personal-dashboards)*

* [Betula](https://joinbetula.org) - 支持 Fediverse 和网页存档的单用户联邦式书签管理器。([Source Code](https://codeberg.org/bouncepaw/betula)) `AGPL-3.0` `Go`
* [Buku](https://github.com/jarun/Buku) - 功能强大的书签管理器，也可用作个人文本迷你网站。`GPL-3.0` `Python/deb`
* [Digibunch](https://ladigitale.dev/digibunch/#/) - 创建链接集合，与学习者或同事分享。([Demo](https://ladigitale.dev/digibunch/#/b/5f67b12092b60), [Source Code](https://codeberg.org/ladigitale/digibunch)) `AGPL-3.0` `Nodejs/PHP`
* [Espial](https://github.com/jonschoning/espial) - 基于 Web 的书签服务器，支持多个用户账户。`AGPL-3.0` `Haskell`
* [Faved](https://faved.to/) - 精心打造的书签管理器，集强大的标签功能、即时搜索和简洁无干扰的界面于一体。专为大型收藏集和高级工作流设计，注重效率和易用性。([Demo](https://demo.faved.to/), [Source Code](https://github.com/denho/faved)) `MIT` `Docker`
* [Firefox Account Server](https://mozilla-services.readthedocs.io/en/latest/howtos/run-fxa.html) - 自行托管 Firefox 账户服务器。([Source Code](https://github.com/mozilla/fxa)) `MPL-2.0` `Nodejs/Java`
* [Karakeep](https://karakeep.app/) - 一款融入少许 AI 功能的全能书签应用，适合喜欢大量收集数据的用户。([Demo](https://try.karakeep.app/signin), [Source Code](https://github.com/karakeep-app/karakeep)) `AGPL-3.0` `Docker`
* [LinkAce](https://www.linkace.org/) - 书签归档工具，支持自动备份到 Internet Archive、链接监控和完整的 REST API。可通过 Docker 安装，也可作为简单的 PHP 应用运行。([Demo](https://demo.linkace.org/guest/links), [Source Code](https://github.com/Kovah/LinkAce/)) `GPL-3.0` `Docker/PHP`
* [linkding](https://linkding.link/) - 简洁的书签管理工具，提供快速、清爽的 UI。可通过 Docker 轻松安装，也能运行在 Raspberry Pi 上。([Demo](https://demo.linkding.link/login/), [Source Code](https://github.com/sissbruecker/linkding)) `MIT` `Docker`
* [LinkWarden](https://linkwarden.app/) - 书签和网页归档管理器，用于保存有用的链接。([Source Code](https://github.com/linkwarden/linkwarden)) `MIT` `Docker/Nodejs`
* [NeonLink](https://github.com/AlexSciFier/neonlink) - 采用独特设计的书签服务，可通过 Docker 轻松安装。`MIT` `Docker`
* [Readeck](https://readeck.org/en/) - 保存你喜欢且希望永久留存的网页中的优质可读内容。可将其视为书签管理器和稍后阅读工具。([Source Code](https://codeberg.org/readeck/readeck), [Clients](https://codeberg.org/readeck/browser-extension)) `AGPL-3.0` `Go/Docker`
* [Servas](https://github.com/beromir/Servas) - 书签管理工具。支持使用标签、分组进行整理，并提供专门用于稍后访问的列表。支持多个用户和 2FA。提供适用于 Firefox 和 Chrome 的配套浏览器扩展。([Clients](https://github.com/beromir/Servas#browser-extensions)) `GPL-3.0` `Docker/Nodejs/PHP`
* [Shaarli](https://github.com/shaarli/Shaarli) - 个人书签和链接分享平台，极简、超快速且无需数据库。([Demo](https://demo.shaarli.org)) `Zlib` `PHP/deb`
* [Shiori](https://github.com/go-shiori/shiori) - 使用 Go 构建的简单书签管理器。`MIT` `Go/Docker`
* [Slash](https://github.com/yourselfhosted/slash) - 书签和链接分享平台。`GPL-3.0` `Docker`
* [SyncMarks](https://codeberg.org/Offerel/SyncMarks-Webapp) - 同步和管理来自 Edge、Firefox 和 Chromium 的浏览器书签。([Clients](https://codeberg.org/Offerel/SyncMarks-Extension)) `AGPL-3.0` `PHP`

### <a id="calendar--contacts"></a>日历与联系人

**[`^        back to top        ^`](#awesome-selfhosted)**

用于[电子日历](https://en.wikipedia.org/wiki/Calendaring_software)、[通讯录](https://en.wikipedia.org/wiki/Address_book)和[联系人管理](https://en.wikipedia.org/wiki/Contact_manager)的 [CalDAV](https://en.wikipedia.org/wiki/CalDAV) 和 [CardDAV](https://en.wikipedia.org/wiki/CardDAV) 协议服务器及 Web 客户端/界面。

*Related: [群件](#groupware)*

* [Baïkal](https://sabre.io/baikal/) - 基于 sabre/dav 的轻量级 CalDAV 和 CardDAV 服务器。([Source Code](https://github.com/sabre-io/Baikal)) `GPL-3.0` `PHP`
* [DAViCal](https://www.davical.org/) - 用于日历共享（CalDAV）的服务器，使用 PostgreSQL 数据库存储数据。([Source Code](https://gitlab.com/davical-project/davical)) `GPL-2.0` `PHP/deb`
* [Davis](https://github.com/tchapi/davis) - 基于 Symfony 5 和 Bootstrap 4、适用于 sabre/dav 的简洁、可通过 Docker 部署且完全支持翻译的管理界面，设计灵感主要来自 Baïkal。`MIT` `PHP`
* [Keeper.sh](https://keeper.sh/) - 日历同步工具，可通过 iCal/ICS 或 OAuth 在日历源和目标之间拉取及推送事件，并支持匿名化的忙闲状态事件。([Source Code](https://github.com/ridafkih/keeper.sh)) `AGPL-3.0` `Docker`
* [Manage My Damn Life](https://intri.in/manage-my-damn-life/) - Manage my Damn Life (MMDL) 是一个用于管理 CalDAV 任务和日历的前端。([Source Code](https://github.com/intri-in/manage-my-damn-life-nextjs)) `GPL-3.0` `Nodejs/Docker`
* [Radicale](https://radicale.org/) - 简单的日历和联系人服务器，管理开销极低。([Source Code](https://github.com/Kozea/Radicale)) `GPL-3.0` `Python/deb`
* [SabreDAV](https://sabre.io/) - CardDAV、CalDAV 和 WebDAV 框架及服务器。([Source Code](https://github.com/sabre-io/dav)) `MIT` `PHP`
* [Xandikos](https://github.com/jelmer/xandikos) - 基于 Git 仓库的 CardDAV 和 CalDAV 服务器，管理开销极低。`GPL-3.0` `Python/deb`

### <a id="communication---custom-communication-systems"></a>通信 - 自定义通信系统

**[`^        back to top        ^`](#awesome-selfhosted)**

[通信软件](https://en.wikipedia.org/wiki/Communication_software)，通过自定义协议在不同计算机或用户之间提供系统远程访问，并以文本、音频和/或视频格式交换文件和消息。

* [AnyCable](https://anycable.io/) - 用于通过 WebSockets、Server-sent events 等实现可靠双向通信的实时服务器。([Demo](https://demo.anycable.io), [Source Code](https://github.com/anycable/anycable)) `MIT` `Go/Docker`
* [Apprise](https://github.com/caronc/apprise) - Apprise 可向目前广泛使用的几乎所有主流通知服务发送通知，例如 Telegram、Discord、Slack、Amazon SNS、Gotify 等。`MIT` `Python/Docker/deb`
* [Centrifugo](https://centrifugal.dev/) - 与编程语言无关的实时消息服务器，支持 WebSocket 或 SockJS。([Demo](https://github.com/centrifugal/centrifugo#demo), [Source Code](https://github.com/centrifugal/centrifugo)) `MIT` `Go/Docker/K8S`
* [Chitchatter](https://chitchatter.im/) - 一款点对点聊天应用，无需服务器，采用去中心化设计，消息具有临时性。([Source Code](https://github.com/jeremyckahn/chitchatter)) `GPL-2.0` `Nodejs`
* [Conduit](https://conduit.rs/) - 基于 Matrix 构建的简单、快速且可靠的聊天服务器。([Source Code](https://gitlab.com/famedly/conduit)) `Apache-2.0` `Rust`
* [Continuwuity](https://continuwuity.org/) - 由社区驱动的 Matrix 家庭服务器，是 conduwuit 的延续版本，专注于改善用户体验和增加新功能（Conduit 的分支）。([Source Code](https://forgejo.ellis.link/continuwuation/continuwuity)) `Apache-2.0` `Rust/Docker/K8S/deb`
* [Databag](https://github.com/balzack/databag) - 面向 Web、iOS 和 Android 的联邦式端到端加密消息服务，支持文本、照片、视频，以及基于 WebRTC 的视频和语音通话。`Apache-2.0` `Docker`
* [Element](https://element.io) - 功能完备的 Matrix 客户端，支持 Web、iOS 和 Android。([Source Code](https://github.com/element-hq/element-web)) `Apache-2.0` `Nodejs`
* [Fluxer](https://fluxer.com) - 面向好友、群组和社区的即时消息与 VoIP 平台（Discord 的替代方案）。([Demo](https://fluxer.com), [Source Code](https://github.com/fluxerapp/fluxer), [Clients](https://github.com/awesome-fluxer/awesome-fluxer)) `AGPL-3.0` `Docker`
* [GlobaLeaks](https://www.globaleaks.org/) - 举报平台软件，让任何人都能轻松搭建和维护安全的举报平台。([Demo](https://demo.globaleaks.org), [Source Code](https://github.com/globaleaks/globaleaks-whistleblowing-software)) `AGPL-3.0` `Python/deb/Docker`
* [GNUnet](https://gnunet.org/) - 用于构建去中心化点对点网络的软件框架。([Source Code](https://gnunet.org/git/)) `GPL-3.0` `C`
* [Gotify](https://gotify.net/) - 提供 Android 和 CLI 客户端的通知服务器（PushBullet 的替代方案）。([Source Code](https://github.com/gotify/server), [Clients](https://github.com/gotify/android)) `MIT` `Go/Docker`
* [Hyphanet](https://hyphanet.org/) - 匿名共享文件、浏览和发布 freesite（只能通过 Hyphanet 访问的网站），以及在论坛中聊天。([Source Code](https://github.com/hyphanet/fred)) `GPL-2.0` `Java`
* [Jami](https://jami.net/) - 一个通用通信平台，致力于保护用户的隐私和自由。([Source Code](https://git.jami.net/savoirfairelinux?sort=latest_activity_desc\&filter=jami)) `GPL-3.0` `C++`
* [Live Helper Chat](https://livehelperchat.com/) - 为网站提供实时在线客服聊天功能。([Source Code](https://github.com/LiveHelperChat/livehelperchat)) `Apache-2.0` `PHP`
* [Mumble](https://wiki.mumble.info/wiki/Main_Page) - 低延迟、高音质的语音和文本聊天软件。([Source Code](https://github.com/mumble-voip/mumble), [Clients](https://wiki.mumble.info/wiki/3rd_Party_Applications)) `BSD-3-Clause` `C++/deb`
* [Notifo](https://github.com/notifo-io/notifo) - 多渠道通知服务器，支持 Email、移动推送、Web 推送、SMS、消息通知以及 JavaScript 插件。`MIT` `C#`
* [Novu](https://novu.co/) - 面向开发者的通知基础设施。([Source Code](https://github.com/novuhq/novu/)) `MIT` `Docker/Nodejs`
* [ntfy](https://ntfy.sh/) - 通过 HTTP PUT/POST 向手机或桌面设备发送推送通知，并提供 Android 应用、CLI 和 Web 应用，类似于 Pushover 和 Gotify。([Demo](https://ntfy.sh/app), [Source Code](https://github.com/binwiederhier/ntfy), [Clients](https://github.com/binwiederhier/ntfy-android)) `Apache-2.0/GPL-2.0` `Go/Docker/K8S`
* [One Time Secret](https://docs.onetimesecret.com) - 通过阅后即焚链接安全地共享敏感信息，每个链接只能查看一次。([Demo](https://onetimesecret.com), [Source Code](https://github.com/onetimesecret/onetimesecret)) `MIT` `Docker/Ruby/Nodejs`
* [OpenWA](https://www.open-wa.org) `⚠` - WhatsApp API 网关，将消息功能封装为 REST 接口，并提供 Web 管理面板、多账户会话和 Webhook 事件（WhatsApp Business API 服务提供商的替代方案）。([Source Code](https://github.com/rmyndharis/OpenWA), [Clients](https://github.com/rmyndharis/OpenWA-plugins)) `MIT` `Docker`
* [OTS](https://ots.fyi/) - 一次性机密信息共享平台，在浏览器中使用 256 位对称 AES 加密。([Source Code](https://github.com/Luzifer/ots)) `Apache-2.0` `Go`
* [PushBits](https://github.com/pushbits/server) - 通过 Matrix 中继推送通知的通知服务器，类似于 PushBullet 和 Gotify。`ISC` `Go`
* [RetroShare](https://retroshare.cc) - 安全的去中心化通信系统，提供去中心化聊天、论坛、消息传递和文件传输功能。([Source Code](https://github.com/RetroShare/RetroShare)) `GPL-2.0` `C++`
* [Rocket.Chat](https://rocket.chat/) - 将数据保护放在首位的通信平台（Gitter.im 和 Slack 的替代方案）。([Source Code](https://github.com/RocketChat/Rocket.Chat)) `MIT` `Nodejs/Docker/K8S`
* [SAMA](https://samacloud.io) - 面向 Web 和移动应用的聊天服务器，内置集群和推送通知功能。([Demo](https://app.samacloud.io/demo), [Source Code](https://github.com/SAMA-Communications/sama-server), [Clients](https://github.com/SAMA-Communications/sama-client)) `GPL-3.0` `Nodejs/Docker`
* [Screego](https://screego.net) - 一款简单易用的工具，可通过 Web 浏览器快速向一个或多个人共享屏幕。([Demo](https://app.screego.net/), [Source Code](https://github.com/screego/server)) `GPL-3.0` `Docker/Go`
* [Shhh](https://github.com/smallwat3r/shhh) - 避免在电子邮件或聊天记录中泄露机密信息，通过带有密码短语和有效期限制的安全链接共享机密。`MIT` `Python`
* [SimpleX Chat](https://github.com/simplex-chat/simplex-chat) - 注重隐私和安全的聊天及应用平台，现已支持双棘轮端到端加密（E2E）。`AGPL-3.0` `Haskell`
* [Spectrum 2](https://spectrum.im/) - 即时消息传输服务。即使用户使用不同的即时消息网络，也能通过它相互聊天。([Source Code](https://github.com/SpectrumIM/spectrum2)) `GPL-3.0` `C++`
* [Stoat](https://stoat.chat/) - 一款以用户为先、采用现代 Web 技术构建的聊天平台。([Source Code](https://github.com/stoatchat/self-hosted)) `AGPL-3.0/MIT` `Rust`
* [Synapse](https://element-hq.github.io/synapse/latest/index.html) - Matrix 服务器。Matrix 是一种用于去中心化、持久化通信的开放标准。([Source Code](https://github.com/element-hq/synapse)) `Apache-2.0` `Python/deb`
* [Tiledesk](https://tiledesk.com) - 一体化客户互动平台，覆盖从潜在客户开发到售后服务的完整流程，支持通过 WhatsApp 或网站与客户互动。提供全渠道实时客服和 AI 驱动的聊天机器人（Intercom、Zendesk 和 Tawk.to 的替代方案）。([Source Code](https://github.com/Tiledesk/tiledesk)) `MIT` `Docker/K8S`
* [Tinode](https://github.com/tinode) - 即时消息平台。后端使用 Go 开发。客户端包括 Swift iOS、Java Android、JS Web 应用和可脚本化的命令行客户端；同时支持聊天机器人。([Demo](https://sandbox.tinode.co/), [Source Code](https://github.com/tinode/chat), [Clients](https://github.com/tinode/webapp)) `GPL-3.0` `Go`
* [Tox](https://tox.chat/) - 分布式安全即时通信软件，支持语音和视频聊天。([Source Code](https://github.com/TokTok/c-toxcore)) `GPL-3.0` `C`
* [Tuwunel](https://tuwunel.chat) - 面向 Matrix 的高性能、功能丰富的聊天服务器，也是 conduwuit 的后继项目（Conduit 的分支）。([Demo](https://try.tuwunel.chat/), [Source Code](https://github.com/matrix-construct/tuwunel)) `Apache-2.0` `deb/Docker/Nix/Rust`
* [Typebot](https://typebot.io) - 对话式应用构建工具（Typeform 和 Landbot 的替代方案）。([Source Code](https://github.com/baptisteArno/typebot.io)) `AGPL-3.0` `Docker`
* [WBO](https://github.com/lovasoa/whitebophir) - 在线白板，支持多人实时协作编辑图表、绘图和笔记。([Demo](https://wbo.ophir.dev/)) `AGPL-3.0` `Nodejs/Docker`
* [Zulip](https://zulip.org) - 功能强大的群组聊天应用。([Source Code](https://github.com/zulip/zulip)) `Apache-2.0` `Python`

### <a id="communication---email---complete-solutions"></a>通信 - 电子邮件 - 完整解决方案

**[`^        back to top        ^`](#awesome-selfhosted)**

简单部署电子邮件服务器，例如适合经验不足或希望快速完成配置的管理员。

* [AnonAddy](https://anonaddy.com) - 用于创建别名的电子邮件转发服务。([源代码](https://github.com/anonaddy/anonaddy)) `MIT` `PHP/Docker`
* [b1gMail](https://www.b1gmail.eu) - 完整的电子邮件解决方案，可在任何支持 PHP 和 MariaDB 的 Web 空间上运行。支持 POP3 全收件箱（catch-all mailbox），也可以与 Postfix 或 b1gMailServer 集成，适用于自行运行服务器的场景。([源代码](https://codeberg.org/b1gMail/b1gMail), [客户端](https://www.b1gmail.eu/en/start/addon-b1gmailserver/)) `GPL-2.0` `PHP`
* [DebOps](https://docs.debops.org/) - 将基于 Debian 的数据中心装入一个软件包。提供一组通用的 Ansible 角色，可用于管理 Debian 或 Ubuntu 主机。([源代码](https://github.com/debops/debops)) `GPL-3.0` `Ansible/Python`
* [docker-mailserver](https://docker-mailserver.github.io/docker-mailserver/edge/) - 可在容器中运行的简单、适用于生产环境的全栈邮件服务器（SMTP、IMAP、LDAP、反垃圾邮件、杀毒等）。仅使用配置文件，无需 SQL 数据库。([源代码](https://github.com/docker-mailserver/docker-mailserver)) `MIT` `Docker`
* [Inboxen](https://inboxen.org) - 允许你拥有无限数量的唯一收件箱。([源代码](https://codeberg.org/Inboxen/Inboxen)) `GPL-3.0` `Python`
* [iRedMail](https://www.iredmail.org/) - 基于 Postfix 和 Dovecot 的功能完整的邮件服务器解决方案。([源代码](https://github.com/iredmail/iRedMail)) `GPL-3.0` `Shell`
* [Maddy Mail Server](https://maddy.email/) - 一体化邮件服务器，实现了 SMTP（包括 MTA 和 MX）和 IMAP。通过单个守护进程取代 Postfix、Dovecot、OpenDKIM、OpenSPF 和 OpenDMARC。([源代码](https://github.com/foxcpp/maddy)) `GPL-3.0` `Go`
* [Mail-in-a-Box](https://mailinabox.email/) - 只需一条命令，即可将任意 Ubuntu 服务器转换为功能完整的邮件服务器。([源代码](https://github.com/mail-in-a-box/mailinabox)) `CC0-1.0` `Shell`
* [Mailcow](https://mailcow.email/) - 基于 Dovecot、Postfix 和其他软件的邮件服务器套件，提供现代化的 Web 管理界面。([源代码](https://github.com/mailcow/mailcow-dockerized)) `GPL-3.0` `Docker/PHP`
* [Mailu](https://mailu.io/) - 由一组 Docker 镜像组成的简单且功能完整的邮件服务器。([源代码](https://github.com/Mailu/Mailu)) `MIT` `Docker/Python`
* [Modoboa](https://modoboa.org/en/) - 邮件托管与管理平台，包含现代化且简洁的 Web 用户界面。([源代码](https://github.com/modoboa/modoboa)) `ISC` `Python`
* [Mox](https://www.xmox.nl/) - 完整的电子邮件解决方案，支持 IMAP4、SMTP、SPF、DKIM、DMARC、MTA-STS、DANE 和 DNSSEC，提供基于信誉和内容的垃圾邮件过滤、国际化（IDNA）、通过 ACME 和 Let's Encrypt 自动配置 TLS、账户自动配置以及 Web 邮件功能。([源代码](https://github.com/mjl-/mox)) `MIT` `Go`
* [Postal](https://docs.postalserver.io/) - 功能完整的邮件服务器，供网站和 Web 服务器使用。([源代码](https://github.com/postalserver/postal)) `MIT` `Docker/Ruby`
* [Simple NixOS Mailserver](https://gitlab.com/simple-nixos-mailserver/nixos-mailserver) - 利用 Nix 生态系统构建的完整邮件服务器解决方案。`GPL-3.0` `Nix`
* [SimpleLogin](https://simplelogin.io) - 用于保护电子邮件地址的邮箱别名解决方案，提供浏览器扩展和移动应用。([源代码](https://github.com/simple-login/app)) `MIT` `Docker/Python`
* [Stalwart Mail Server](https://stalw.art) - 一体化邮件服务器，支持 JMAP、IMAP4 和 SMTP，并提供丰富的现代功能。([源代码](https://github.com/stalwartlabs/stalwart)) `AGPL-3.0` `Rust/Docker`
* [wildduck](https://wildduck.email/) - 可扩展且不存在单点故障（SPOF）的 IMAP/POP3 邮件服务器。([源代码](https://github.com/zone-eu/wildduck)) `EUPL-1.2` `Nodejs/Docker`

### <a id="communication---email---mail-delivery-agents"></a>通信 - 电子邮件 - 邮件投递代理

**[`^        back to top        ^`](#awesome-selfhosted)**

[邮件投递代理](https://en.wikipedia.org/wiki/Message_delivery_agent)（MDA）- [IMAP](https://en.wikipedia.org/wiki/Internet_Message_Access_Protocol)/[POP3](https://en.wikipedia.org/wiki/Post_Office_Protocol) 服务器软件。

* [Cyrus IMAP](https://www.cyrusimap.org/) - 提供电子邮件（IMAP/POP3）、联系人和日历服务的服务器。([源代码](https://github.com/cyrusimap/cyrus-imapd)) `BSD-3-Clause-Attribution` `C`
* [DavMail](https://davmail.sourceforge.net/) `⚠` - POP/IMAP/SMTP/CalDAV/CardDAV/LDAP Exchange 网关，允许用户通过 Outlook Web Access，从互联网或防火墙后连接 Exchange 服务器，并使用任意邮件或日历客户端。([源代码](https://github.com/mguessan/davmail)) `GPL-2.0` `Java`
* [Dovecot](https://www.dovecot.org/) - 主要以安全性为设计重点的 IMAP 和 POP3 服务器。([源代码](https://github.com/dovecot/core)) `MIT/LGPL-2.1` `C/deb`

### <a id="communication---email---mail-transfer-agents"></a>通信 - 电子邮件 - 邮件传输代理

**[`^        back to top        ^`](#awesome-selfhosted)**

[邮件传输代理](https://en.wikipedia.org/wiki/Message_transfer_agent)（MTA）- [SMTP](https://en.wikipedia.org/wiki/Simple_Mail_Transfer_Protocol) 服务器。

* [chasquid](https://blitiri.com.ar/p/chasquid/) - 专注于简洁性、安全性和易用性的 SMTP（电子邮件）服务器。([源代码](https://blitiri.com.ar/git/r/chasquid/)) `Apache-2.0` `Go`
* [Courier MTA](https://www.courier-mta.org/) - 快速、可扩展的企业级邮件和群件服务器，提供 ESMTP、IMAP、POP3、Web 邮件、邮件列表以及基本的 Web 日历和日程安排服务。([源代码](https://www.courier-mta.org/repo.html)) `GPL-3.0` `C/deb`
* [DragonFly](https://github.com/corecode/dma) - 适用于家庭和办公室的小型 MTA，可在 Linux 和 FreeBSD 上运行。`BSD-3-Clause` `C`
* [EmailRelay](https://emailrelay.sourceforge.net/) - 适用于 Windows 和 Linux 的轻量级 SMTP 和 POP3 服务器，配置简单。([源代码](https://sourceforge.net/p/emailrelay/code/HEAD/tree/)) `GPL-3.0` `C++`
* [Exim](https://www.exim.org/) - 由剑桥大学开发的邮件传输代理（MTA）。([源代码](https://git.exim.org/exim.git)) `GPL-3.0` `C/deb`
* [Haraka](https://haraka.github.io/) - 快速、高度可扩展、事件驱动的 SMTP 服务器。([源代码](https://github.com/haraka/Haraka)) `MIT` `Nodejs`
* [OpenSMTPD](https://opensmtpd.org/) - OpenBSD 项目推出的安全 SMTP 服务器实现。([源代码](https://github.com/OpenSMTPD/OpenSMTPD/)) `ISC` `C/deb`
* [Postfix](http://www.postfix.org/) - 快速、易于管理且安全的 Sendmail 替代品。`IPL-1.0` `C/deb`
* [Sendmail](https://www.proofpoint.com/us/products/email-protection/open-source-email-solution) - 邮件传输代理（MTA）。`Sendmail` `C/deb`

### <a id="communication---email---mailing-lists-and-newsletters"></a>通信 - 电子邮件 - 邮件列表和新闻通讯

**[`^        back to top        ^`](#awesome-selfhosted)**

[邮件列表](https://en.wikipedia.org/wiki/Mailing_list)服务器和群发邮件软件 - 向多个收件人发送同一封邮件。

*Related: [客户关系管理（CRM）](#customer-relationship-management-crm)*

* [HyperKitty](https://wiki.list.org/HyperKitty) - 访问 GNU Mailman v3 邮件归档。([演示](https://lists.mailman3.org/)，[源代码](https://gitlab.com/mailman/hyperkitty)) `GPL-3.0` `Python`
* [Keila](https://www.keila.io) - 可靠且易于使用的新闻邮件工具（Mailchimp 和 Sendinblue 的替代方案）。([演示](https://app.keila.io)，[源代码](https://github.com/pentacent/keila)) `AGPL-3.0` `Docker`
* [Listmonk](https://listmonk.app/) - 高性能新闻邮件和邮件列表管理器，配备现代化仪表盘。([演示](https://demo.listmonk.app/)，[源代码](https://github.com/knadh/listmonk)) `AGPL-3.0` `Go/Docker`
* [Mailman](https://www.list.org/) - 管理电子邮件讨论组和电子新闻邮件列表。([源代码](https://gitlab.com/mailman/)) `GPL-3.0` `Python`
* [Mautic](https://www.mautic.org/) - 营销自动化软件（支持电子邮件、社交媒体等渠道）。([源代码](https://github.com/mautic/mautic)) `GPL-3.0` `PHP`
* [mlmmj](https://mlmmj.org/) - 让邮件列表管理变得轻松愉快。([源代码](https://codeberg.org/mlmmj/mlmmj)) `MIT` `C`
* [phpList](https://www.phplist.org) - 新闻邮件和电子邮件营销工具，提供订阅者、退信及插件的高级管理功能。([源代码](https://github.com/phpList/phplist3)) `AGPL-3.0` `PHP`
* [Postorius](https://docs.mailman3.org/projects/postorius/en/latest/) - 用于访问 GNU Mailman 的 Web 用户界面。([源代码](https://gitlab.com/mailman/postorius/)) `GPL-3.0` `Python`
* [Schleuder](https://schleuder.nadir.org/) - 支持 GPG 的邮件列表管理器，具备邮件重新发送功能。([源代码](https://0xacab.org/schleuder/schleuder/tree/master)) `GPL-3.0` `Ruby`
* [Sympa](https://www.sympa.community/) - 邮件列表管理器。([源代码](https://github.com/sympa-community/sympa)) `GPL-2.0` `Perl`

### <a id="communication---email---webmail-clients"></a>通信 - 电子邮件 - Webmail 客户端

**[`^        back to top        ^`](#awesome-selfhosted)**

[Webmail](https://en.wikipedia.org/wiki/Webmail) 客户端。

* [Cypht](https://cypht.org) - 电子邮件账户的 Feed 阅读器。([源代码](https://github.com/cypht-org/cypht)) `LGPL-2.1` `PHP`
* [Roundcube](https://roundcube.net) - 基于浏览器的 IMAP 客户端，具有类似桌面应用程序的用户界面。([源代码](https://github.com/roundcube/roundcubemail)) `GPL-3.0` `PHP/deb`
* [SnappyMail](https://github.com/the-djmaze/snappymail) - 简洁、现代、轻量且快速的 Web 邮件客户端（RainLoop 的分支）。`AGPL-3.0` `PHP`
* [SquirrelMail](https://squirrelmail.org) - 另一款基于浏览器的 IMAP 客户端。([源代码](https://sourceforge.net/p/squirrelmail/code/HEAD/tree/)) `GPL-2.0` `PHP`

### <a id="communication---irc"></a>通信 - IRC

**[`^        back to top        ^`](#awesome-selfhosted)**

[IRC](https://en.wikipedia.org/wiki/Internet_Relay_Chat) 通信软件。

* [Ergo](https://ergo.chat/) - 使用 Go 编写的现代 IRCv3 服务器，集成了 ircd、服务框架和 bouncer 的功能。([源代码](https://github.com/ergochat/ergo)) `MIT` `Go/Docker`
* [Glowing Bear](https://github.com/glowing-bear/glowing-bear) - WeeChat 的 Web 前端。([演示](https://www.glowing-bear.org)) `GPL-3.0` `Nodejs`
* [InspIRCd](https://www.inspircd.org/) - 使用 C++ 编写的模块化 IRC 服务器，支持 Linux、BSD、Windows 和 macOS。([源代码](https://github.com/inspircd/inspircd)) `GPL-2.0` `C++/Docker`
* [Kiwi IRC](https://kiwiirc.com/) - 支持主题定制的响应式 Web IRC 客户端。([演示](https://kiwiirc.com/nextclient/)，[源代码](https://github.com/kiwiirc/kiwiirc)) `Apache-2.0` `Nodejs`
* [ngircd](https://ngircd.barton.de/) - 适用于小型或私有网络的轻量级、可移植 Internet Relay Chat 服务器。([源代码](https://github.com/ngircd/ngircd)) `GPL-2.0` `C/deb`
* [Quassel IRC](https://quassel-irc.org/) - 分布式 IRC 客户端，支持一个或多个客户端连接到中央核心，也可以随时断开连接。([源代码](https://github.com/quassel/quassel)) `GPL-2.0` `C++`
* [Robust IRC](https://robustirc.net/) - 无网络分裂的 IRC。基于 RobustSession 协议的分布式 IRC 服务器。([源代码](https://github.com/robustirc/robustirc)) `BSD-3-Clause` `Go`
* [The Lounge](https://thelounge.chat/) - Web IRC 客户端。([演示](https://demo.thelounge.chat/)，[源代码](https://github.com/thelounge/thelounge)) `MIT` `Nodejs/Docker`
* [UnrealIRCd](https://www.unrealircd.org/) - 使用 C 编写的模块化、高级且高度可配置的 IRC 服务器，支持 Linux、BSD、Windows 和 macOS。([源代码](https://github.com/unrealircd/unrealircd)) `GPL-2.0` `C`
* [Weechat](https://weechat.org/) - 快速、轻量且可扩展的聊天客户端。([源代码](https://github.com/weechat/weechat)) `GPL-3.0` `C/Docker/deb`
* [ZNC](https://wiki.znc.in/ZNC) - 高级 IRC bouncer。([源代码](https://github.com/znc/znc)) `Apache-2.0` `C++/deb`

### <a id="communication---sip"></a>通信 - SIP

**[`^        back to top        ^`](#awesome-selfhosted)**

[SIP](https://en.wikipedia.org/wiki/Session_Initiation_Protocol)/[IPBX](https://en.wikipedia.org/wiki/IP_PBX) 电话通信软件。

* [Asterisk](https://www.asterisk.org/) - 易于使用且功能强大的 IP PBX 系统、VoIP 网关和会议服务器。([源代码](https://github.com/asterisk/asterisk)) `GPL-2.0` `C/deb`
* [Flexisip](https://www.linphone.org/en/flexisip-sip-server/) - 完整、模块化且可扩展的 SIP 服务器，内置推送网关，可在需要通过推送通知接收信息的移动设备平台上，将 SIP 来电或短信送达设备，即使应用未在前台运行也能正常接收。([源代码](https://github.com/BelledonneCommunications/flexisip)) `AGPL-3.0` `C/Docker`
* [Freepbx](https://www.freepbx.org) - 基于 Web 的 GUI，用于控制和管理 Asterisk。([源代码](https://git.freepbx.org/projects/FREEPBX)) `GPL-2.0` `PHP`
* [FreeSWITCH](https://freeswitch.org/) - 可扩展的跨平台电话通信平台。([源代码](https://github.com/signalwire/freeswitch)) `MPL-2.0` `C`
* [FusionPBX](https://www.fusionpbx.com/) - 用于名为 FreeSWITCH 的多平台语音交换系统的 Web 界面。([源代码](https://github.com/fusionpbx/fusionpbx)) `MPL-1.1` `PHP`
* [Kamailio](https://www.kamailio.org/w/) - 模块化 SIP 服务器（注册服务器/代理/路由器等）。([源代码](https://github.com/kamailio/kamailio)) `GPL-2.0` `C/deb`
* [openSIPS](https://opensips.org/) - 用于语音、视频、即时消息、在线状态及其他 SIP 扩展的 SIP 代理服务器。([源代码](https://github.com/OpenSIPS/opensips)) `GPL-2.0` `C`
* [Routr](https://routr.io) - 轻量级 SIP 代理、位置服务器和注册服务器，用于构建可靠且可扩展的 SIP 基础设施。([源代码](https://github.com/fonoster/routr)) `MIT` `Docker/K8S`
* [SIP3](https://sip3.io/) - VoIP 故障排查与监控平台。([演示](https://demo.sip3.io)，[源代码](https://github.com/sip3io/)) `Apache-2.0` `Java`
* [SIPCAPTURE Homer](https://www.sipcapture.org/) - 用于 VoIP 通话的故障排查与监控。([源代码](https://github.com/sipcapture/homer)) `AGPL-3.0` `Nodejs/Go/Docker`
* [Wazo](https://wazo-platform.org/) - 基于 Asterisk 构建的全功能 IPBX 解决方案，集成了 Web 管理界面和 RESTful API。([源代码](https://github.com/wazo-platform)) `GPL-3.0` `Python`
* [Yeti-Switch](https://yeti-switch.org/) - 运营商级 Class 4 软交换（SBC），集成计费和路由引擎以及 REST API。([演示](https://demo.yeti-switch.org/)，[源代码](https://github.com/yeti-switch)) `GPL-2.0` `C++/Ruby`

### <a id="communication---social-networks-and-forums"></a>通信 - 社交网络和论坛

**[`^        back to top        ^`](#awesome-selfhosted)**

[社交网络](https://en.wikipedia.org/wiki/Social_networking_service)和[论坛](https://en.wikipedia.org/wiki/Internet_forum)软件。

* * [Akkoma](https://akkoma.social/) - 支持与 Mastodon、GNU social 和 ActivityPub 互通的联邦式微博服务器。([Source Code](https://akkoma.dev/AkkomaGang/akkoma)) `AGPL-3.0` `Elixir/Docker`
* * [Answer](https://answer.apache.org) - 基于知识共享的社区软件。可用于快速构建问答社区，满足产品技术支持、客户支持、用户交流等需求。([Source Code](https://github.com/apache/answer)) `Apache-2.0` `Docker/Go`
* * [Artalk](https://artalk.js.org/) - 使用 Golang 构建的评论系统，提供轻量且高度可定制的解决方案，可为网站添加评论功能。([Source Code](https://github.com/ArtalkJS/Artalk)) `MIT` `Go/Docker`
* * [AsmBB](https://board.asm32.info) - 使用 ASM 编写、由 SQLite 驱动的高性能论坛引擎。([Source Code](https://asm32.info/fossil/asmbb/index)) `EUPL-1.2` `Assembly`
* * [BuddyPress](https://buddypress.org/about/) - 功能强大的插件，可为基于 WordPress.org 的网站添加社交网络功能，使其不再局限于博客，包括用户个人资料、动态流、用户群组等。([Source Code](https://github.com/buddypress/BuddyPress)) `GPL-2.0` `PHP`
* * [Coral](https://coralproject.net/) - Vox Media 推出的更优质的评论体验。([Source Code](https://github.com/coralproject/talk)) `Apache-2.0` `Docker/Nodejs`
* * [diaspora\*](https://diasporafoundation.org/) - 分布式社交网络服务器。([Source Code](https://github.com/diaspora/diaspora)) `AGPL-3.0` `Ruby`
* * [Discourse](https://www.discourse.org/) - 基于 Ruby 和 JS 构建的高级论坛及社区解决方案。([Demo](https://try.discourse.org/), [Source Code](https://github.com/discourse/discourse)) `GPL-2.0` `Docker`
* * [Elgg](https://elgg.org/) - 功能强大的社交网络引擎。([Source Code](https://github.com/Elgg/Elgg)) `GPL-2.0` `PHP`
* * [Enigma 1/2 BBS](https://nuskooler.github.io/enigma-bbs/) - 现代化的多平台 BBS 引擎，支持不限数量的"呼入用户"以及传统 DOS 门游戏。([Source Code](https://github.com/NuSkooler/enigma-bbs)) `BSD-2-Clause` `Shell/Docker/Nodejs`
* * [Flarum](https://flarum.org) - 简洁易用的论坛软件。新一代论坛解决方案，让在线讨论重新变得有趣。([Source Code](https://github.com/flarum/flarum)) `MIT` `PHP`
* * [Friendica](https://friendi.ca/) - 社交通信服务器。([Source Code](https://github.com/friendica/friendica)) `AGPL-3.0` `PHP`
* * [GoToSocial](https://docs.gotosocial.org/en/latest/) - 基于 ActivityPub 的联邦式社交网络服务器，实现了 Mastodon 客户端 API。([Source Code](https://codeberg.org/superseriousbusiness/gotosocial)) `AGPL-3.0` `Docker/Go`
* * [Habitat](https://gethabitat.org/) - 本地社区平台。([Source Code](https://github.com/carlnewton/habitat)) `AGPL-3.0` `Docker`
* * [Hatsu](https://hatsu.cli.rs/) - 代表静态网站与 Fediverse 交互的桥接工具。([Source Code](https://github.com/importantimport/hatsu)) `AGPL-3.0` `Docker/Rust`
* * [Hubzilla](https://hubzilla.org) - 集去中心化身份、隐私保护、内容发布、共享、云存储以及通信和社交功能于一体的平台。([Source Code](https://framagit.org/hubzilla/core)) `MIT` `PHP`
* * [HumHub](https://www.humhub.org/) - 灵活的私有社交网络构建套件。([Source Code](https://github.com/humhub/humhub)) `AGPL-3.0` `PHP`
* * [Iceshrimp.NET](https://iceshrimp.net) - 通过 ActivityPub 进行通信的联邦式微博服务器。([Source Code](https://iceshrimp.dev/iceshrimp/iceshrimp.net)) `EUPL-1.2` `.NET/C#/Docker`
* * [Isso](https://isso-comments.de/) - 使用 Python 和 Javascript 编写的轻量级评论服务器，旨在作为 Disqus 的即插即用替代方案。([Source Code](https://github.com/isso-comments/isso)) `MIT` `Python/Docker`
* * [Lemmy](https://join-lemmy.org/) - Fediverse 的链接聚合平台（Reddit 的替代方案）。([Source Code](https://github.com/LemmyNet/lemmy)) `AGPL-3.0` `Docker/Rust`
* * [Loomio](https://www.loomio.org/) - 协作式决策工具，让任何人都能轻松参与影响自己的决策。([Source Code](https://github.com/loomio/loomio)) `AGPL-3.0` `Docker`
* * [Mastodon](https://joinmastodon.org/) - 联邦式微博服务器。([Source Code](https://github.com/mastodon/mastodon), [Clients](https://github.com/hyperupcall/awesome-mastodon)) `AGPL-3.0` `Ruby`
* * [Misago](https://misago-project.org/) - 功能完善的现代化论坛应用，具有快速、可扩展和响应式等特点。([Source Code](https://github.com/rafalp/Misago)) `GPL-2.0` `Docker`
* * [Misskey](https://misskey.io/) - 面向 Fediverse 的去中心化类应用微博服务器及社交网络服务（SNS），采用与 GNU social 和 Mastodon 相同的 ActivityPub 协议。([Source Code](https://github.com/misskey-dev/misskey)) `AGPL-3.0` `Nodejs/Docker`
* * [Movim](https://movim.eu/) - 基于 XMPP 构建的现代化联邦式社交网络，提供功能完善的群组聊天、订阅和微博功能。([Source Code](https://github.com/movim/movim)) `AGPL-3.0` `PHP/Docker`
* * [MyBB](https://mybb.com/) - 免费且可扩展的论坛软件包。([Source Code](https://github.com/mybb/mybb)) `LGPL-3.0` `PHP`
* * [NodeBB](https://nodebb.org/) - 面向现代 Web 构建的论坛软件。([Demo](https://try.nodebb.org/), [Source Code](https://github.com/NodeBB/NodeBB)) `GPL-3.0` `Nodejs/Docker`
* * [OSSN](https://www.opensource-socialnetwork.org/) - 社交网络软件，可用于搭建社交网站，帮助成员与拥有相似职业或个人兴趣的人建立社交关系。([Source Code](https://github.com/opensource-socialnetwork/opensource-socialnetwork)) `CAL-1.0` `PHP`
* * [phpBB](https://www.phpbb.com/) - 传统平面式论坛软件解决方案，可用于与群组成员保持联系，也可作为整个网站的基础。([Source Code](https://github.com/phpbb/phpbb)) `GPL-2.0` `PHP`
* * [PieFed](https://join.piefed.social) - Fediverse 的链接聚合平台及 Reddit 克隆项目（Reddit 的替代方案）。([Demo](https://piefed.social), [Source Code](https://codeberg.org/rimu/pyfedi)) `AGPL-3.0` `Python/Docker`
* * [PixelFed](https://pixelfed.social) - 基于 ActivityPub 联邦机制的注重伦理的照片分享平台（Instagram 的替代方案）。([Source Code](https://github.com/pixelfed/pixelfed)) `AGPL-3.0` `PHP`
* * [Pleroma](https://pleroma.social) - 联邦式微博服务器，兼容 Mastodon、GNU social 和 ActivityPub。([Source Code](https://git.pleroma.social/pleroma/pleroma)) `AGPL-3.0` `Elixir`
* * [qpixel](https://codidact.com/) - 基于问答的社区知识共享软件。([Source Code](https://github.com/codidact/qpixel)) `AGPL-3.0` `Ruby`
* * [Redlib](https://github.com/redlib-org/redlib) `⚠` - Reddit 的注重隐私的替代前端，最初源自 Libreddit。`AGPL-3.0` `Rust`
* * [remark42](https://remark42.com/) - 轻量、简洁且不会跟踪用户的评论引擎。可嵌入博客、文章或任何读者需要发表评论的地方。([Demo](https://remark42.com/demo/), [Source Code](https://github.com/umputun/remark42)) `MIT` `Docker/Go`
* * [Scoold](https://scoold.com) - 打包在 JAR 中的 Stack Overflow。面向企业的问答平台，支持全文搜索、SAML、LDAP 集成和社交账号登录。([Demo](https://live.scoold.com), [Source Code](https://github.com/Erudika/scoold)) `Apache-2.0` `Java/Docker/K8S`
* * [Simple Machines Forum](https://www.simplemachines.org/) - 免费的专业级软件包，可让你在几分钟内搭建自己的在线社区。([Source Code](https://github.com/SimpleMachines/SMF)) `BSD-3-Clause` `PHP`
* * [Socialhome](https://socialhome.network) - 联邦式去中心化个人资料构建工具和社交网络引擎。([Demo](https://socialhome.network/), [Source Code](https://github.com/jaywink/socialhome)) `AGPL-3.0` `Docker/Python`
* * [Talkyard](https://www.talkyard.io/) - 创建社区，让用户提出想法并获得问题解答，还能开展友好、开放式的讨论和聊天。融合了 Slack、StackOverflow、Discourse、Reddit 和 Disqus 的特点。([Demo](https://www.talkyard.io/forum/latest), [Source Code](https://github.com/debiki/talkyard)) `AGPL-3.0` `Docker/Scala`
* * [yarn.social](https://yarn.social) - 类似 Twitter™ 的去中心化短消息平台。无广告、无跟踪，内容归你，数据由你掌控。([Source Code](https://git.mills.io/yarnsocial/yarn)) `MIT` `Go`

### <a id="communication---video-conferencing"></a>通信 - 视频会议

**[`^        back to top        ^`](#awesome-selfhosted)**

[视频/网络会议](https://en.wikipedia.org/wiki/Web_conferencing)工具和软件。

*Related: [会议管理](#conference-management)*

* [BigBlueButton](https://bigbluebutton.org/) - 支持实时共享音频、视频、幻灯片（带有白板控制功能）、聊天内容和屏幕。教师可以通过投票、表情符号和分组讨论室与远程学生互动。([Source Code](https://github.com/bigbluebutton/bigbluebutton)) `LGPL-3.0` `Java`
* [Galene](https://galene.org/) - 易于部署且服务器资源需求适中的视频会议服务器。([Source Code](https://github.com/jech/galene)) `MIT` `Go`
* [Janus](https://janus.conf.meetecho.com/) - 通用、轻量且精简的 WebRTC 服务器。([Demo](https://janus.conf.meetecho.com/demos/), [Source Code](https://github.com/meetecho/janus-gateway)) `GPL-3.0` `C`
* [Jitsi Meet](https://jitsi.org/Projects/JitsiMeet) - 基于 WebRTC 的应用，使用 Jitsi Videobridge 提供高质量、可扩展的视频会议服务。([Demo](https://meet.jit.si), [Source Code](https://github.com/jitsi/jitsi-meet)) `Apache-2.0` `Nodejs/Docker/deb`
* [Jitsi Video Bridge](https://jitsi.org/Projects/JitsiVideobridge) - 兼容 WebRTC 的选择性转发单元（SFU），支持多用户视频通信。([Source Code](https://github.com/jitsi/jitsi-videobridge)) `Apache-2.0` `Java/deb`
* [MiroTalk C2C](https://c2c.mirotalk.com) - 实时摄像头对摄像头视频通话和屏幕共享，采用端到端加密，只需简单的 iframe 即可嵌入任何网站。([Source Code](https://github.com/miroslavpejic85/mirotalkc2c)) `AGPL-3.0` `Nodejs/Docker`
* [MiroTalk P2P](https://p2p.mirotalk.com) - 简单、安全、快速的实时视频会议，支持最高 4K 分辨率和 60fps，兼容所有浏览器和平台。([Demo](https://p2p.mirotalk.com/newcall), [Source Code](https://github.com/miroslavpejic85/mirotalk)) `AGPL-3.0` `Nodejs/Docker`
* [MiroTalk SFU](https://sfu.mirotalk.com) - 简单、安全且可扩展的实时视频会议，支持最高 4K 分辨率，兼容所有浏览器和平台。([Demo](https://sfu.mirotalk.com/newroom), [Source Code](https://github.com/miroslavpejic85/mirotalksfu)) `AGPL-3.0` `Nodejs/Docker`
* [plugNmeet](https://www.plugnmeet.org/) - 可扩展的高性能网络会议系统。([Demo](https://demo.plugnmeet.com/login.html), [Source Code](https://github.com/mynaparrot/plugNmeet-server)) `MIT` `Docker/Go`

### <a id="communication---xmpp---servers"></a>通信 - XMPP - 服务器

**[`^        back to top        ^`](#awesome-selfhosted)**

[可扩展消息与状态协议](https://en.wikipedia.org/wiki/XMPP)服务器。

* [ejabberd](https://www.ejabberd.im/) - XMPP 即时消息服务器。([Source Code](https://github.com/processone/ejabberd)) `GPL-2.0` `Erlang/Docker`
* [MongooseIM](https://www.erlang-solutions.com/products/mongooseim.html) - 专注于性能和可扩展性的移动消息平台。([Source Code](https://github.com/esl/MongooseIM)) `GPL-2.0` `Erlang/Docker/K8S`
* [Openfire](https://www.igniterealtime.org/projects/openfire/) - 实时协作（RTC）服务器。([Source Code](https://github.com/igniterealtime/Openfire)) `Apache-2.0` `Java`
* [Prosody IM](https://prosody.im/) - 功能丰富且易于配置的 XMPP 服务器。([Source Code](https://hg.prosody.im/)) `MIT` `Lua`
* [Snikket](https://snikket.org/) - 一体化的 Docker 化 XMPP 解决方案，包含 Web 管理界面和客户端。([Source Code](https://github.com/snikket-im/snikket-server), [Clients](https://snikket.org/app/)) `Apache-2.0` `Docker`
* [Tigase](https://tigase.net/xmpp-server) - 使用 Java 实现的 XMPP 服务器。([Source Code](https://github.com/tigase/tigase-server)) `GPL-3.0` `Java`

### <a id="communication---xmpp---web-clients"></a>通信 - XMPP - Web 客户端

**[`^        back to top        ^`](#awesome-selfhosted)**

[可扩展消息与状态协议](https://en.wikipedia.org/wiki/XMPP)的 Web 客户端和界面。

* [Converse.js](https://conversejs.org/) - 在浏览器中使用的 XMPP 聊天客户端。([Source Code](https://github.com/conversejs/converse.js)) `MPL-2.0` `Javascript`
* [Libervia](https://repos.goffi.org/libervia-web) - Salut à Toi 的 Web 前端。`AGPL-3.0` `Python`
* [Salut à Toi](https://www.salut-a-toi.org/) - 多用途、多前端、自由且去中心化的通信工具。([Source Code](https://repos.goffi.org/libervia-backend)) `AGPL-3.0` `Python`

### <a id="community-supported-agriculture-csa"></a>社区支持农业（CSA）

**[`^        back to top        ^`](#awesome-selfhosted)**

用于管理和运营社区支持农业项目及食品合作社的工具。

*Related: [电子商务](#e-commerce)*

* [ACP Admin](https://acp-admin.ch/) - CSA 管理系统。可管理成员、订阅、配送、提货地点、成员参与情况、发票和电子邮件（文档为法语）。([Source Code](https://github.com/csa-admin-org/csa-admin)) `MIT` `Ruby`
* [FoodCoopShop](https://www.foodcoopshop.com/) - 面向食品合作社的易用软件。([Source Code](https://github.com/foodcoopshop/foodcoopshop)) `AGPL-3.0` `PHP/Docker`
* [Foodsoft](https://foodcoops.net/) - 用于管理非营利性食品合作社（包括产品目录、订购、会计和工作排班）。([Source Code](https://github.com/foodcoops/foodsoft)) `AGPL-3.0` `Docker/Ruby`
* [Hive-Pal](https://hivepal.app) - 以移动端为优先的养蜂管理应用，可跟踪蜂箱、检查记录、蜂王档案和设备信息，并提供简化的数据录入流程，针对现场使用进行了优化。([Demo](https://hivepal.app), [Source Code](https://github.com/martinhrvn/hive-pal)) `MIT` `Nodejs/Docker`
* [juntagrico](https://juntagrico.org/) - 面向社区花园和蔬菜合作社的管理平台。([Source Code](https://github.com/juntagrico/juntagrico)) `LGPL-3.0` `Python`
* [Open Food Network](https://www.openfoodnetwork.org/) - 本地食品在线交易平台。它构建了一个由独立在线食品商店组成的网络，将农民、食品集散中心与个人消费者及本地企业连接起来。([Source Code](https://github.com/openfoodfoundation/openfoodnetwork)) `AGPL-3.0` `Ruby`
* [OpenOlitor](https://openolitor.org/) - 面向社区支持农业组织的管理平台。([Source Code](https://github.com/OpenOlitor/openolitor-server)) `AGPL-3.0` `Scala`
* [teikei](https://github.com/teikei/teikei) - 基于众包数据绘制社区支持农业分布地图的 Web 应用。([Demo](https://ernte-teilen.org/karte/#/)) `AGPL-3.0` `Nodejs`

### <a id="conference-management"></a>会议管理

**[`^        back to top        ^`](#awesome-selfhosted)**

用于提交[摘要](https://en.wikipedia.org/wiki/Abstract_management)以及筹备和管理学术会议的软件。

*Related: [通信 - 视频会议](#communication---video-conferencing)*

* [indico](https://getindico.io/) - 功能丰富的活动管理系统，由 Web 诞生地 CERN 开发。([Demo](https://sandbox.getindico.io/), [Source Code](https://github.com/indico/indico)) `MIT` `Python`
* [motion.tools (Antragsgrün)](https://motion.tools/) - 用于管理（政治）会议中的提案和修正案。([Demo](https://sandbox.motion.tools/createsite), [Source Code](https://github.com/CatoTH/antragsgruen)) `AGPL-3.0` `PHP/Docker`
* [OpenSlides](https://openslides.com/) - 用于管理和投影会议议程、提案及选举内容的演示与会议系统。([Demo](https://demo.openslides.org/login), [Source Code](https://github.com/OpenSlides/OpenSlides)) `MIT` `Docker`
* [osem](https://osem.io/) - 专为自由软件会议设计的活动管理系统。([Source Code](https://github.com/openSUSE/osem)) `MIT` `Ruby/Docker`
* [pretalx](https://pretalx.org) - 基于 Web 的活动管理系统，支持征集演讲提案、审核投稿和安排演讲日程，并可与各种相关工具进行数据导入和导出。([Source Code](https://github.com/pretalx/pretalx)) `Apache-2.0` `Python`

### <a id="content-management-systems-cms"></a>内容管理系统 (CMS)

**[`^        back to top        ^`](#awesome-selfhosted)**

[内容管理系统](https://en.wikipedia.org/wiki/Content_management_system)提供了一种实用的网站搭建方式，支持通过第三方插件、主题和功能扩展网站，并且易于添加和自定义。

*Related: [博客平台](#blogging-platforms), [静态站点生成器](#static-site-generators), [照片图库](#photo-galleries)*

* [Alfresco Community Edition](https://www.alfresco.com/products/community/download) - 企业级内容管理软件，可处理各种类型的内容，让用户轻松共享内容并开展协作。([源代码](https://github.com/Alfresco/alfresco-community-repo)) `LGPL-3.0` `Java`
* [Apostrophe](https://apostrophecms.com/) - 专注于可扩展上下文内编辑工具的 CMS。([演示](https://demo.apostrophecms.com/), [源代码](https://github.com/apostrophecms/apostrophe)) `MIT` `Nodejs`
* [Automad](https://automad.org/) - 基于纯文件的内容管理系统和模板引擎。([演示](https://try.automad.org/), [源代码](https://github.com/marcantondahmen/automad)) `MIT` `PHP/Docker`
* [Backdrop CMS](https://backdropcms.org/) - 面向中小型企业和非营利组织的综合性 CMS。([源代码](https://github.com/backdrop/backdrop)) `GPL-2.0` `PHP`
* [Bludit](https://www.bludit.com/) `⚠` - 只需几秒钟即可创建网站或博客。Bludit 使用纯文件（JSON 格式的文本文件）存储文章和页面。([源代码](https://github.com/bludit/bludit)) `MIT` `PHP`
* [Bolt CMS](https://boltcms.io/) - 力求尽可能简单直观的内容管理工具。([源代码](https://github.com/bolt/core)) `MIT` `PHP`
* [CMS Made Simple](https://www.cmsmadesimple.org/) - 更快速、便捷地管理网站内容，可从小型企业扩展到大型企业。([源代码](http://svn.cmsmadesimple.org/svn/cmsmadesimple/trunk/)) `GPL-2.0` `PHP`
* [Cockpit](https://getcockpit.com) - 简洁的内容平台，用于管理各种结构化内容。([源代码](https://github.com/Cockpit-HQ/Cockpit)) `MIT` `PHP`
* [Concrete 5 CMS](https://www.concretecms.com) - 内容管理系统，支持页面内 WYSIWYG 编辑、细粒度权限控制以及带版本管理的审批工作流。([源代码](https://github.com/concretecms/concretecms)) `MIT` `PHP`
* [Contao](https://contao.org/) - 功能强大的 CMS，可用于创建专业网站和可扩展的 Web 应用程序。([演示](https://demo.contao.org/contao), [源代码](https://github.com/contao/contao/)) `LGPL-3.0` `PHP`
* [CouchCMS](https://www.couchcms.com/) - 面向设计师的 CMS。([源代码](https://github.com/CouchCMS/CouchCMS)) `CPAL-1.0` `PHP`
* [Drupal](https://www.drupal.org/) - 高级内容管理平台。([源代码](https://git.drupalcode.org/project/drupal)) `GPL-2.0` `PHP`
* [eLabFTW](https://www.elabftw.net) - 面向研究实验室的在线实验记录本。可存储实验记录，通过数据库查找试剂或实验方案，使用可信时间戳为实验记录提供具有法律效力的时间证明，将数据导出为 PDF 或 ZIP 压缩包，并与协作者共享……([演示](https://demo.elabftw.net), [源代码](https://github.com/elabftw/elabftw)) `AGPL-3.0` `PHP`
* [Expressa](https://github.com/thomas4019/expressa) - 使用 JSON Schema 为数据库驱动的网站提供支持的内容管理系统。提供权限管理和自动生成的 REST API。`MIT` `Nodejs`
* [Joomla!](https://www.joomla.org/) - 高级内容管理系统（CMS）。([源代码](https://github.com/joomla/joomla-cms)) `GPL-2.0` `PHP`
* [KeystoneJS](https://keystonejs.com/) - CMS 和 Web 应用程序平台。([源代码](https://github.com/keystonejs/keystone)) `MIT` `Nodejs`
* [Localess](https://localess.org/home) `⚠` - 功能强大的翻译管理和内容管理系统。可管理网站或应用程序的内容，并将其翻译成多种语言，还能利用 AI 加快翻译速度。([源代码](https://github.com/Lessify/localess)) `MIT` `Docker`
* [MODX](https://modx.com/) - 高级内容管理和发布平台。当前版本名为 'Revolution'。([源代码](https://github.com/modxcms/revolution)) `GPL-2.0` `PHP`
* [Neos](https://www.neos.io) - 现代化 CMS。Neos 也称为 TYPO3 Neos（版本 1）。([源代码](https://github.com/neos)) `GPL-3.0` `PHP`
* [Noosfero](https://gitlab.com/noosfero/noosfero) - 面向社会团结经济网络的平台，在同一系统中集成了博客、电子作品集、CMS、RSS、专题讨论、活动日程以及用于团结经济的集体智慧功能。`AGPL-3.0` `Ruby`
* [Omeka](https://omeka.org) - 在自己的服务器上使用 Omeka 创建复杂的叙事内容并分享丰富的馆藏资源，同时遵循 Dublin Core 标准。该平台专为学者、博物馆、图书馆、档案馆及爱好者设计。([演示](https://omeka.org/classic/showcase/), [源代码](https://github.com/omeka/Omeka)) `GPL-3.0` `PHP`
* [Payload CMS](https://payloadcms.com/) - 以开发者为中心的无头 CMS 和应用程序框架。([源代码](https://github.com/payloadcms/payload)) `MIT` `Nodejs`
* [Pimcore](http://www.pimcore.com/) - 多渠道体验与用户互动管理平台。([源代码](https://github.com/pimcore/pimcore)) `GPL-3.0` `PHP/Docker`
* [Plone](https://plone.org/) - 用于创建、编辑和管理数字内容的 CMS 系统，适用于网站、企业内部网和定制解决方案等场景。([源代码](https://github.com/plone)) `ZPL-2.0` `Python/Docker`
* [Publify](https://publify.github.io/) - 简单易用且功能齐全的 Web 发布软件。([源代码](https://github.com/publify/publify)) `MIT` `Ruby`
* [Pushword](https://pushword.piedweb.com) - 基于 Symfony 构建的内容管理系统，页面采用 Markdown 编写，主题使用 Twig，并可选择基于 Git 的纯文件存储方式。([源代码](https://github.com/Pushword/Pushword), [客户案例](https://pushword.piedweb.com/extensions)) `MIT` `PHP`
* [REDAXO](https://www.redaxo.org) - 简单、灵活且实用的内容管理系统（文档为德语）。([源代码](https://github.com/redaxo/core)) `MIT` `PHP/Docker`
* [SilverStripe](https://www.silverstripe.org) - 易于使用的 CMS，底层基于功能强大的 MVC 框架。([演示](https://demo.silverstripe.org/), [源代码](https://github.com/silverstripe)) `BSD-3-Clause` `PHP`
* [SPIP](https://www.spip.net/fr) - 面向互联网的内容发布系统，旨在支持协作、多语言环境，并为 Web 内容作者提供简单易用的操作体验。([源代码](https://git.spip.net/)) `GPL-3.0` `PHP`
* [Squidex](https://squidex.io) - 基于 MongoDB、CQRS 和事件溯源（Event Sourcing）的无头 CMS。([演示](https://cloud.squidex.io), [源代码](https://github.com/Squidex/squidex)) `MIT` `.NET`
* [Strapi](https://strapi.io/) - 无头 CMS，让开发者能够快速构建内容 API，同时为内容创作者提供友好的编辑界面。([源代码](https://github.com/strapi/strapi)) `MIT` `Nodejs`
* [Superdesk](https://superdesk.org/) `⚠` - 提供端到端新闻创建、制作、策划、分发和发布功能的平台。([源代码](https://github.com/superdesk/superdesk)) `AGPL-3.0` `Docker/Python/PHP`
* [Textpattern](https://textpattern.com/) - 灵活、优雅且易于使用的 CMS。([演示](https://textpattern.co/demo), [源代码](https://github.com/textpattern/textpattern)) `GPL-2.0` `PHP`
* [Typemill](https://typemill.net/) - 面向作者的纯文件 CMS，提供基于 vue.js 的可视化 Markdown 编辑器。([源代码](https://github.com/typemill/typemill)) `MIT` `PHP`
* [TYPO3](https://typo3.org/) - 功能强大、先进且拥有庞大社区的 CMS。([源代码](https://github.com/TYPO3/typo3)) `GPL-2.0` `PHP`
* [Umbraco](https://umbraco.com/) - 易于使用且拥有活跃社区的 CMS。([源代码](https://github.com/umbraco/Umbraco-CMS)) `MIT` `.NET`
* [Vvveb CMS](https://www.vvveb.com) - 功能强大且易于使用的 CMS，可用于构建网站、博客或电子商务商店。([演示](https://demo.vvveb.com), [源代码](https://github.com/givanz/Vvveb)) `AGPL-3.0` `PHP/Docker`
* [Wagtail](https://wagtail.io/) - 专注于灵活性和用户体验的 Django 内容管理系统。([源代码](https://github.com/wagtail/wagtail)) `BSD-3-Clause` `Python`
* [WinterCMS](https://wintercms.com/) - 基于 Laravel PHP 框架构建的快速、安全的内容管理系统。([源代码](https://github.com/wintercms/winter)) `MIT` `PHP`
* [WonderCMS](https://www.wondercms.com) - 自 2008 年以来最小巧的纯文件 CMS。([演示](https://www.wondercms.com/demo), [源代码](https://github.com/WonderCMS/wondercms)) `MIT` `PHP`
* [WordPress](https://wordpress.org/) - 全球使用最广泛的博客和 CMS 引擎。([源代码](https://github.com/WordPress/WordPress)) `GPL-2.0` `PHP`

### <a id="customer-relationship-management-crm"></a>客户关系管理（CRM）

**[`^        back to top        ^`](#awesome-selfhosted)**

[客户关系管理（CRM）](https://en.wikipedia.org/wiki/Customer_relationship_management) 是组织用于管理、分析和改善客户互动的一种战略性流程。

*Related: [通信 - 电子邮件 - 邮件列表和新闻通讯](#communication---email---mailing-lists-and-newsletters), [分析](#analytics), [日历与联系人](#calendar--contacts)*

* [Corteza](https://docs.cortezaproject.org) - CRM 系统，提供统一工作区、企业消息传递功能和低代码环境，可快速、安全地交付基于记录管理的解决方案。([演示](https://latest.cortezaproject.org), [源代码](https://github.com/cortezaproject/corteza)) `Apache-2.0` `Go`
* [Django-CRM](https://DjangoCRM.github.io/info/) - 分析型 CRM，提供任务管理、电子邮件营销等功能。Django CRM 面向个人、各种规模的企业以及自由职业者，旨在提供便捷的定制能力和快速开发体验。([源代码](https://github.com/DjangoCRM/django-crm)) `AGPL-3.0` `Python`
* [EspoCRM](https://www.espocrm.com/) - CRM 系统，前端采用单页应用架构，并提供 REST API。([演示](https://demo.espocrm.com/), [源代码](https://github.com/espocrm/espocrm)) `AGPL-3.0` `PHP`
* [Krayin](https://krayincrm.com/) - 面向中小企业和大型企业的 CRM 解决方案，支持完整的客户生命周期管理。([演示](https://demo.krayincrm.com/), [源代码](https://github.com/krayin/laravel-crm)) `MIT` `PHP`
* [Relaticle](https://relaticle.com) - CRM 系统，提供 MCP 服务器、支持人工审批变更的 AI 助手、REST API、自定义字段和看板。([源代码](https://github.com/relaticle/relaticle)) `AGPL-3.0` `PHP/Docker`
* [SuiteCRM](https://suitecrm.com) - 屡获殊荣的企业级 CRM 系统。([源代码](https://github.com/SuiteCRM/SuiteCRM)) `AGPL-3.0` `PHP`
* [Twenty](https://twenty.com) - 现代化 CRM，兼具灵活性、丰富的高级功能和简洁优雅的设计。([源代码](https://github.com/twentyhq/twenty)) `AGPL-3.0` `Docker`

### <a id="database-management"></a>数据库管理

**[`^        back to top        ^`](#awesome-selfhosted)**

用于管理[数据库](https://en.wikipedia.org/wiki/Database)的 Web 界面，包含数据库分析和可视化工具。

*Related: [分析](#analytics), [自动化](#automation)*

*另请参阅： [dbdb.io - 数据库大全](https://dbdb.io/)*

* [Adminer](https://www.adminer.org/) - 仅需一个 PHP 文件即可实现数据库管理。支持 MySQL、MariaDB、PostgreSQL、SQLite、MS SQL、Oracle、Elasticsearch、MongoDB 等。([源代码](https://github.com/vrana/adminer)) `Apache-2.0/GPL-2.0` `PHP`
* [Azimutt](https://azimutt.app) - 专为真实世界中的数据库（规模庞大且结构复杂）打造的可视化数据库探索工具。可探索数据库架构和数据，对其进行文档化、扩展，并获取分析结果和指导建议。([演示](https://azimutt.app/gallery/gospeak), [源代码](https://github.com/azimuttapp/azimutt)) `MIT` `Elixir/Nodejs/Docker`
* [Baserow](https://baserow.io/) - 无需技术经验即可创建自己的数据库（Airtable 的替代方案）。([源代码](https://gitlab.com/baserow/baserow)) `MIT` `Docker`
* [Bytebase](https://www.bytebase.com/) - 面向 DevOps 团队的安全数据库架构变更和版本控制工具，支持 MySQL、PostgreSQL、TiDB、ClickHouse 和 Snowflake。([源代码](https://github.com/bytebase/bytebase)) `MIT` `Docker/K8S/Go`
* [Chartbrew](https://chartbrew.com) - 直接连接数据库和 API，并利用数据创建精美图表。([演示](https://app.chartbrew.com/live-demo), [源代码](https://github.com/chartbrew/chartbrew)) `MIT` `Nodejs/Docker`
* [ChartDB](https://chartdb.io/) - 数据库图表编辑器，只需一条查询即可将数据库可视化并进行设计。([演示](https://app.chartdb.io), [源代码](https://github.com/chartdb/chartdb)) `AGPL-3.0` `Nodejs/Docker`
* [CloudBeaver](https://dbeaver.com/) - 数据库管理工具，支持 PostgreSQL、MySQL、SQLite 等。它是 DBeaver 的 Web 版/托管版。([源代码](https://github.com/dbeaver/cloudbeaver)) `Apache-2.0` `Docker`
* [d9](https://d9.webcapsule.io) - 通过直观的管理界面，将 SQL 数据库转换为安全的 API。数据平台和无头 CMS（Directus 的分支）。([源代码](https://github.com/LaWebcapsule/d9)) `GPL-3.0` `Nodejs`
* [Databunker](https://databunker.org/) - 基于网络的安全数据库，符合 GDPR 要求，用于存储个人数据或个人身份信息（PII）。([源代码](https://github.com/securitybunker/databunker)) `MIT` `Docker`
* [datannur](https://datannur.com) - 轻量级数据目录工具，用于记录和探索结构化数据文件及数据库。([演示](https://dev.datannur.com/), [源代码](https://github.com/datannur/datannur)) `MIT` `Python`
* [Datasette](https://datasette.io/) - 数据探索与发布工具，提供便捷的导入、导出和数据库管理功能。([源代码](https://github.com/simonw/datasette)) `Apache-2.0` `Python/Docker`
* [drawDB](https://www.drawdb.app) - 基于浏览器的可视化数据库图表编辑器和 DBML 编辑器，以及 SQL 生成器，支持 MySQL、PostgreSQL、SQLite、MariaDB、MSSQL 和 Oracle。([演示](https://www.drawdb.app/editor), [源代码](https://github.com/drawdb-io/drawdb)) `AGPL-3.0` `Nodejs/Docker`
* [Evidence](https://evidence.dev) - 基于代码的 BI 工具。使用 SQL 和 Markdown 编写报告，并将其渲染为网站。([源代码](https://github.com/evidence-dev/evidence)) `MIT` `Nodejs`
* [LibreDB Studio](https://libredb.org) - 基于浏览器的 SQL IDE，支持 PostgreSQL、MySQL、Oracle、SQL Server、MongoDB、Redis、ClickHouse、DuckDB 等，提供 SSO、审计跟踪、ER 图，以及使用自有模型密钥的可选 AI 辅助功能（DataGrip、DBeaver 和 CloudBeaver 的替代方案）。([源代码](https://github.com/libredb/libredb-studio)) `MIT` `Docker/K8S`
* [Limbas](https://www.limbas.com/en/) - 用于创建数据库驱动型业务应用的数据库框架。作为图形化数据库前端，它能够高效处理数据集，并灵活开发功能完善、易于使用的数据库应用程序。([源代码](https://github.com/limbas/limbas)) `GPL-2.0` `PHP`
* [Mathesar](https://mathesar.org/) - 直观易用的 UI，支持不同技术水平的用户协作管理数据。基于 Postgres 构建，可连接现有 DB，也可创建新数据库。([源代码](https://github.com/mathesar-foundation/mathesar)) `GPL-3.0` `Docker/Python`
* [OrcaQ](https://orca-q.com) - 现代化数据库客户端和 IDE，内置 AI 助手，可用于管理、查询和探索多种类型的数据库。([源代码](https://github.com/cin12211/orca-q)) `MIT` `Nodejs/deb/Docker`
* [StackRender](https://stackrender.io/) - 数据库架构设计和 SQL 迁移生成工具，支持 PostgreSQL、MySQL、MariaDB、SQLite、SQL Server 和 Oracle。([演示](https://app.stackrender.io/), [源代码](https://github.com/stackrender/stackrender)) `AGPL-3.0` `Nodejs/Docker`

### <a id="dns"></a>DNS

**[`^        back to top        ^`](#awesome-selfhosted)**

具有广告拦截功能的 [DNS](https://en.wikipedia.org/wiki/Domain_Name_System) 服务器和管理工具，主要面向家庭或小型网络。

*另请参阅： [awesome-sysadmin/DNS - 服务器](https://github.com/awesome-foss/awesome-sysadmin#dns---servers), [awesome-sysadmin/DNS - 控制面板与域名管理](https://github.com/awesome-foss/awesome-sysadmin#dns---control-panels--domain-management)*

* [AdGuard Home](https://adguard.com/en/adguard-home/overview.html) - 易于使用的 DNS 服务器，可拦截广告和跟踪器。([Source Code](https://github.com/AdguardTeam/AdGuardHome)) `GPL-3.0` `Docker`
* [blocky](https://0xerr0r.github.io/blocky/latest/) - 快速、轻量的 DNS 代理，可作为本地网络的广告拦截器，功能丰富（Pi-hole 的替代方案）。([Source Code](https://github.com/0xERR0R/blocky)) `Apache-2.0` `Go/Docker`
* [Maza ad blocking](https://maza-ad-blocking.andros.dev/) - 本地广告拦截器。类似于 Pi-hole，但直接在本地运行并使用操作系统自身的功能。([Source Code](https://github.com/tanrax/maza-ad-blocking)) `Apache-2.0` `Shell`
* [Numa](https://numa.rs/) - 广告拦截 DNS 解析器，支持 DNSSEC 验证的递归解析、DoH/DoT/Oblivious DoH、临时覆盖规则和本地域名服务，所有功能集成在单个 Rust 二进制文件中（Pi-hole、AdGuard Home 和 NextDNS 的替代方案）。([Source Code](https://github.com/razvandimescu/numa)) `MIT` `Rust/Docker/Nix`
* [Pi-hole](https://pi-hole.net/) - 用于拦截互联网广告的黑洞服务，提供用于管理和监控的 GUI。([Source Code](https://github.com/pi-hole/pi-hole)) `EUPL-1.2` `Shell/PHP/Docker`
* [Technitium DNS Server](https://technitium.com/dns/) - 具备广告拦截功能的权威/递归 DNS 服务器。([Source Code](https://github.com/TechnitiumSoftware/DnsServer)) `GPL-3.0` `Docker/C#`

### <a id="document-management"></a>文档管理

**[`^        back to top        ^`](#awesome-selfhosted)**

[文档管理系统](https://en.wikipedia.org/wiki/Document_management_system)（DMS）是一种用于接收、跟踪、管理和存储文档，以减少纸质文件使用的系统。

* [BentoPDF](https://bentopdf.com) `⚠` - 功能强大的隐私优先型客户端 PDF 工具包，可直接在浏览器中操作、编辑、合并和处理 PDF 文件。([Demo](https://bentopdf.com), [Source Code](https://github.com/alam00000/bentopdf)) `AGPL-3.0` `Nodejs/Docker`
* [Bottle Rocket](https://bottle-rocket.app/) - 文档扫描和管理应用程序，兼容 Rocketbook 和 Scribzee 格式。([Source Code](https://github.com/gman-au/bottle-rocket-server)) `MIT` `C#/Docker`
* [Docspell](https://docspell.org) - 支持自动添加标签的文档整理与归档工具。([Source Code](https://github.com/eikek/docspell)) `GPL-3.0` `Scala/Java/Docker`
* [Documenso](https://documenso.com) - 数字文档签署平台（DocuSign 的替代方案）。([Source Code](https://github.com/documenso/documenso)) `AGPL-3.0` `Nodejs/Docker`
* [Docuseal](https://www.docuseal.co) - 创建、填写和签署数字文档（DocuSign 的替代方案）。([Demo](https://demo.docuseal.tech/), [Source Code](https://github.com/docusealco/docuseal)) `AGPL-3.0` `Docker`
* [EveryDocs](https://github.com/jonashellmann/everydocs-core) - 面向个人使用的简易文档管理系统，提供基本功能，帮助用户以数字化方式整理文档。`GPL-3.0` `Docker/Ruby`
* [Gotenberg](https://gotenberg.dev) - 面向开发者的 API，可调用 Chromium 和 LibreOffice 等强大工具，将 HTML、Markdown、Word、Excel 等多种文档格式转换为 PDF 文件，并支持更多功能。([Source Code](https://github.com/gotenberg/gotenberg)) `MIT` `Docker`
* [I, Librarian](https://i-librarian.net) - 用于整理 PDF 论文和办公文档的工具，为工业界和学术界的学生及研究团队提供大量附加功能。([Demo](https://eu1.i-librarian.net/demo), [Source Code](https://github.com/mkucej/i-librarian-free)) `GPL-3.0` `PHP`
* [Mayan EDMS](https://www.mayan-edms.com) - 电子文档管理系统，提供预览生成、OCR 和自动分类等功能。([Source Code](https://gitlab.com/mayan-edms/mayan-edms)) `GPL-2.0` `Docker/K8S`
* [OpenSign](https://www.opensignlabs.com) `⚠` - 文档签署软件（DocuSign 的替代方案）。([Source Code](https://github.com/opensignlabs/opensign)) `AGPL-3.0` `Nodejs/Docker`
* [Paperless-ngx](https://docs.paperless-ngx.com/) - 使用改进的界面扫描、索引和归档所有纸质文档（Paperless 的分支版本）。([Demo](https://demo.paperless-ngx.com/), [Source Code](https://github.com/paperless-ngx/paperless-ngx)) `GPL-3.0` `Python/Docker`
* [Papermerge](https://papermerge.com) - 专注于扫描文档（电子档案）的文档管理系统。支持类似 Dropbox/Google Drive 的文件浏览方式，并提供 OCR、全文搜索、文本叠加和文本选择功能。([Source Code](https://github.com/papermerge/papermerge-core)) `Apache-2.0` `Docker/K8S`
* [Papra](https://papra.app) - 简约的文档存储、管理和归档平台，旨在提供简单易用、人人皆可访问的体验。([Demo](https://demo.papra.app/), [Source Code](https://github.com/papra-hq/papra/)) `AGPL-3.0` `Docker`
* [PdfDing](https://www.pdfding.com) - PDF 管理、查看和编辑工具，可在多种设备上提供流畅一致的使用体验。采用极简设计，运行快速，并可通过 Docker 轻松部署。([Demo](https://demo.pdfding.com), [Source Code](https://codeberg.org/mrmn/PdfDing)) `AGPL-3.0` `Docker/K8S`
* [SeedDMS](https://www.seeddms.org) - 文档管理系统，支持工作流、访问权限、全文搜索等功能。([Demo](https://www.seeddms.org/about/), [Source Code](https://sourceforge.net/p/seeddms/code/ci/master/tree/)) `GPL-2.0` `PHP`
* [Signature PDF](https://github.com/24eme/signaturepdf) - 用于签署和处理 PDF 文件，支持协作、组织整理、压缩和元数据编辑。([Demo](https://pdf.24eme.fr/)) `AGPL-3.0` `PHP/deb/Docker`
* [SimpleDMS](https://simpledms.eu) - 面向小型企业的易用型元数据驱动文档管理系统（DMS），几乎可以自动完成文档分类整理。([Source Code](https://github.com/simpledms/simpledms), [Clients](https://simpledms.eu/en/product/integrations)) `AGPL-3.0` `Docker`
* [SnapOtter](https://snapotter.com) - 提供 200 多种 Web 工具的套件，可用于转换和编辑图像、视频、音频及 PDF 文件。功能包括基于图层的图像编辑器、OCR、转录、背景移除和批量处理流水线（SmallPDF、iLovePDF 和 CloudConvert 的替代方案）。([Demo](https://demo.snapotter.com), [Source Code](https://github.com/snapotter-hq/SnapOtter)) `AGPL-3.0` `Docker`
* [Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF) - 本地托管的 Web 应用程序，可对 PDF 文件执行合并、拆分、格式转换和 OCR 等各种操作。`Apache-2.0` `Docker/Java`

### <a id="document-management---e-books"></a>文档管理 - 电子书

**[`^        back to top        ^`](#awesome-selfhosted)**

[电子书](https://en.wikipedia.org/wiki/Ebook)书库管理软件。

* [Atsumeru](https://atsumeru.xyz) - 支持 Windows、Linux、macOS 和 Android 客户端的漫画、漫画书及轻小说媒体服务器。([Source Code](https://github.com/Atsumeru-xyz/Atsumeru), [Clients](https://atsumeru.xyz/guides/#how-does-it-work)) `MIT` `Java/Docker`
* [Bindery](https://github.com/jarynclouatre/bindery) - 监视文件夹并自动转换电子书和漫画的工具。通过 kepubify 将 EPUB 转换为 Kobo KEPUB，通过 Kindle Comic Converter 转换 CBZ/CBR/PDF，支持按设备配置文件、ComicInfo.xml 命名、将章节打包为卷以及 Web UI。 `MIT` `Docker`
* [BookLogr](https://github.com/Mozzo1000/booklogr) - 轻松管理个人藏书。([Demo](https://demo.booklogr.app/)) `Apache-2.0` `Docker`
* [Calibre Web Automated](https://github.com/crocodilestick/Calibre-Web-Automated) - 一体化解决方案，将 Calibre-Web 现代轻量级 Web UI 与 Calibre 强大且灵活的功能集相结合（Calibre Web 的分支版本）。 `GPL-3.0` `Docker`
* [Calibre Web](https://github.com/janeczku/calibre-web) - 使用现有的 Calibre 数据库浏览、阅读和下载电子书。 `GPL-3.0` `Python`
* [Calibre](https://calibre-ebook.com/) - 电子书库管理工具，支持查看、转换和编目大多数主流格式的电子书，并提供内置 Web 服务器，供远程客户端访问。([Demo](https://calibre-ebook.com/demo), [Source Code](https://github.com/kovidgoyal/calibre)) `GPL-3.0` `Python/deb`
* [Grimmory](https://grimmory.org/) - 用于管理电子书、漫画和有声书的书库，内置阅读器，支持元数据查询、多用户、OPDS 以及 Kobo/KOReader 同步。([Source Code](https://github.com/grimmory-tools/grimmory)) `AGPL-3.0` `Docker`
* [Inkheart](https://gitlab.com/Nystik/inkheart) - 轻量级 PDF 书库和阅读器。 `Apache-2.0` `Docker`
* [Kapowarr](https://casvt.github.io/Kapowarr/) - 创建和管理漫画书库。可按需下载、重命名、移动和转换漫画卷中的单期漫画。([Source Code](https://github.com/Casvt/Kapowarr)) `GPL-3.0` `Docker/Python`
* [Kavita](https://www.kavitareader.com/) - 跨平台电子书、漫画、PDF 服务器及 Web 阅读器，支持用户管理、评分与评论以及元数据管理。([Demo](https://www.kavitareader.com/#demo), [Source Code](https://github.com/Kareadita/Kavita)) `GPL-3.0` `.NET/Docker`
* [kiwix-serve](https://github.com/kiwix/kiwix-tools) - 用于通过 ZIM 文件提供 Wiki 内容的 HTTP 守护进程。 `GPL-3.0` `C++`
* [Komga](https://komga.org) - 支持 API 和 OPDS 的漫画、日漫及法漫媒体服务器，提供现代化 Web 界面以浏览书库，并内置 Web 阅读器。([Source Code](https://github.com/gotson/komga)) `MIT` `Java/Docker`
* [MyMangaDB](https://github.com/FabianRolfMatthiasNoll/MyMangaDB) `⚠` - 漫画收藏管理工具，支持自动获取元数据、导入 MyAnimeList 数据以及详细的收藏统计。 `GPL-3.0` `Docker`
* [Stump](https://www.stumpapp.dev) - 快速的漫画、日漫和数字图书服务器，支持 OPDS。([Source Code](https://github.com/stumpapp/stump)) `MIT` `Rust`
* [Tome](https://tome.bndct.sh) - 电子书和漫画书库服务器，支持 Web 阅读器、OPDS 和元数据获取。KOReader 插件可记录每次阅读会话并双向同步阅读进度，从而提供连续阅读记录、阅读速度、热力图和单本书籍统计信息。([Source Code](https://github.com/bndct-devops/tome), [Clients](https://github.com/bndct-devops/tome/blob/main/docs/koreader-plugin.md)) `AGPL-3.0` `Docker`

### <a id="document-management---institutional-repository-and-digital-library-software"></a>文档管理 - 机构知识库和数字图书馆软件

**[`^        back to top        ^`](#awesome-selfhosted)**

用于管理[机构知识库](https://en.wikipedia.org/wiki/Institutional_repository)和[数字图书馆](https://en.wikipedia.org/wiki/Digital_library)的软件。

* [DSpace](http://www.dspace.org/) - 开箱即用的知识库应用程序，可为数字资源提供持久访问。([Source Code](https://github.com/DSpace/DSpace)) `BSD-3-Clause` `Java`
* [EPrints](https://www.eprints.org/) - 数字文档管理系统，采用灵活的元数据和工作流模型，主要面向学术机构。([Demo](http://tryme.demo.eprints-hosting.org/), [Source Code](https://github.com/eprints/eprints3.4)) `GPL-3.0` `Perl`
* [Fedora Commons Repository](https://wiki.lyrasis.org/display/FF/Fedora+Repository+Home) - 强大且模块化的仓库系统，用于管理和发布数字内容，尤其适合数字图书馆和档案馆，可同时满足内容访问与长期保存的需求。([Source Code](https://github.com/fcrepo/fcrepo)) `Apache-2.0` `Java`
* [InvenioRDM](https://inveniordm.docs.cern.ch/) - 高度可扩展的开箱即用型研究数据管理平台，提供出色的用户体验。([Demo](https://inveniordm.web.cern.ch/), [Source Code](https://github.com/inveniosoftware/invenio-app-rdm), [Clients](https://inveniosoftware.org/products/rdm/)) `MIT` `Python`
* [Islandora](https://www.islandora.ca/) - 用于浏览和管理基于 Fedora 的数字仓库的 Drupal 模块。([Demo](https://sandbox.islandora.ca/), [Source Code](https://github.com/Islandora/islandora)) `GPL-3.0` `PHP`
* [Samvera Hyrax](https://samvera.org/) - Samvera 框架的前端。Samvera 本身是一个基于 Ruby on Rails 的应用程序，用于浏览和管理基于 Fedora 的数字仓库。([Source Code](https://github.com/samvera/hyrax)) `Apache-2.0` `Ruby`

### <a id="document-management---integrated-library-systems-ils"></a>文档管理 - 集成图书馆系统（ILS）

**[`^        back to top        ^`](#awesome-selfhosted)**

[集成图书馆系统](https://en.wikipedia.org/wiki/Integrated_library_system)是一种面向图书馆的企业资源规划系统，用于跟踪馆藏、采购订单、已支付账单以及借阅过图书的读者。

*Related: [内容管理系统 (CMS)](#content-management-systems-cms), [归档与数字保存（DP）](#archiving-and-digital-preservation-dp)*

* [Evergreen](https://evergreen-ils.org) - 高度可扩展的图书馆软件，帮助读者查找馆藏资源，并帮助图书馆管理、编目和流通这些资源。([Source Code](https://github.com/evergreen-library-system/Evergreen)) `GPL-2.0` `PLpgSQL`
* [Koha](https://koha-community.org/) - 企业级 ILS，提供采访、流通、编目、标签打印等模块，还支持在无法访问互联网时进行离线流通，以及更多功能。([Demo](https://koha-community.org/demo/), [Source Code](https://github.com/Koha-Community/Koha)) `GPL-3.0` `Perl`
* [RERO ILS](https://rero21.ch/) - 大规模 ILS，可作为服务运行并支持联盟管理功能，主要面向图书馆网络。包含大多数标准模块（流通、采访、编目等），并提供面向公众和专业人员的 Web 界面。([Demo](https://ils.test.rero.ch/), [Source Code](https://github.com/rero/rero-ils)) `AGPL-3.0` `Python/Docker`

### <a id="e-commerce"></a>电子商务

**[`^        back to top        ^`](#awesome-selfhosted)**

[电子商务](https://en.wikipedia.org/wiki/E-commerce)软件。

*Related: [社区支持农业（CSA）](#community-supported-agriculture-csa)*

* [Aimeos](https://aimeos.org/) - 基于 Laravel 构建的电子商务框架，可用于创建定制网店、在线市场以及复杂的 B2B 应用，支持扩展至数十亿商品。([演示](https://demo.aimeos.org/), [源代码](https://github.com/aimeos/aimeos)) `LGPL-3.0/MIT` `PHP`
* [Bagisto](https://bagisto.com/en/) - 领先的 Laravel 电子商务框架，支持多库存来源、税务处理、本地化、代发货以及更多实用功能。([演示](https://demo.bagisto.com/), [源代码](https://github.com/bagisto/bagisto)) `MIT` `PHP`
* [CoreShop](https://www.coreshop.org) - 适用于 Pimcore 的电子商务插件。([源代码](https://github.com/coreshop/CoreShop)) `GPL-3.0` `PHP`
* [Drupal Commerce](https://drupalcommerce.org) - 广受欢迎的 Drupal CMS 电子商务模块，支持数十种与支付、配送和购物相关的模块。([源代码](https://git.drupalcode.org/project/commerce)) `GPL-2.0` `PHP`
* [EverShop](https://evershop.io/) `⚠` - 具备电子商务核心功能的平台，采用模块化架构，支持完全自定义。([演示](https://demo.evershop.io/), [源代码](https://github.com/evershopcommerce/evershop)) `GPL-3.0` `Docker/Nodejs`
* [Magento Open Source](https://business.adobe.com/products/magento/magento-commerce.html) - 开放式全渠道创新领域的领先提供商。([源代码](https://github.com/magento/magento2)) `OSL-3.0` `PHP`
* [MedusaJs](https://medusajs.com/) - 无头商务引擎，帮助开发者打造出色的数字商务体验。([演示](https://next.medusajs.com/), [源代码](https://github.com/medusajs/medusa)) `MIT` `Nodejs`
* [myCart](https://github.com/shurco/mycart) `⚠` - 仅用 1 个文件实现的购物车（支持银行卡或加密货币支付）。`MIT` `Go/Docker`
* [Open Source POS](https://github.com/opensourcepos/opensourcepos) - 基于 Web 的销售终端系统。`MIT` `PHP`
* [OpenCart](https://www.opencart.com) - 购物车解决方案。([源代码](https://github.com/opencart/opencart)) `GPL-3.0` `PHP`
* [PrestaShop](https://www.prestashop.com/) - 具备高度可扩展性的电子商务解决方案。([演示](https://demo.prestashop.com/), [源代码](https://github.com/PrestaShop/PrestaShop)) `OSL-3.0` `PHP`
* [Pretix](https://pretix.eu/) - 活动票务销售平台。([源代码](https://github.com/pretix/pretix)) `AGPL-3.0` `Python/Docker`
* [s-cart](https://s-cart.org/) - 基于 Laravel Framework 构建的电子商务网站，适用于个人和企业。([演示](https://demo.s-cart.org/), [源代码](https://github.com/gp247-official/s-cart)) `MIT` `PHP`
* [Saleor](https://saleor.io) - 基于 GraphQL、仅提供 API 的平台，用于构建可扩展、可组合的电子商务前端。([演示](https://demo.saleor.io/), [源代码](https://github.com/saleor/saleor)) `BSD-3-Clause` `Docker/Python`
* [Shopware Community Edition](https://www.shopware.com/en/community/community-edition/) - 电子商务平台，提供店面、商品目录、结账和管理功能，并可通过插件、应用、主题和 API 进行扩展。([演示](https://www.shopware.com/en/test-demo/), [源代码](https://github.com/shopware/shopware)) `MIT` `PHP`
* [Solidus](https://solidus.io/) - 让你完全掌控自己网店的电子商务平台。([源代码](https://github.com/solidusio/solidus)) `BSD-3-Clause` `Ruby/Docker`
* [Spree Commerce](https://spreecommerce.org) - 面向 Ruby on Rails 的完整模块化、API 驱动型电子商务解决方案。([演示](https://demo.spreecommerce.org/), [源代码](https://github.com/spree/spree)) `BSD-3-Clause` `Ruby`
* [Sylius](https://sylius.com) - 基于 Symfony2 构建的全栈电子商务平台。([演示](https://sylius.com/try/), [源代码](https://github.com/Sylius/Sylius)) `MIT` `PHP`
* [Thelia](https://thelia.net/) - 灵活的电子商务解决方案。([演示](https://demo.thelia.net/), [源代码](https://github.com/thelia/thelia)) `LGPL-3.0` `PHP`
* [Vendure](https://www.vendure.io) - 无头商务框架。([演示](https://demo.vendure.io), [源代码](https://github.com/vendurehq/vendure)) `MIT` `Nodejs`
* [WooCommerce](https://woocommerce.com/) - 基于 WordPress 的电子商务解决方案。([源代码](https://github.com/woocommerce/woocommerce)) `GPL-3.0` `PHP`

### <a id="federated-identity--authentication"></a>联合身份与身份验证

**[`^        back to top        ^`](#awesome-selfhosted)**

[联合身份](https://en.wikipedia.org/wiki/Federated_identity)和[身份验证](https://en.wikipedia.org/wiki/Electronic_authentication)软件。

**请访问 [awesome-sysadmin/身份管理](https://github.com/awesome-foss/awesome-sysadmin#identity-management)**

### <a id="feed-readers"></a>订阅源阅读器

**[`^        back to top        ^`](#awesome-selfhosted)**

[新闻聚合器](https://en.wikipedia.org/wiki/News_aggregator)，也称为订阅源聚合器、订阅源阅读器、新闻阅读器或 [RSS](https://en.wikipedia.org/wiki/RSS) 阅读器，是一种将报纸、博客、视频博客和播客等网络内容聚合到同一位置，方便用户浏览的应用程序。

* * [Bubo Reader](https://github.com/georgemandis/bubo-rss) - 极简到近乎偏执的 RSS 阅读器。([演示](https://bubo-rss-demo.netlify.app/)) `MIT` `Nodejs`
* * [CommaFeed](https://www.commafeed.com/) - 一款受 Google Reader 启发的 RSS 阅读器。([演示](https://www.commafeed.com/#/app/category/all), [源代码](https://github.com/Athou/commafeed)) `Apache-2.0` `Java/Docker`
* * [Feeds Fun](https://feeds.fun/) - 支持标签、评分和 AI 的新闻阅读器。([源代码](https://github.com/Tiendil/feeds.fun)) `BSD-3-Clause` `Python`
* * [FreshRSS](https://freshrss.org/) - 可自托管的 RSS 订阅聚合器。([演示](https://demo.freshrss.org/i/), [源代码](https://github.com/FreshRSS/FreshRSS)) `AGPL-3.0` `PHP/Docker`
* * [Fusion](https://github.com/0x2E/fusion) - 轻量级 RSS 聚合器和阅读器。`MIT` `Go/Docker`
* * [Goeland](https://github.com/slurdge/goeland) - 将任意 RSS/Atom 订阅源转换为精美的邮件摘要。`MIT` `Go/Docker`
* * [JARR](https://1pxsolidblack.pl/jarr-en.html) - JARR（Just Another RSS Reader）是一款基于 Web 的新闻聚合器和阅读器（Newspipe 的分支项目）。([演示](https://www.jarr.info/), [源代码](https://github.com/jaesivsm/JARR)) `AGPL-3.0` `Docker/Python`
* * [Kriss Feed](https://github.com/tontof/kriss_feed) - 简单、智能（或者说不太智能）的订阅源阅读器。`CC0-1.0` `PHP`
* * [Leed](https://github.com/LeedRSS/Leed) - 极简 RSS 聚合器（Leed 是 Light Feed 的缩写）。`AGPL-3.0` `PHP`
* * [Miniflux](https://miniflux.app/) - 极简新闻阅读器。([源代码](https://github.com/miniflux/v2)) `Apache-2.0` `Go/deb/Docker`
* * [NewsBlur](https://www.newsblur.com/) - 一款个人新闻阅读器，让人们聚在一起交流世界动态。为古老乐器奏出新的声音。([源代码](https://github.com/samuelclay/NewsBlur)) `MIT` `Python`
* * [Newspipe](https://git.sr.ht/~cedric/newspipe) - Web 新闻阅读器。([演示](https://www.newspipe.org/signup)) `AGPL-3.0` `Python`
* * [reader](https://github.com/lemon24/reader) - Feed 阅读器 Web 应用和库（可用于构建自己的阅读器），仅依赖标准库和纯 Python 依赖项。`BSD-3-Clause` `Python`
* * [Readflow](https://readflow.app) - 轻量级新闻阅读器，采用现代化界面并提供全文搜索、自动分类、归档、离线支持和通知等功能。([源代码](https://github.com/ncarlier/readflow)) `AGPL-3.0` `Go/Docker`
* * [RSS-Bridge](https://github.com/RSS-Bridge/rss-bridge) - 为没有 RSS/ATOM 订阅源的网站生成 RSS/ATOM 订阅源。`Unlicense` `PHP/Docker`
* * [RSS Monster](https://github.com/pietheinstrengholt/rssmonster) - 易于使用的基于 Web 的 RSS 聚合器和阅读器，兼容 Fever API，可作为 Google Reader 的替代品。`MIT` `PHP`
* * [RSS2EMail](https://github.com/rss2email/rss2email) - 获取 RSS/Atom 订阅源，并将新内容推送到任意电子邮件接收地址，支持 OPML。`GPL-2.0` `Python/deb`
* * [RSSHub](https://docs.rsshub.app) - 易于使用且可扩展的 RSS 聚合器，能够从几乎所有内容源生成 RSS 订阅源，涵盖社交媒体、大学院系等。([演示](https://rsshub.app), [源代码](https://github.com/DIYgod/RSSHub)) `MIT` `Nodejs/Docker`
* * [Selfoss](https://selfoss.aditu.de/) - 新一代多用途 RSS 阅读器、实时信息流、内容混搭和聚合 Web 应用。([源代码](https://github.com/fossar/selfoss)) `GPL-3.0` `PHP`
* * [Stringer](https://github.com/stringer-rss/stringer) - 一款仍在开发中的、反社交型 RSS 阅读器。`MIT` `Ruby`
* * [Tiny Tiny RSS](https://tt-rss.org) - 基于 Web 的新闻订阅源（RSS/Atom）阅读器和聚合器。([源代码](https://github.com/tt-rss/tt-rss)) `GPL-3.0` `Docker/PHP`
* * [TinyFeed](https://feed.lovergne.dev/) - 使用简单的 CLI，将多个订阅源生成一个静态 HTML 页面。([演示](https://feed.lovergne.dev/demo), [源代码](https://github.com/TheBigRoomXXL/tinyfeed)) `MIT` `Go/Docker`
* * [Upvote RSS](https://www.upvote-rss.com/) `⚠` - 从 Reddit、Hacker News、Lemmy、Mbin 等平台生成内容丰富的 RSS 订阅源。([演示](https://www.upvote-rss.com/), [源代码](https://github.com/johnwarne/upvote-rss)) `MIT` `Docker/PHP`
* * [Yarr](https://github.com/nkanaev/yarr) - Yarr（yet another rss reader）是一款基于 Web 的订阅源聚合器，既可作为桌面应用程序使用，也可作为个人服务器运行。`MIT` `Go`

### <a id="file-transfer--synchronization"></a>文件传输与同步

**[`^        back to top        ^`](#awesome-selfhosted)**

[文件传输](https://en.wikipedia.org/wiki/File_transfer)、[文件共享](https://en.wikipedia.org/wiki/File_sharing)和[文件同步软件](https://en.wikipedia.org/wiki/File_synchronization)。

*Related: [群件](#groupware)*

* * [bewCloud](https://bewcloud.com) - 文件共享与同步、笔记和照片功能（可作为 Nextcloud 和 ownCloud RSS 阅读器的替代方案）。([源代码](https://github.com/bewcloud/bewcloud), [客户端](https://github.com/bewcloud)) `AGPL-3.0` `Docker`
* * [Cloudreve](https://cloudreve.org/) - 文件管理与共享系统，支持多个存储服务提供商。([演示](https://demo.cloudreve.org), [源代码](https://github.com/cloudreve/cloudreve)) `GPL-3.0` `Docker/Go`
* * [Git Annex](https://git-annex.branchable.com/) - 在计算机、服务器和外部驱动器之间同步文件。([源代码](https://git.joeyh.name/index.cgi/git-annex.git/)) `GPL-3.0` `Haskell`
* * [Kinto](https://kinto.readthedocs.org) - 极简 JSON 存储服务，支持同步和共享功能。([源代码](https://github.com/Kinto/kinto)) `Apache-2.0` `Python`
* * [Nextcloud](https://nextcloud.com/) - 按照自己的方式，从任何设备访问和共享文件、日历、联系人、邮件等内容。([演示](https://try.nextcloud.com/), [源代码](https://github.com/nextcloud/server), [客户端](https://apps.nextcloud.com)) `AGPL-3.0` `PHP/deb`
* * [OpenCloud](https://docs.opencloud.eu/) - 文件共享与协作平台。([源代码](https://github.com/opencloud-eu/opencloud)) `Apache-2.0` `Docker/Go/Nodejs`
* * [OpenSSH SFTP server](https://www.openssh.com/) - 安全文件传输程序。([源代码](https://cvsweb.openbsd.org/src/usr.bin/ssh?sort=File)) `BSD-2-Clause` `C/deb`
* * [ownCloud](https://owncloud.org/) - 一体化解决方案，支持文件、日历、通讯录等内容的存储、同步、查看、编辑和共享。([源代码](https://github.com/owncloud/core), [客户端](https://github.com/owncloud/core/wiki/Apps)) `AGPL-3.0` `PHP/Docker/deb`
* * [Peergos](https://peergos.org) - 安全、私密的在线空间，可用于存储、共享和查看照片、视频、音乐及文档。此外，还包含日历、新闻订阅源、任务列表、聊天和电子邮件客户端。([源代码](https://github.com/Peergos/Peergos)) `AGPL-3.0` `Java`
* * [Puter](https://puter.com/) - 基于 Web 的操作系统，旨在提供丰富的功能、卓越的运行速度和高度的可扩展性。([演示](https://puter.com/), [源代码](https://github.com/heyputer/puter)) `AGPL-3.0` `Nodejs/Docker`
* * [Pydio](https://pydio.com/) - 将任意 Web 服务器转变为功能强大的文件管理系统，可作为主流云存储服务提供商的替代方案。([演示](https://pydio.com/en/demo), [源代码](https://github.com/pydio/cells)) `AGPL-3.0` `Go`
* * [Samba](https://www.samba.org/) - Linux 和 Unix 平台上的标准 Windows 互操作软件套件。它通过 SMB/CIFS 协议，为所有客户端提供安全、稳定且高速的文件和打印服务。([源代码](https://git.samba.org/samba.git/)) `GPL-3.0` `C`
* * [Seafile](https://www.seafile.com/en/home/) - 主要面向团队和组织的文件托管与共享解决方案。([源代码](https://github.com/haiwen/seafile)) `GPL-2.0/GPL-3.0/AGPL-3.0/Apache-2.0` `C`
* * [Sync-in](https://sync-in.com) - 提供文件存储、同步、共享和协作功能，支持实时编辑、权限管理以及桌面端/CLI 客户端。([演示](https://sync-in.com/docs/demo), [源代码](https://github.com/Sync-in/server), [客户端](https://github.com/Sync-in/desktop)) `AGPL-3.0` `Nodejs/Docker`
* * [Syncthing](https://syncthing.net/) - 点对点文件同步工具。([源代码](https://github.com/syncthing/syncthing)) `MPL-2.0` `Go/Docker/deb`
* * [Unison](https://www.cis.upenn.edu/~bcpierce/unison/) - 适用于 OSX、Unix 和 Windows 的文件同步工具。([源代码](https://github.com/bcpierce00/unison)) `GPL-3.0` `deb/OCaml`

### <a id="file-transfer---distributed-filesystems"></a>文件传输 - 分布式文件系统

**[`^        back to top        ^`](#awesome-selfhosted)**

网络分布式文件系统。

**请访问 [awesome-sysadmin/Distributed Filesystems](https://github.com/awesome-foss/awesome-sysadmin#distributed-filesystems)**

### <a id="file-transfer---object-storage--file-servers"></a>文件传输 - 对象存储与文件服务器

**[`^        back to top        ^`](#awesome-selfhosted)**

[对象存储](https://en.wikipedia.org/wiki/Object_storage)是一种计算机数据存储架构，它以对象的形式管理数据。与其他存储架构不同，例如以文件层次结构管理数据的文件系统，以及将数据作为扇区和磁道中的块进行管理的块存储。

* [GarageHQ](https://garagehq.deuxfleurs.fr/) - 地理分布式、兼容 S3 的存储服务，可满足多种存储需求。([源代码](https://git.deuxfleurs.fr/Deuxfleurs/garage)) `AGPL-3.0` `Docker/Rust`
* [Harbor](https://goharbor.io/) - 云原生镜像仓库，可存储、签名和扫描内容。([源代码](https://github.com/goharbor/harbor)) `Apache-2.0` `Docker/K8S`
* [s3-orchestrator](https://s3-orchestrator.munchbox.cc) - 存储编排层，可将多个云服务提供商整合为一个 S3 端点，在各服务提供商之间保留 N 份副本，并支持读取故障转移。此外，还提供可选的后端级别字节数、请求数、入站和出站流量限制、zstd 压缩以及信封加密功能。([源代码](https://github.com/afreidah/s3-orchestrator)) `MIT` `Go/Docker/deb/K8S`
* [SeaweedFS](https://github.com/seaweedfs/seaweedfs) - 分布式文件系统，支持 WebDAV、S3 API、FUSE 挂载、HDFS 等，针对大量小文件进行了优化，并且易于扩展存储容量。`Apache-2.0` `Go`
* [Zenko CloudServer](https://www.zenko.io/cloudserver) - 实现了 Amazon S3 协议的前端接口，并提供对多个云平台的后端存储支持，包括 Azure 和 Google。([源代码](https://github.com/scality/cloudserver)) `Apache-2.0` `Docker/Nodejs`
* [ZOT OCI Registry](https://zotregistry.dev) - 可用于生产环境、厂商中立且原生支持 OCI 的容器镜像仓库。([演示](https://zothub.io), [源代码](https://github.com/project-zot/zot)) `Apache-2.0` `Go/Docker`

### <a id="file-transfer---peer-to-peer-filesharing"></a>文件传输 - 点对点文件共享

**[`^        back to top        ^`](#awesome-selfhosted)**

[点对点文件共享](https://en.wikipedia.org/wiki/Peer-to-peer_file_sharing)是指利用[点对点](https://en.wikipedia.org/wiki/Peer-to-peer)（P2P）网络技术分发和[共享](https://en.wikipedia.org/wiki/File_sharing)数字媒体。

* [bittorrent-tracker](https://webtorrent.io/) - 简单、可靠的 BitTorrent 跟踪器（客户端和服务器）实现。([源代码](https://github.com/webtorrent/bittorrent-tracker)) `MIT` `Nodejs`
* [CheezyPizza](https://www.cheezypizza.in) - 使用 WebRTC 在浏览器之间直接传输文件。无需上传、云存储或中间服务器。快速、安全的点对点文件共享工具。由 file.pizza 分叉而来。([演示](https://www.cheezypizza.in), [源代码](https://github.com/hariharjeevan/cheezypizza)) `BSD-3-Clause` `Docker`
* [DashBeam](https://dashbeam.net) - 基于点对点网络的文件传输工具，可传输任意大小的文件。([演示](https://app.dashbeam.net/), [源代码](https://github.com/tonyantony300/dashbeam)) `AGPL-3.0` `deb/Docker`
* [Deluge](https://deluge-torrent.org/) - 轻量级、跨平台的 BitTorrent 客户端。([源代码](https://git.deluge-torrent.org/deluge/tree/?h=develop)) `GPL-3.0` `Python/deb`
* [PrivyDrop](https://www.privydrop.app) - 基于 WebRTC 的简单易用的点对点文本、图片和文件传输工具，支持断点续传。([源代码](https://github.com/david-bai00/PrivyDrop)) `MIT` `Docker/Nodejs`
* [qBittorrent](https://www.qbittorrent.org/) - 免费的跨平台 BitTorrent 客户端，提供功能丰富的 Web UI，支持远程访问。([源代码](https://github.com/qbittorrent/qBittorrent)) `GPL-2.0` `C++`
* [slskd](https://github.com/slskd/slskd) `⚠` - 面向 Soulseek 文件共享网络的现代客户端-服务器应用程序。`AGPL-3.0` `Docker/C#`
* [Transmission](https://transmissionbt.com/) - 快速、简单、免费的 BitTorrent 客户端。([源代码](https://github.com/transmission/transmission)) `GPL-3.0` `C++/deb`
* [Webtor](https://github.com/webtor-io/self-hosted) - 基于 Web 的种子客户端，支持即时音频和视频流播放。([演示](https://webtor.io)) `MIT` `Docker`

### <a id="file-transfer---single-click--drag-n-drop-upload"></a>文件传输 - 一键式与拖放上传

**[`^        back to top        ^`](#awesome-selfhosted)**

简化版文件服务器，用于共享一次性、短期或临时文件，提供一键上传或[拖放](https://en.wikipedia.org/wiki/Drag_and_drop)上传功能。

* [015](https://send.fudaoyuan.icu) - 临时文件分享平台，专注于提供一次性、临时文件和文本的上传、处理与分享服务。([Source Code](https://github.com/keven1024/015)) `AGPL-3.0` `Docker`
* [Chibisafe](https://chibisafe.app) - 简单易用、易于部署的文件上传服务。支持上传文件、照片、文档以及各种类型的内容，并生成可供分享的链接，方便发送给他人。([Source Code](https://github.com/chibisafe/chibisafe)) `MIT` `Docker/Nodejs`
* [Digirecord](https://ladigitale.dev/digirecord/) - 录制和分享音频文件（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digirecord)) `AGPL-3.0` `Nodejs/PHP`
* [elixire](https://gitlab.com/elixire/elixire) - 简单而功能强大的截图上传和链接缩短服务。([Clients](https://gitlab.com/elixire/elixiremanager)) `AGPL-3.0` `Python`
* [Files Sharing](https://github.com/axeloz/filesharing) - 基于唯一且临时链接的文件分享应用。 `GPL-3.0` `PHP/Docker`
* [Flare](https://github.com/FlintSH/Flare) - 轻量、现代且高度可配置的文件和截图存储服务器，支持 ShareX、Flameshot 和 Spectacle。提供 OCR 搜索等功能。 `MIT` `Docker/Nodejs`
* [Gokapi](https://github.com/Forceu/gokapi) - 轻量级文件分享服务器，可根据设定的下载次数或有效天数自动过期。类似于已停止维护的 Firefox Send，但不同之处在于只有管理员可以上传文件。 `GPL-3.0` `Go/Docker`
* [goploader](https://depado.github.io/goploader/) - 简单易用的文件分享服务，支持服务器端加密，并兼容 curl/httpie/wget。([Source Code](https://github.com/Depado/goploader)) `MIT` `Go`
* [GoSƐ](https://codeberg.org/stv0g/gose) - 现代化文件上传服务，注重可扩展性和简洁性。仅依赖 S3 存储后端，因此无需额外的数据库或缓存即可实现水平扩展。 `Apache-2.0` `Go/Docker`
* [Jirafeau](https://gitlab.com/jirafeau/Jirafeau) - 一键文件分享项目。选择文件、上传，然后分享链接即可。 `AGPL-3.0` `PHP/Docker`
* [OnionShare](https://github.com/onionshare/onionshare) - 安全、匿名地分享任意大小的文件。 `GPL-3.0` `Python/deb`
* [PicoShare](https://codefloe.com/mtlynch/picoshare) - 简约且易于托管的图片及其他文件分享服务。([Clients](https://codefloe.com/mtlynch/picoshare#third-party-clients)) `AGPL-3.0` `Go/Docker`
* [PictShare](https://www.pictshare.net/) - 多语言图片托管服务，提供简单的图片缩放和上传 API。([Source Code](https://github.com/HaschekSolutions/pictshare)) `Apache-2.0` `PHP/Docker`
* [Pingvin Share X](https://github.com/smp46/pingvin-share-x) - 文件分享平台，支持登录、反向分享、分享链接过期、S3 存储桶、高级身份验证、使用 ClamAV 进行安全扫描等功能（Pingvin Share 的分支）。 `BSD-2-Clause` `Docker/Nodejs`
* [Plik](https://github.com/root-gg/plik) - 可扩展且易于使用的临时文件上传系统。([Demo](https://plik.root.gg/)) `MIT` `Go/Docker`
* [ProjectSend](https://www.projectsend.org/) - 上传文件并将其分配给创建的指定客户端，然后授予这些客户端访问相应文件的权限。([Source Code](https://github.com/projectsend/projectsend)) `GPL-2.0` `PHP`
* [PsiTransfer](https://github.com/psi-4ward/psitransfer) - 简单的文件分享解决方案，支持可靠的上传和下载断点续传以及密码保护。 `BSD-2-Clause` `Nodejs`
* [QuickShare](https://ihexxa.github.io/quickshare.site/) - 在不同设备之间快速、简单地分享文件。([Source Code](https://github.com/ihexxa/quickshare)) `LGPL-3.0` `Docker/Go`
* [Safebucket](https://docs.safebucket.io/) - 采用可插拔基础设施的文件分享平台，文件上传和下载均直接在客户端与兼容 S3 的存储之间进行。([Source Code](https://github.com/safebucket/safebucket)) `Apache-2.0` `Go/Docker`
* [sE2EEnd](https://github.com/sE2EEnd/sE2EEnd) - 端到端加密文件分享服务，支持密码保护、下载次数限制和自动过期，并集成 Keycloak 进行身份验证。 `AGPL-3.0` `Docker`
* [Sharry](https://github.com/eikek/sharry) - 通过互联网在已认证用户和匿名用户之间双向轻松分享文件，并支持上传和下载断点续传。 `GPL-3.0` `Scala/Java/deb/Docker`
* [Shifter](https://github.com/TobySuch/Shifter) - 简单的文件分享 Web 应用。 `MIT` `Docker`
* [Slink](https://docs.slinkapp.io/) - 图片分享平台，旨在让用户完全掌控自己的媒体分享体验。([Source Code](https://github.com/andrii-kryvoviaz/slink)) `AGPL-3.0` `Docker`
* [snowshare](https://github.com/TuroYT/snowshare) - 文件和链接分享平台，支持 URL 缩短、代码片段分享和文件上传，并提供可自定义的过期时间、隐私设置和二维码功能。([Demo](https://s.romain-pinsolle.fr)) `CC0-1.0` `Nodejs/Docker`
* [transfer.sh](https://github.com/dutchcoders/transfer.sh) - 通过命令行轻松分享文件。 `MIT` `Go`
* [Uguu](https://github.com/nokonoko/uguu) - 用于存储文件，并在指定时间后自动删除。 `MIT` `PHP`
* [XBackBone](https://xbackbone.app/) - 简单、快速且轻量级的文件管理器，可与 ShareX 等即时分享工具集成。([Source Code](https://github.com/SergiX44/XBackBone)) `AGPL-3.0` `PHP/Docker`
* [Zipline](https://github.com/diced/zipline) - 轻量、快速且可靠的文件分享服务器，通常与 ShareX 配合使用，提供基于 React 的 Web UI 和高速 API。 `MIT` `Docker/Nodejs`

### <a id="file-transfer---web-based-file-managers"></a>文件传输 - 基于 Web 的文件管理器

**[`^        back to top        ^`](#awesome-selfhosted)**

基于 Web 的[文件管理器](https://en.wikipedia.org/wiki/File_manager)。

*Related: [群件](#groupware)*

* [Apaxy](https://oupala.github.io/apaxy/) - 一款用于提升 Web 目录浏览体验的主题，使用 Apache 的 mod\_autoindex 模块和一些 CSS 覆盖目录列表的默认样式。([Source Code](https://github.com/oupala/apaxy)) `GPL-3.0` `Javascript`
* [ClyoCloud](https://clyo.cloud/) - 注重隐私、效率和美观的个人云存储与媒体管理应用。([Source Code](https://code.weexnes.dev/ClyoCloud)) `AGPL-3.0` `Nodejs`
* [copyparty](https://github.com/9001/copyparty) - 便携式文件服务器，支持加速的断点续传、重复数据删除、WebDAV、FTP、zeroconf、媒体索引、视频缩略图、音频转码和只写文件夹。所有功能集成在单个文件中，无强制依赖项。([Demo](https://a.ocv.me/pub/demo/)) `MIT` `Python`
* [Directory Lister](https://www.directorylister.com/) - 简单的 PHP 目录列表工具，可列出指定目录及其所有子目录，并支持在其中浏览。([Source Code](https://github.com/DirectoryLister/DirectoryLister)) `MIT` `PHP/Docker`
* [FileGator](https://filegator.io/) - 功能强大的多用户文件管理器，采用单页前端设计。([Demo](https://demo.filegator.io), [Source Code](https://github.com/filegator/filegator)) `MIT` `PHP/Docker`
* [FileRise](https://github.com/error311/FileRise) - Web 文件管理器，支持文件上传、标签管理、分享链接、图库和表格视图，以及浏览器内编辑器。([Demo](https://github.com/error311/FileRise?tab=readme-ov-file#live-demo)) `MIT` `Docker/PHP`
* [Filestash](https://www.filestash.app/) - Web 文件管理器，可管理存储在任意位置的数据，包括 FTP、SFTP、WebDAV、Git、S3、Minio、Dropbox 和 Google Drive。([Demo](https://demo.filestash.app/), [Source Code](https://github.com/mickael-kerjean/filestash)) `AGPL-3.0` `Docker`
* [IFM](https://github.com/misterunknown/ifm) - 单脚本文件管理器。`MIT` `PHP`
* [mikochi](https://github.com/zer0tonin/Mikochi) - 浏览远程文件夹，上传、删除、重命名和下载文件，并可将文件流式传输到 VLC/mpv。`MIT` `Go/Docker/K8S`
* [miniserve](https://github.com/svenstaro/miniserve) - 通过 HTTP 提供文件和目录服务的 CLI 工具。`MIT` `Rust`
* [ResourceSpace](https://www.resourcespace.com) - 简单、快速且免费的数字资产管理方案。([Demo](https://www.resourcespace.com/trial), [Source Code](https://www.resourcespace.com/svn)) `BSD-4-Clause` `PHP`
* [slcl](https://codeberg.org/xavidcr/slcl) - 简单轻量的 Web 云存储。`AGPL-3.0` `C`
* [Surfer](https://git.cloudron.io/cloudron/surfer) - 简单的静态文件服务器，提供用于管理文件的 Web UI。`MIT` `Nodejs`
* [TagSpaces](https://www.tagspaces.org/) - 离线、跨平台的文件管理与整理工具，也可用作笔记应用。该应用的 WebDAV 版本可以部署在 Nextcloud 或 ownCloud 等 WebDAV 服务器上。([Demo](https://demo.tagspaces.com), [Source Code](https://github.com/tagspaces/tagspaces)) `AGPL-3.0` `Nodejs`
* [Tiny File Manager](https://tinyfilemanager.github.io) - 基于 PHP 的 Web 文件管理器，简单、快速、轻量，整个管理器仅由一个文件组成。([Demo](https://tinyfilemanager.github.io/demo/), [Source Code](https://github.com/prasathmani/tinyfilemanager)) `GPL-3.0` `PHP`

### <a id="games"></a>游戏

**[`^        back to top        ^`](#awesome-selfhosted)**

多人游戏服务器和[浏览器游戏](https://en.wikipedia.org/wiki/Browser_game)。

*Related: [游戏 - 管理工具与控制面板](#games---administrative-utilities--control-panels)*

* [0 A.D.](https://play0ad.com/) - 跨平台即时战略游戏，以古代战争为主题。([Source Code](https://gitea.wildfiregames.com/0ad/0ad)) `MIT/GPL-2.0/Zlib` `C++/C/deb`
* [A Dark Room](https://github.com/doublespeakgames/adarkroom) - 适用于浏览器的极简文字冒险游戏。([Demo](https://adarkroom.doublespeakgames.com/)) `MPL-2.0` `Javascript`
* [DDraceNetwork](https://ddnet.org/) - DDRace 的合作平台跳跃游戏版本。DDRace 是 Teeworlds 的一个模组，以独特的合作玩法为特色。([Source Code](https://github.com/ddnet/ddnet)) `Zlib` `C++`
* [Digibuzzer](https://digibuzzer.app/) - 围绕已连接的抢答器创建虚拟游戏房间（文档为法语）。([Demo](https://digibuzzer.app/), [Source Code](https://codeberg.org/ladigitale/digibuzzer)) `AGPL-3.0` `Nodejs`
* [Hypersomnia](https://github.com/TeamHypersomnia/Hypersomnia) - 一款竞技型俯视角射击游戏，融合了 Counter-Strike 和 Hotline Miami 的玩法。支持 Linux、Windows、MacOS 和 Web 平台。([Demo](https://hypersomnia.io)) `AGPL-3.0` `C++/Docker`
* [Lila](https://lichess.org/) - 为 lichess.org 提供支持的无广告国际象棋服务器，并提供官方 iOS 和 Android 客户端应用。([Source Code](https://github.com/lichess-org/lila)) `AGPL-3.0` `Scala`
* [Luanti](https://www.luanti.org/) - 体素游戏引擎（前身为 Minetest）。可以游玩众多游戏、按自己的喜好修改游戏模组、制作自己的游戏，或加入多人服务器。([Source Code](https://github.com/luanti-org/luanti)) `LGPL-2.1/MIT/Zlib` `C++/Lua/deb`
* [Mindustry](https://mindustrygame.github.io/) - 类似 Factorio 的塔防游戏。通过建立生产链收集更多资源，并建造复杂的设施。([Source Code](https://github.com/Anuken/Mindustry)) `GPL-3.0` `Java`
* [MTA:SA](https://multitheftauto.com/) `⚠` - 为 Rockstar North 的 Grand Theft Auto 游戏系列添加原本不具备的网络联机功能。([Source Code](https://github.com/multitheftauto/mtasa-blue)) `GPL-3.0` `C++`
* [OpenTTD](https://www.openttd.org/) - 运输大亨模拟游戏。([Source Code](https://github.com/OpenTTD/OpenTTD), [Clients](https://bananas.openttd.org/)) `GPL-2.0` `C++/Docker`
* [piqueserver](https://github.com/piqueserver/piqueserver) - openspades 的服务器。openspades 是一款以可破坏体素世界为背景的第一人称射击游戏。([Clients](https://github.com/yvt/openspades)) `GPL-3.0` `Python/C++`
* [Posio](https://github.com/abrenaut/posio) - 地理知识多人游戏。`MIT` `Python`
* [Razzia](https://github.com/Ralex91/Razzia) - 专为小型活动设计的问答游戏平台（Kahoot! 的替代方案）。`MIT` `Nodejs/Docker`
* [Red Eclipse 2](https://www.redeclipse.net/) - 类似 Unreal Tournament 的竞技场第一人称射击游戏。([Source Code](https://github.com/redeclipse/base)) `Zlib/MIT/CC-BY-SA-4.0` `C/C++/deb`
* [Scribble.rs](https://github.com/scribble-rs/scribble.rs) - 基于 Web 的你画我猜游戏。([Demo](https://scribblers.fly.dev)) `BSD-3-Clause` `Go/Docker`
* [Suroi](https://suroi.io/) - 受 surviv.io 启发的 2D 大逃杀游戏。([Demo](https://suroi.io/), [Source Code](https://github.com/HasangerGames/suroi)) `GPL-3.0` `Nodejs`
* [The Battle for Wesnoth](https://github.com/wesnoth/wesnoth) - 以高幻想世界为背景的回合制战术策略游戏，支持单人游戏以及在线或热座多人对战。`GPL-2.0` `C++/deb`
* [Veloren](https://veloren.net/) - 多人 RPG 游戏，灵感来自 Cube World、Legend of Zelda、Dwarf Fortress 和 Minecraft。([Source Code](https://gitlab.com/veloren/veloren)) `GPL-3.0` `Rust`
* [Zero-K](https://zero-k.info/) - 基于 Springrts 引擎的传统即时战略游戏，注重通过地形改造、物理机制和大量独特单位发挥玩家的创造力，同时保持良好的平衡性，以支持竞技对战。([Source Code](https://github.com/ZeroK-RTS/Zero-K)) `GPL-2.0` `Lua`

### <a id="games---administrative-utilities--control-panels"></a>游戏 - 管理工具与控制面板

**[`^        back to top        ^`](#awesome-selfhosted)**

用于管理游戏服务器和游戏库的工具。

*Related: [游戏](#games)*

* [auto-mcs](https://www.auto-mcs.com) - 跨平台 Minecraft 服务器管理工具。([Source Code](https://github.com/macarooni-man/auto-mcs)) `AGPL-3.0` `Python`
* [Calagopus](https://calagopus.com) - 现代化游戏服务器管理面板。以业界领先的性能部署、监控和管理 Minecraft、Hytale 及其他游戏服务器。([Source Code](https://github.com/calagopus/panel)) `MIT` `Rust/Docker/deb`
* [Crafty Controller](https://craftycontrol.com/) - Minecraft 启动器和管理工具，用户可以通过友好的界面启动和管理 Minecraft 服务器。([Source Code](https://gitlab.com/crafty-controller/crafty-4)) `GPL-3.0` `Docker/Python`
* [Drop](https://droposs.org) - 游戏分发平台，旨在高效分发和共享无 DRM 保护的游戏（Steam、GameVault 的替代方案）。([Source Code](https://github.com/Drop-OSS/drop), [Clients](https://github.com/Drop-OSS/drop-app)) `AGPL-3.0` `Docker`
* [EasyWI](https://easy-wi.com) - Web 界面，可用于管理游戏服务器等服务器守护进程。此外还提供 CMS，其中包含完全自动化的游戏服务器和语音服务器租赁服务。([Source Code](https://github.com/easy-wi/developer/)) `GPL-3.0` `PHP/Shell`
* [GameAP](https://gameap.com/) - 游戏管理面板，可在 Linux 和 Windows 上管理游戏服务器。([Demo](https://demo.gameap.com/), [Source Code](https://github.com/gameap/gameap), [Clients](https://plugins.gameap.dev/)) `MIT` `Go/Docker`
* [Gameyfin](https://gameyfin.org) - 电子游戏库管理工具，支持自动扫描、Web 访问、下载和插件扩展。([Source Code](https://github.com/gameyfin/gameyfin)) `AGPL-3.0` `Docker`
* [Gaseous Server](https://github.com/gaseous-project/gaseous-server) `⚠` - 游戏 ROM 管理工具，内置基于 Web 的模拟器，可通过多个数据源识别游戏并获取元数据。`AGPL-3.0` `Docker/.NET`
* [Lancache](https://lancache.net) `⚠` - 轻松实现 LAN Party 游戏缓存。([Source Code](https://github.com/lancachenet/monolithic)) `MIT` `Docker/Shell`
* [LinuxGSM](https://linuxgsm.com/) - 用于在 Linux 上部署和管理专用游戏服务器的 CLI 工具，支持 120 多款游戏。([Source Code](https://github.com/GameServerManagers/LinuxGSM)) `MIT` `Shell`
* [Minus Games](https://accessory.github.io/minus_games_user_guide) - 在多个设备之间同步游戏及存档文件。([Source Code](https://github.com/Accessory/minus_games)) `MIT` `Rust`
* [Ownfoil](https://github.com/a1ex4/ownfoil) - Nintendo Switch 游戏库管理工具，支持自动化管理任务（文件识别与整理、缺失的更新/DLC），可将游戏库提供给 Switch 上多个受支持的客户端使用，并支持商店自定义和多用户身份验证。`AGPL-3.0` `Docker/Python`
* [Pelican Panel](https://pelican.dev/) - 用于轻松管理游戏服务器的 Web 应用程序，提供友好的界面，支持服务器部署、配置和管理，并配备服务器监控工具及丰富的自定义选项（Pterodactyl 的分支项目）。([Source Code](https://github.com/pelican/panel)) `AGPL-3.0` `PHP/Docker`
* [PKVault](https://github.com/Chnapy/PKVault) - 集中式 Pokémon 存储管理和 Pokédex 应用（Pokémon Home 的替代方案）。([Demo](https://pkvault-demo.chnapy.dev)) `GPL-3.0` `Docker`
* [Pterodactyl](https://pterodactyl.io/) - 游戏服务器管理面板，为终端用户提供直观的 UI。([Source Code](https://github.com/pterodactyl/panel)) `MIT` `PHP`
* [PufferPanel](https://www.pufferpanel.com/) - 面向小型网络和游戏服务器提供商的游戏服务器管理面板。([Source Code](https://github.com/pufferpanel/pufferpanel)) `Apache-2.0` `Go`
* [RetroArr](https://retroarr.app) `⚠` - 面向 PC 和复古游戏主机的游戏库管理工具，支持元数据抓取、索引器搜索、下载自动化和基于浏览器的模拟（RomM 的替代方案）。([Source Code](https://github.com/RiDDiX/RetroArr)) `MIT` `Docker/.NET`
* [Retrom](https://github.com/JMBeresford/retrom) - 私有云游戏库分发服务器及前端/启动器。`GPL-3.0` `Docker/Rust`
* [RomM](https://romm.app/) `⚠` - 用于整理、补充元数据和游玩复古游戏的 ROM 管理工具，支持 400 多个平台。([Demo](https://demo.romm.app/), [Source Code](https://github.com/rommapp/romm)) `AGPL-3.0` `Docker`
* [SourceBans++](https://sbpp.github.io/) - 用于管理运行在 Source 引擎上的游戏的管理员、封禁和通信系统。([Source Code](https://github.com/sbpp/sourcebans-pp)) `CC-BY-SA-4.0` `PHP`
* [Sunshine](https://app.lizardbyte.dev/Sunshine/) - 面向 Moonlight 的远程游戏串流主机，支持最高 120 FPS 和 4K 分辨率。([Source Code](https://github.com/SunshineStream/Sunshine)) `GPL-3.0` `C++/deb/Docker`

### <a id="genealogy"></a>家谱

**[`^        back to top        ^`](#awesome-selfhosted)**

[家谱软件](https://en.wikipedia.org/wiki/Genealogy_software) 用于记录、整理和发布家谱数据。

* [Genea.app](https://www.genea.app/) - 注重隐私保护的家谱工具，任何人都可以使用它创建或编辑自己的家谱。数据以 GEDCOM 格式存储，所有处理工作均在浏览器中完成。([Source Code](https://github.com/genea-app/genea-app)) `MIT` `Javascript`
* [Genealogy](https://genealogy.kreaweb.be/) - 记录家庭成员及其关系，并构建家谱。([Demo](https://genealogy.kreaweb.be/), [Source Code](https://github.com/MGeurts/genealogy)) `MIT` `PHP`
* [GeneWeb](https://github.com/geneweb/geneweb/wiki) - 可离线使用，也可作为 Web 服务运行的家谱软件。([Source Code](https://github.com/geneweb/geneweb)) `GPL-2.0` `OCaml`
* [Gramps Web](https://www.grampsweb.org/) - 用于协作式家谱管理的 Web 应用，基于 Gramps 桌面家谱应用开发，并与其兼容互通。([Demo](https://gramps-project.github.io/gramps-web-api/), [Source Code](https://github.com/gramps-project/gramps-web-api)) `AGPL-3.0` `Docker`
* [webtrees](https://www.webtrees.net) - 领先的在线协作式家谱应用程序。([Demo](https://dev.webtrees.net/demo-stable/index.php?ctype=gedcom\&ged=demo), [Source Code](https://github.com/fisharebest/webtrees)) `GPL-3.0` `PHP`

### <a id="generative-artificial-intelligence-genai"></a>生成式人工智能（GenAI）

**[`^        back to top        ^`](#awesome-selfhosted)**

[生成式人工智能（GenAI）](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) 是人工智能的一个子领域，通过生成模型生成文本、图像、视频或其他形式的数据。

* * [Agenta](https://agenta.ai/) - 用于提示词管理、LLM 评估和可观测性的 LLMOps 平台。通过协作式提示词工程，构建、评估和监控可用于生产环境的 LLM 应用。([Source Code](https://github.com/agenta-ai/agenta)) `MIT` `Docker`
* * [AnythingLLM](https://anythingllm.com/) - 一体化桌面端和 Docker AI 应用，内置 RAG、AI 智能体、无代码智能体构建器、MCP 兼容性等功能。([Source Code](https://github.com/Mintplex-Labs/anything-llm)) `MIT` `Nodejs/Docker`
* * [GoModel](https://gomodel.enterpilot.io/) - 使用 Go 编写的 AI 网关，为多个 LLM 提供商提供统一的 OpenAI 兼容 API，并支持美元成本跟踪、预算管理、使用情况分析、护栏、缓存和管理控制台。([Source Code](https://github.com/ENTERPILOT/GoModel)) `MIT` `Go/Docker`
* * [Khoj](https://khoj.dev/) - 你的 AI 第二大脑。可以从网络或个人文档中获取答案、构建自定义智能体、安排自动化任务并开展深度研究。将任何在线或本地 LLM 转变为个人专属的自主 AI 助手。([Demo](https://app.khoj.dev/), [Source Code](https://github.com/khoj-ai/khoj)) `AGPL-3.0` `Python/Docker`
* * [LibreChat](https://www.librechat.ai) `⚠` - 增强型 ChatGPT 兼容 AI 聊天界面，支持多个 AI 提供商、多用户身份验证、消息搜索和插件。([Demo](https://chat.librechat.ai), [Source Code](https://github.com/LibreChat-AI/LibreChat)) `MIT` `Nodejs/Docker`
* * [LLM Harbor](https://github.com/av/harbor) - 容器化 LLM 工具包。通过简洁的 CLI 运行 LLM 后端、API、前端及其他附加服务。 `Apache-2.0` `Docker/Shell`
* * [LLMKube](https://llmkube.com) - 用于 LLM 推理的 Kubernetes operator，支持可插拔运行时（llama.cpp、vLLM、TGI、Ollama、vllm-swift）、多 GPU 分片、NVIDIA CUDA 和 Apple Silicon Metal，以及 OpenAI 兼容 API。([Source Code](https://github.com/defilantech/LLMKube)) `Apache-2.0` `Go/Docker/K8S`
* * [Local Deep Research](https://github.com/LearningCircuit/local-deep-research) - AI 驱动的深度研究工具，支持多来源搜索（arXiv、PubMed、网络）、PDF 文本提取和加密本地存储。`MIT` `Docker/Python`
* * [LocalAI](https://localai.io/) - 在本地运行 AI 模型并生成图像和音频（OpenAI 和 Claude 的替代方案）。([Source Code](https://github.com/mudler/LocalAI), [Clients](https://localai.io/gallery.html)) `MIT` `Docker/K8S`
* * [Ollama](https://ollama.com/) - 轻松部署和运行 Llama 3.3、DeepSeek-R1、Phi-4、Gemma 3 等大型语言模型。([Source Code](https://github.com/ollama/ollama)) `MIT` `Docker/Python`
* * [Onyx Community Edition](https://onyx.app) - 兼容任何 LLM 的聊天界面。内置智能体、网络搜索、RAG、MCP、深度研究、连接 40 多种知识源的连接器等高级功能。([Source Code](https://github.com/onyx-dot-app/onyx)) `MIT` `Docker/K8S`
* * [Open-WebUI](https://openwebui.com) - 易于使用的 AI 界面，支持 Ollama 和 OpenAI API。([Source Code](https://github.com/open-webui/open-webui)) `BSD-3-Clause` `Docker/Python`
* * [SlopTotal](https://sloptotal.com) - 在自己的硬件上运行 23 种开放检测器，通过展示每个检测引擎的评分来识别 AI 生成的文本。([Demo](https://sloptotal.com), [Source Code](https://github.com/pablocaeg/sloptotal)) `MIT` `Python/Docker`
* * [Vane](https://github.com/ItzCrazyKns/Vane) - AI 驱动的搜索引擎（Perplexity AI 的替代方案）。`MIT` `Docker`

### <a id="groupware"></a>群件

**[`^        back to top        ^`](#awesome-selfhosted)**

协作软件或[群件](https://en.wikipedia.org/wiki/Collaborative_software)旨在帮助共同完成某项任务的人们实现目标。群件通常将文件共享、日历/事件管理、预约安排、地址簿等多种服务整合到一个统一的应用程序中。

*Related: [预订与日程安排](#booking-and-scheduling)*

* * [Citadel](https://www.citadel.org/) - 群件平台，包含电子邮件、日历/日程安排、地址簿、论坛、邮件列表、即时消息、Wiki 和博客引擎、RSS 聚合等功能。([Source Code](https://www.citadel.org/source.html)) `GPL-3.0` `C/Docker/Shell`
* * [Colanode](https://colanode.com) - 协作套件，提供实时消息、富文本页面、文件管理和动态数据库，专为离线工作场景设计（Slack、Notion 的替代方案）。([Source Code](https://github.com/colanode/colanode)) `Apache-2.0` `K8S/Docker`
* * [Cozy Cloud](https://cozy.io/) - 个人云平台，可用于管理和同步文件、笔记、联系人、密码和文档。([Source Code](https://github.com/cozy/), [Clients](https://github.com/cozy/cozy-store)) `GPL-3.0` `Nodejs`
* * [Digipad](https://digipad.app/) - 用于创建协作式数字记事板的在线应用程序（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digipad)) `AGPL-3.0` `Nodejs`
* * [Digistorm](https://digistorm.app/) - 创建协作式问卷、测验、头脑风暴和词云（文档为法语）。([Demo](https://digistorm.app/), [Source Code](https://codeberg.org/ladigitale/digistorm)) `AGPL-3.0` `Nodejs`
* * [Digiwall](https://digiwall.app/) - 创建多媒体协作墙，支持现场协作和远程协作（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digiwall)) `AGPL-3.0` `Nodejs`
* * [egroupware](https://www.egroupware.org/) - 软件套件，包含日历、地址簿、记事本、项目管理工具、客户关系管理（CRM）工具、知识管理工具、Wiki 和 CMS。([Source Code](https://github.com/EGroupware/egroupware)) `GPL-2.0` `PHP`
* * [Group Office](https://www.group-office.com) - 面向企业的 CRM 和群件工具。支持在线与同事和客户共享项目、日历、文件及电子邮件。([Source Code](https://github.com/Intermesh/groupoffice/)) `AGPL-3.0` `PHP`
* * [Openmeetings](https://openmeetings.apache.org/index.html) - 视频会议、即时消息、白板、协作文档编辑及其他群件工具，利用 Red5 Streaming Server 的 API 函数实现远程调用和流媒体传输。([Source Code](https://github.com/apache/openmeetings)) `Apache-2.0` `Java`
* * [SOGo](https://www.sogo.nu/) - SOGo 提供多种方式来访问日历和消息数据。支持 CalDAV、CardDAV、GroupDAV 和 ActiveSync，同时兼容原生 Outlook 客户端，并提供 Web 界面。([Demo](https://demo.sogo.nu/SOGo/), [Source Code](https://github.com/Alinto/sogo)) `LGPL-2.1` `Objective-C`
* * [Tine](https://www.tine-groupware.de/) - 面向企业和组织的数字协作软件。Tine 集成了强大的群件功能和实用的附加组件，让团队日常协作更加轻松。([Source Code](https://github.com/tine-groupware/tine)) `AGPL-3.0` `Docker`
* * [Tracim](https://github.com/tracim/tracim) - 团队协作平台，支持文件、讨论串、笔记、日程等功能。`AGPL-3.0/LGPL-3.0/MIT` `Python`
* * [Zimbra Collaboration](https://www.zimbra.com/) - 电子邮件、日历和协作服务器，提供 Web 界面及丰富的集成能力。([Source Code](https://github.com/zimbra)) `GPL-2.0/CPAL-1.0` `Java`

### <a id="health-and-fitness"></a>健康与健身

**[`^        back to top        ^`](#awesome-selfhosted)**

[医疗](https://en.wikipedia.org/wiki/Medical_software)、[健康](https://en.wikipedia.org/wiki/Health_information_technology)和[健身](https://en.wikipedia.org/wiki/Fitness_tracker)软件。

* [Endurain](https://docs.endurain.com/) - 健身追踪服务，旨在让用户完全掌控自己的数据和托管环境。([源代码](https://codeberg.org/endurain-project/endurain)) `AGPL-3.0` `Docker`
* [FitTrackee](https://docs.fittrackee.org/) - 简单的锻炼和活动追踪器。([源代码](https://github.com/SamR1/FitTrackee)) `AGPL-3.0` `Python/Docker`
* [Mere Medical](https://meremedical.co/) `⚠` - 将 Epic MyChart、Cerner 和 OnPatient 患者门户中的所有医疗记录集中管理。注重隐私，采用离线优先设计。([演示](https://demo.meremedical.co), [源代码](https://github.com/cfu288/mere-medical)) `GPL-3.0` `Docker/Nodejs`
* [NutriTrace](https://traceapps.github.io/docs/) - 营养与饮食追踪器，支持条形码扫描、可穿戴设备集成（Fitbit、Withings、Garmin、Health Connect）、动态热量目标、多用户共享，以及内置 AI 助手（可替代 MyFitnessPal 和 Cronometer）。([源代码](https://github.com/TraceApps/nutritrace)) `AGPL-3.0` `Docker`
* [OpenELIS Global](https://openelis-global.org) - 面向临床、公共卫生、环境及媒介监测实验室的实验室信息系统（LIS/LIMS）。原生支持 FHIR，并提供分析仪集成（ASTM/HL7）、质量控制和国家级报告功能。([演示](https://openelis-global.org/getting-started/demo/), [源代码](https://github.com/DIGI-UW/OpenELIS-Global-2)) `MPL-2.0` `Java/Docker`
* [OpenEMR](https://www.open-emr.org/) - 电子健康记录和医疗机构管理解决方案。([演示](https://www.open-emr.org/demo/), [源代码](https://github.com/openemr/openemr)) `GPL-3.0` `PHP/Docker`
* [wger](https://wger.de/) - 基于 Web 的个人锻炼、健身和体重记录与追踪工具。也可用作简单的健身房管理工具，并提供完整的 REST API。([演示](https://wger.de/en/dashboard), [源代码](https://github.com/wger-project/wger)) `AGPL-3.0` `Python/Docker`

### <a id="human-resources-management-hrm"></a>人力资源管理（HRM）

**[`^        back to top        ^`](#awesome-selfhosted)**

[人力资源管理系统](https://en.wikipedia.org/wiki/Human_resource_management_system)整合了多个系统和流程，以便轻松管理[人力资源](https://en.wikipedia.org/wiki/Human_resources)、业务流程和数据。

* [admidio](https://www.admidio.org/) - 适用于组织和团体网站的用户管理系统。该系统采用灵活的角色模型，可映射组织的结构和权限。([演示](https://www.admidio.org/demo/), [源代码](https://github.com/Admidio/admidio)) `GPL-2.0` `PHP/Docker`
* [Frappe HR](https://frappe.io/hr) - 完整的 HRMS 解决方案，包含 13 个以上的模块，涵盖员工管理、入职管理、休假管理、薪资管理、税务管理等功能。([源代码](https://github.com/frappe/hrms)) `GPL-3.0` `Docker/Python/Nodejs`
* [MintHCM](https://minthcm.org/) - 基于两款知名企业应用 SugarCRM Community Edition 和 SuiteCRM 构建的人力资本管理工具。([源代码](https://github.com/minthcm/minthcm)) `AGPL-3.0` `PHP`

### <a id="identity-management"></a>身份管理

**[`^        back to top        ^`](#awesome-selfhosted)**

[身份管理](https://en.wikipedia.org/wiki/Identity_management)（IdM），也称为身份与访问管理（IAM 或 IdAM），是一套策略和技术框架，用于确保正确的用户能够适当访问技术资源。

**请访问 [awesome-sysadmin/身份管理](https://github.com/awesome-foss/awesome-sysadmin#identity-management)**

### <a id="internet-of-things-iot"></a>物联网（IoT）

**[`^        back to top        ^`](#awesome-selfhosted)**

[物联网](https://en.wikipedia.org/wiki/Internet_of_things)是指配备传感器、处理能力、软件及其他技术的物理对象，这些对象通过互联网与其他设备连接并交换数据。

*Related: [自动化](#automation)*

* [Domoticz](https://www.domoticz.com/) - 家庭自动化系统，可用于监控和配置各种设备，例如灯具、开关，以及温度、降雨量、风速、UV、用电量、燃气、水量等各类传感器和计量设备。([Source Code](https://github.com/domoticz/domoticz), [Clients](https://github.com/domoticz/domoticz-android)) `GPL-3.0` `C/C++/Docker/Shell`
* [EMQX](https://www.emqx.com/) - 可扩展的 MQTT Broker。可在单个集群中连接超过 1 亿台 IoT 设备，并以 1ms 的延迟实现每秒 100 万条消息的吞吐量，传输和处理实时 IoT 数据。([Demo](https://www.emqx.com/en/mqtt/public-mqtt5-broker), [Source Code](https://github.com/emqx/emqx)) `Apache-2.0` `Docker/Erlang`
* [evcc](https://evcc.io/) - 可扩展的电动汽车充电控制器和家庭能源管理系统。([Source Code](https://github.com/evcc-io/evcc)) `MIT` `deb/Docker/Go`
* [FHEM](https://fhem.de/fhem.html) - 自动执行家庭中的常见任务，例如控制灯具和供暖设备。还可用于记录温度或电力消耗等事件。支持通过 Web 或智能手机前端、telnet 或直接通过 TCP/IP 进行控制。([Source Code](https://svn.fhem.de/trac)) `GPL-3.0` `Perl`
* [FlowForge](https://flowforge.com/) - 以可靠、可扩展且安全的方式部署 Node-RED 应用程序。FlowForge 平台为 Node-RED 开发团队提供 DevOps 能力。([Source Code](https://github.com/FlowFuse/flowfuse)) `Apache-2.0` `Nodejs/Docker/K8S`
* [FMD Server](https://fmd-foss.org) - 用于与 FMD（Find My Device）Android 应用通信的服务器，可定位和控制你的设备。([Source Code](https://gitlab.com/fmd-foss/fmd-server), [Clients](https://gitlab.com/fmd-foss/fmd-android)) `GPL-3.0` `Docker/Go`
* [Gladys](https://gladysassistant.com/) - 以隐私保护为首要目标的家庭助理。([Source Code](https://github.com/GladysAssistant/Gladys)) `Apache-2.0` `Nodejs/Docker`
* [Home Assistant](https://home-assistant.io/) - 家庭自动化平台。([Demo](https://home-assistant.io/demo/), [Source Code](https://github.com/home-assistant/core)) `Apache-2.0` `Python/Docker`
* [ioBroker](https://www.iobroker.net/) - 物联网集成平台，专注于楼宇自动化、智能计量、辅助生活、流程自动化、可视化和数据记录。([Source Code](https://github.com/ioBroker/ioBroker)) `MIT` `Nodejs`
* [LHA](https://github.com/javalikescript/lha) - 轻量级家庭自动化应用，可通过 Blockly、HTML 或 Lua 进行全面扩展。内置 ConBee、Philips Hue 和 Z-Wave JS 等扩展。 `MIT` `Lua`
* [Node RED](https://nodered.org/) - 基于浏览器的流程编辑器，可帮助你连接硬件设备、API 和在线服务，从而构建 IoT 解决方案。([Source Code](https://github.com/node-red/node-red)) `Apache-2.0` `Nodejs/Docker`
* [Onloc](https://onloc.app) - 实时追踪和分享你的位置，并可控制和锁定被盗或丢失的手机。([Source Code](https://github.com/onloc-app/onloc-api), [Clients](https://github.com/onloc-app/onloc-android)) `AGPL-3.0` `Docker`
* [openHAB](https://www.openhab.org) - 不依赖特定供应商或技术的家庭自动化软件。([Source Code](https://github.com/openhab/openhab-core)) `EPL-2.0` `Java`
* [OpenRemote](https://openremote.io) - 提供 IoT 资产管理、流程规则和 WHEN-THEN 规则、数据可视化以及边缘网关。([Demo](https://demo.openremote.io/), [Source Code](https://github.com/openremote/core)) `AGPL-3.0` `Java`
* [polluSensWeb](https://wespeakenglish.github.io/polluSensWeb/) - 基于 Web 的串口接口和图表工具，用于可视化和记录 UART 污染传感器（PM2.5、VOC 等）的数据。支持实时数据采集、动态图表、CSV 导出和 Webhook 集成。([Demo](https://wespeakenglish.github.io/polluSensWeb/), [Source Code](https://github.com/WeSpeakEnglish/polluSensWeb), [Clients](https://github.com/WeSpeakEnglish/polluSensWeb/releases)) `MIT` `Javascript`
* [SIP Irrigation Control](https://dan-in-ca.github.io/SIP/) - 用于控制喷灌和灌溉系统的软件。([Source Code](https://github.com/Dan-in-CA/SIP)) `GPL-3.0` `Python`
* [SOLECTRUS](https://solectrus.de) - 光伏能源仪表盘，可展示能源生产和消耗情况，并计算相关成本与节省金额。([Demo](https://demo.solectrus.de), [Source Code](https://github.com/solectrus/solectrus)) `AGPL-3.0` `Docker`
* [Tasmota](https://tasmota.com) - 适用于 ESP 设备的固件。提供快速配置和更新，实现完全本地化控制。支持通过 MQTT、Web UI、HTTP 或串口进行控制，并可使用定时器、规则或脚本实现自动化。可与家庭自动化解决方案集成。([Source Code](https://github.com/arendst/Tasmota)) `GPL-3.0` `C/C++`
* [Thingsboard](https://thingsboard.io/) - IoT 平台，提供设备管理、数据采集、处理和可视化功能。([Demo](https://demo.thingsboard.io/signup), [Source Code](https://github.com/thingsboard/thingsboard)) `Apache-2.0` `Java/Docker/K8S`
* [WebThings Gateway](https://webthings.io/gateway/) - Web of Things 的实现，包括 WebThings Gateway 和 WebThings Framework。([Source Code](https://github.com/WebThingsIO/gateway)) `MPL-2.0` `Nodejs`

### <a id="inventory-management"></a>库存管理

**[`^        back to top        ^`](#awesome-selfhosted)**

[库存管理软件](https://en.wikipedia.org/wiki/Inventory_management_software).

*Related: [资金、预算与管理](#money-budgeting--management), [资源规划](#resource-planning)*

*另请参阅： [awesome-sysadmin/IT 资产管理](https://github.com/awesome-foss/awesome-sysadmin#it-asset-management)*

* [Cannery](https://cannery.app) - 枪支和弹药追踪应用。([Source Code](https://gitlab.com/shibaobun/cannery)) `AGPL-3.0` `Docker`
* [CellarBoss](https://cellarboss.org) - 葡萄酒库存管理系统。([Source Code](https://github.com/CellarBoss/cellarboss)) `GPL-3.0` `Docker/Nodejs`
* [DVinyl](https://github.com/Kyonew/DVinyl) `⚠` - 现代化实体媒体收藏管理工具，支持黑胶唱片、CD、磁带、书籍、电影和电子游戏。 `MIT` `Nodejs/Docker`
* [HomeBox (SysAdminsMedia)](https://homebox.software/) - 面向家庭用户的库存管理与物品整理系统。([Demo](https://demo.homebox.software/), [Source Code](https://github.com/sysadminsmedia/homebox)) `AGPL-3.0` `Docker/Go`
* [Inventaire](https://inventaire.io/welcome) - 协作式资源映射项目，目前主要专注于利用 Wikidata 和 ISBN 探索书籍映射。([Source Code](https://codeberg.org/inventaire/inventaire)) `AGPL-3.0` `Nodejs`
* [Inventree](https://docs.inventree.org/en/latest/) - 库存管理系统，提供直观的零部件管理和库存控制功能。([Demo](https://inventree.org/demo), [Source Code](https://github.com/inventree/InvenTree)) `MIT` `Python`
* [Open QuarterMaster](https://openquartermaster.com/) - 功能强大的库存管理系统，专为灵活性和可扩展性而设计。([Source Code](https://github.com/Epic-Breakfast-Productions/OpenQuarterMaster)) `GPL-3.0` `deb/Docker`
* [Part-DB](https://docs.part-db.de/) - 用于管理电子元器件的库存管理系统。([Demo](https://demo.part-db.de/en/), [Source Code](https://github.com/Part-DB/Part-DB-server)) `AGPL-3.0` `Docker/PHP/Nodejs`
* [Spoolman](https://github.com/Donkie/Spoolman) - 用于追踪 3D 打印机耗材线轴库存。 `MIT` `Docker/Python`

### <a id="knowledge-management-tools"></a>知识管理工具

**[`^        back to top        ^`](#awesome-selfhosted)**

[知识管理](https://en.wikipedia.org/wiki/Knowledge_management) 是一系列与知识和信息的创建、共享、使用及管理相关的方法。

*Related: [笔记与编辑器](#note-taking--editors), [Wiki](#wikis), [数据库管理](#database-management)*

* [Atomic Server](https://atomicserver.eu/) - 知识图谱数据库，支持文档（类似 Notion）、表格、搜索以及功能强大的关联数据 API。轻量、速度快，且无需运行时依赖。([Demo](https://atomicdata.dev/), [Source Code](https://github.com/ontola/atomic-server)) `MIT` `Docker/Rust`
* [Digimindmap](https://ladigitale.dev/digimindmap/#/) - 用于创建简单思维导图的工具（文档为法语）。([Demo](https://ladigitale.dev/digimindmap/#/), [Source Code](https://codeberg.org/ladigitale/digimindmap)) `AGPL-3.0` `Nodejs/PHP`
* [LibreKB](https://librekb.com/) - 基于 Web 的知识库解决方案。一个简单的 Web 应用，只要服务器或托管服务支持 PHP 和 MySQL，基本都可以运行。([Source Code](https://github.com/michaelstaake/LibreKB/)) `GPL-3.0` `PHP`
* [Marmot](https://marmotdata.io) - 数据目录工具，用于发现和组织整个技术栈中的数据资产，包括数据库、API、消息队列和数据管道。([Demo](https://demo.marmotdata.io), [Source Code](https://github.com/marmotdata/marmot)) `MIT` `Docker`
* [memEx](https://memex-app.shibao.dev) - 结构化个人知识库，设计灵感来自 Zettelkasten 和 org-mode。([Source Code](https://gitlab.com/shibaobun/memex)) `AGPL-3.0` `Docker`
* [SiYuan](https://b3log.org/siyuan/) - 注重隐私的个人知识管理软件，使用 TypeScript 和 Golang 编写。([Source Code](https://github.com/siyuan-note/siyuan)) `AGPL-3.0` `Docker/Go`
* [TeamMapper](https://github.com/b310-digital/teammapper) - 自行托管并创建思维导图。与团队成员共享思维导图会话，实时协作编辑思维导图。([Demo](https://map.kits.blog)) `MIT` `Docker/Nodejs`

### <a id="learning-and-courses"></a>学习与课程

**[`^        back to top        ^`](#awesome-selfhosted)**

帮助开展教育和学习的工具及软件。

* [Canvas LMS](https://www.instructure.com/canvas/) - 学习管理系统（LMS），致力于革新教育方式。([Source Code](https://github.com/instructure/canvas-lms)) `AGPL-3.0` `Ruby`
* [Chamilo LMS](https://chamilo.org/) - 创建虚拟校园，用于提供在线或半在线培训。([Source Code](https://github.com/chamilo/chamilo-lms)) `GPL-3.0` `PHP`
* [Digiscreen](https://ladigitale.dev/digiscreen/) - 适用于线下或远程课堂的交互式白板/背景墙（文档为法语）。([Demo](https://ladigitale.dev/digiscreen/), [Source Code](https://codeberg.org/ladigitale/digiscreen)) `AGPL-3.0` `Nodejs/PHP`
* [Digitools](https://ladigitale.dev/digitools) - 一组简单的工具，用于辅助开展线下或远程课程（文档为法语）。([Demo](https://ladigitale.dev/digitools/), [Source Code](https://codeberg.org/ladigitale/digitools)) `AGPL-3.0` `PHP`
* [edX](https://www.edx.org/) - 为 edX.org 网站提供支持的在线学习平台。([Source Code](https://github.com/edx/)) `AGPL-3.0` `Python`
* [Gibbon](https://gibbonedu.org/) - 灵活的学校管理平台，旨在改善教师、学生、家长和管理人员的工作与生活。([Source Code](https://github.com/GibbonEdu/core)) `GPL-3.0` `PHP`
* [Helium](https://www.heliumedu.com) - 采用颜色编码的学生学习计划工具，可管理课程、作业、成绩和笔记，并支持智能通知和多设备同步。([Demo](https://app.heliumedu.com), [Source Code](https://github.com/inertlabs/platform)) `MIT` `Python/Docker`
* [ILIAS](https://www.ilias.de) - 功能强大的学习管理系统，可满足各种教学需求。([Demo](https://demo.ilias.de), [Source Code](https://github.com/ILIAS-eLearning/ILIAS)) `GPL-3.0` `PHP`
* [INGInious](https://inginious.org/?lang=en) - 智能评分系统，可对学生编写的代码进行安全、自动化的测试。([Source Code](https://github.com/INGInious/INGInious), [Clients](https://github.com/INGInious/plugins)) `AGPL-3.0` `Python/Docker`
* [Moodle](https://moodle.org/) - 学习与课程平台，拥有全球规模最大的社区之一。([Demo](https://moodle.org/demo/), [Source Code](https://git.moodle.org/gw)) `GPL-3.0` `PHP`
* [Open eClass](https://www.openeclass.org/) - 功能完善的在线学习解决方案，可提升教学与学习效果。([Demo](https://demo.openeclass.org/), [Source Code](https://github.com/gunet/openeclass)) `GPL-2.0` `PHP`
* [OpenOLAT](https://www.openolat.com/?lang=en) - 用于教学、教育、评估和交流的学习管理系统。([Demo](https://learn.olat.com), [Source Code](https://github.com/OpenOLAT/OpenOLAT)) `Apache-2.0` `Java`
* [QST](https://qstonline.org) - 在线测评软件。从手机上的快速测验到大规模、高风险、有人监考的桌面考试，都能轻松、安全且经济地完成。([Demo](https://qstonline.org/free_account.htm), [Source Code](https://sourceforge.net/projects/qstonline/)) `GPL-2.0` `Perl`
* [RELATE](https://documen.tician.de/relate/) - 课程管理软件包，提供灵活的规则、统计信息、多课程支持和班级日历等功能。([Source Code](https://github.com/inducer/relate)) `MIT` `Python`
* [RosarioSIS](https://www.rosariosis.org/) - 用于学校管理的学生信息系统，包含学生人口统计信息、成绩、课程安排、考勤、学生账单、纪律管理和餐饮服务等模块。([Demo](https://www.rosariosis.org/demo/), [Source Code](https://gitlab.com/francoisjacquet/rosariosis/)) `GPL-2.0` `PHP`

### <a id="manufacturing"></a>制造业

**[`^        back to top        ^`](#awesome-selfhosted)**

用于管理 [3D 打印机](https://en.wikipedia.org/wiki/3D_printing)、[CNC 机床](https://en.wikipedia.org/wiki/Numerical_control)及其他实体制造设备的软件。

* [CNCjs](https://cnc.js.org/) - 适用于运行 Grbl、Smoothieware 或 TinyG 的 CNC 铣床控制器的 Web 界面。([Source Code](https://github.com/cncjs/cncjs/)) `MIT` `Nodejs`
* [Fluidd](https://docs.fluidd.xyz/) - 面向 Klipper 3D 打印机固件的轻量、响应迅速的用户界面。([Source Code](https://github.com/fluidd-core/fluidd)) `GPL-3.0` `Docker/Nodejs`
* [LinuxCNC](https://www.linuxcnc.org/) - 基于 Linux 的 CNC 机床控制器，可驱动铣床、车床、3D 打印机、激光切割机、等离子切割机、机械臂、六足机器人等设备。([Source Code](https://github.com/LinuxCNC/linuxcnc)) `GPL-2.0/LGPL-3.0` `C/deb`
* [Mainsail](https://docs.mainsail.xyz/) - 面向 Klipper 3D 打印机固件的现代化响应式用户界面。可通过任意设备从任何地点控制和监控打印机。([Source Code](https://github.com/mainsail-crew/mainsail)) `GPL-3.0` `Docker/Python`
* [Manyfold](https://manyfold.app) - 用于管理 3D 打印文件的数字资产管理工具，支持 STL、OBJ、3MF 等格式。([Source Code](https://github.com/manyfold3d/manyfold)) `MIT` `Docker`
* [Octoprint](https://octoprint.org/) - 简洁易用的 Web 界面，用于控制消费级 3D 打印机。([Source Code](https://github.com/OctoPrint/OctoPrint)) `AGPL-3.0` `Docker/Python`
* [Orkyo Community](https://orkyo.com) - 面向制造团队的生产排程工具，为执行生产任务所需的机器、人员和工具提供统一的计划。([Demo](https://orkyo.com/demo), [Source Code](https://github.com/Kymr10n/orkyo-community)) `AGPL-3.0` `C#/Docker`

### <a id="maps-and-global-positioning-system-gps"></a>地图与全球定位系统（GPS）

**[`^        back to top        ^`](#awesome-selfhosted)**

地图、制图学、[GIS](https://en.wikipedia.org/wiki/Geographic_information_system) 和 [GPS](https://en.wikipedia.org/wiki/Global_Positioning_System) 软件。

*Related: [旅行规划](#travel-organization)*

*另请参阅： [awesome-openstreetmap](https://github.com/osmlab/awesome-openstreetmap), [awesome-gis](https://github.com/sshuair/awesome-gis)*

* * [AdventureLog](https://adventurelog.app) - 旅行记录与行程规划工具。([Demo](https://demo.adventurelog.app/signup), [Source Code](https://github.com/seanmorley15/AdventureLog)) `GPL-3.0` `Docker`
* * [AirTrail](https://airtrail.johan.ohly.dk) - 个人航班追踪系统。([Source Code](https://github.com/johanohly/AirTrail)) `GPL-3.0` `Docker/Nodejs`
* * [Bicimon](https://github.com/knrdl/bicimon) - 基于渐进式 Web 应用（PWA）的自行车速度计。([Demo](https://knrdl.github.io/bicimon/)) `MIT` `Javascript`
* * [Dawarich](https://dawarich.app/) - 可视化位置历史记录、追踪移动轨迹并分析旅行模式，同时完全掌控隐私和数据（Google Timeline，又称 Google Location History 的替代方案）。([Source Code](https://github.com/Freika/dawarich)) `AGPL-3.0` `Docker`
* * [Geo2tz](https://github.com/noandrea/geo2tz) - 根据地理坐标（纬度、经度）获取时区。`MIT` `Go/Docker`
* * [GraphHopper](https://graphhopper.com/) - 基于 OpenStreetMap 的高速路径规划库和服务器。([Source Code](https://github.com/graphhopper/graphhopper)) `Apache-2.0` `Java`
* * [NextGIS Web](https://nextgis.com/nextgis-web/) - Web GIS 服务器，用于地理空间数据管理、Web 地图发布，以及以 QGIS 为核心的协作工作流。([Demo](https://sandbox.nextgis.com), [Source Code](https://github.com/nextgis/nextgisweb)) `GPL-3.0` `Docker`
* * [Nominatim](https://nominatim.org/) - 基于 OpenStreetMap 数据的服务器应用程序，支持地理编码（地址 -> 坐标）和反向地理编码（坐标 -> 地址）。([Source Code](https://github.com/osm-search/Nominatim)) `GPL-2.0` `C`
* * [Open Source Routing Machine (OSRM)](http://project-osrm.org/) - 高性能路径规划引擎，专为处理 OpenStreetMap 数据而设计，提供 HTTP API、C++ 库接口和 Nodejs 封装。([Demo](https://map.project-osrm.org/), [Source Code](https://github.com/Project-OSRM/osrm-backend)) `BSD-2-Clause` `C++`
* * [OpenRouteService](https://openrouteservice.org/) - 路径规划服务，提供路线导航、等时圈、时间与距离矩阵、路线优化等功能。([Demo](https://openrouteservice.org/dev/#/api-docs/introduction), [Source Code](https://github.com/GIScience/openrouteservice)) `GPL-3.0` `Docker/Java`
* * [OpenStreetMap](https://www.openstreetmap.org/) - 一个协作项目，旨在创建免费且可编辑的世界地图。([Source Code](https://github.com/openstreetmap/openstreetmap-website), [Clients](https://wiki.openstreetmap.org/wiki/Software)) `GPL-2.0` `Ruby`
* * [OpenTripPlanner](https://www.opentripplanner.org/) - 基于 OpenStreetMap 数据的多模式出行规划软件，通过使用已发布的 GTFS 格式数据，为用户推荐利用当地公共交通系统的出行路线。([Source Code](https://github.com/opentripplanner/OpenTripPlanner)) `LGPL-3.0` `Java/Javascript`
* * [OwnTracks Recorder](https://github.com/owntracks/recorder) `⚠` - 存储和访问 OwnTracks 位置追踪应用发布的数据。`GPL-2.0` `C/Lua/deb/Docker`
* * [TileServer GL](https://tileserver.readthedocs.io/) - 提供采用 GL 样式的矢量地图和栅格地图。使用 Mapbox GL Native 在服务器端进行渲染。可作为地图瓦片服务器，为 Mapbox GL JS、Android、iOS、Leaflet、OpenLayers 以及通过 WMTS 使用的 GIS 等提供服务。([Source Code](https://github.com/maptiler/tileserver-gl)) `BSD-2-Clause` `Nodejs/Docker`
* * [Traccar](https://www.traccar.org/) - 用于追踪 GPS 位置的 Java 应用程序。支持大量追踪设备和协议，提供 Android 和 iOS 应用，并配备 Web 界面以查看出行轨迹。([Demo](https://demo.traccar.org/), [Source Code](https://github.com/traccar)) `Apache-2.0` `Java`
* * [TRIP](https://itskovacs-trip.netlify.app/) - 简约的 POI 地图追踪与行程规划工具。([Demo](https://itskovacs-trip.netlify.app/home), [Source Code](https://github.com/itskovacs/trip)) `MIT` `Docker`
* * [wanderer](https://github.com/open-wanderer/wanderer) - 轨迹数据库，可上传已记录的轨迹或创建新轨迹，并添加各种元数据，从而构建易于搜索的目录。([Demo](https://demo.wanderer.to)) `AGPL-3.0` `Docker/Go/Nodejs`

### <a id="media-management"></a>媒体管理

**[`^        back to top        ^`](#awesome-selfhosted)**

[数字媒体](https://en.wikipedia.org/wiki/Digital_media)管理工具和软件。

*Related: [自动化](#automation), [媒体流](#media-streaming), [媒体流媒体 - 音频流媒体](#media-streaming---audio-streaming), [媒体流 - 多媒体流](#media-streaming---multimedia-streaming), [媒体流 - 视频流](#media-streaming---video-streaming), [媒体管理](#media-management)*

* [ChannelTube](https://github.com/TheWicklowWolf/ChannelTube) `⚠` - 使用 yt-dlp 按计划定期下载 YouTube 频道中的视频或音频。 `AGPL-3.0` `Docker`
* [Deleterr](https://github.com/rfsbraz/deleterr) - 自动化媒体清理工具，可根据可配置的规则，从 Plex、Sonarr 和 Radarr 中删除已观看及过期的内容。 `MIT` `Docker`
* [Downtify](https://downtify.henriquesebastiao.com) `⚠` - 下载 Spotify 音乐，并保留专辑封面和元数据。 ([Source Code](https://github.com/henriquesebastiao/downtify)) `GPL-3.0` `Docker`
* [Elengrab](https://github.com/neosy/elengrab) - 快速、跨平台的视频和音频下载工具及媒体查看器，支持灵活选择格式和画质。支持 1000 多个网站，包括 YouTube、Instagram、TikTok、Twitch 等。 ([Demo](https://elengrab.n-hub.ru)) `AGPL-3.0` `Go/Docker`
* [HomeTube](https://hometube.latentnoise.dev) `⚠` - Web UI，可将 1700 多个网站的视频和播放列表下载到 Plex 或 Jellyfin 媒体库，支持画质选择、通过 SponsorBlock 移除赞助内容、字幕、片段剪辑以及可靠的播放列表同步。 ([Source Code](https://github.com/EgalitarianMonkey/hometube)) `AGPL-3.0` `Python/Docker`
* [Houndarr](https://av1155.github.io/houndarr/) - 为 Radarr、Sonarr、Lidarr、Readarr 和 Whisparr 定期执行待处理内容搜索。以小批量、限速的方式处理缺失内容和未达到质量升级阈值的项目，并为每个项目设置冷却时间和每小时处理上限，以避免索引器过载。 ([Source Code](https://github.com/av1155/houndarr)) `AGPL-3.0` `Python/Docker`
* [Lidarr](https://lidarr.audio/) - 面向 Usenet 和 BitTorrent 用户的音乐收藏管理工具。 ([Source Code](https://github.com/Lidarr/Lidarr)) `GPL-3.0` `C#/Docker`
* [LidaTube](https://github.com/TheWicklowWolf/LidaTube) `⚠` - 使用 yt-dlp 查找并获取 Lidarr 中缺失的专辑。 `GPL-3.0` `Docker`
* [Lidify](https://github.com/TheWicklowWolf/Lidify) `⚠` - 音乐发现工具，可根据选定的 Lidarr 艺术家，通过 Spotify 或 LastFM 提供音乐推荐。 `MIT` `Docker`
* [Lingarr](https://lingarr.com) - 自动翻译 Radarr 和 Sonarr 媒体库中的字幕文件，支持使用 LibreTranslate、本地 AI 模型或 SaaS 翻译服务。 ([Source Code](https://github.com/lingarr-translate/lingarr)) `AGPL-3.0` `Docker`
* [Medusa](https://github.com/pymedusa/Medusa) - 面向电视剧的自动化视频库管理工具。它会监控喜爱的剧集是否有新剧集发布，并在新剧集上线时自动执行相应操作。 ([Clients](https://github.com/medusajs/nextjs-starter-medusa)) `GPL-3.0` `Python`
* [MeTube](https://github.com/alexta69/metube) - youtube-dl 的 Web GUI，支持播放列表。可从数十个网站下载视频。 `AGPL-3.0` `Python/Nodejs/Docker`
* [MKVPriority](https://github.com/kennethsible/mkvpriority) - 根据可配置的优先级评分选择首选音轨和字幕轨，并设置相应的默认和强制标志。 `MIT` `Python/Docker`
* [MyTube](https://github.com/franklioxygen/MyTube) `⚠` - 适用于 yt-dlp 支持的网站的视频下载和播放工具，支持频道订阅、云端上传以及本地媒体库管理。 ([Demo](https://mytube-demo.vercel.app)) `MIT` `Nodejs/Docker`
* [nefarious](https://lardbit.github.io/nefarious/) - 自动下载电影和电视剧。 ([Source Code](https://github.com/lardbit/nefarious)) `GPL-3.0` `Python`
* [Ombi](https://ombi.io/) - 面向 Plex/Emby 的内容请求系统，可连接 SickRage、CouchPotato 和 Sonarr，并持续增加新功能。 ([Demo](https://app.ombi.io/), [Source Code](https://github.com/Ombi-app/Ombi)) `GPL-2.0` `C#/deb`
* [Pinchflat](https://github.com/kieraneglin/pinchflat) `⚠` - 基于 yt-dlp 构建的 YouTube 内容下载工具。 `AGPL-3.0` `Docker`
* [PodFetch](https://samtv12345.github.io/PodFetch) - 简洁高效的播客下载工具。 ([Source Code](https://github.com/SamTV12345/PodFetch)) `Apache-2.0` `Docker/Rust`
* [Radarr](https://radarr.video/) - 通过 Usenet 和 BitTorrent 自动下载电影（Sonarr 的分支项目）。 ([Source Code](https://github.com/Radarr/Radarr)) `GPL-3.0` `C#/Docker`
* [Ratelog](https://ratelog.org) - 电影追踪和评分应用（Letterboxd 的替代品）。 ([Source Code](https://github.com/golmenero/ratelog)) `AGPL-3.0` `Docker`
* [Reaparr](https://www.reaparr.rocks/) `⚠` - 跨平台 Plex 媒体下载工具，可将其他 Plex 服务器中的媒体无缝添加到自己的媒体库中。 ([Source Code](https://github.com/Reaparr/Reaparr)) `GPL-3.0` `Docker`
* [Seerr](https://github.com/seerr-team/seerr) - 管理媒体库的内容请求，支持 Plex、Jellyfin 和 Emby 媒体服务器（Overseerr 的分支项目）。 `MIT` `Docker/Nodejs`
* [Sonarr](https://sonarr.tv/) - 面向 Usenet 和 BitTorrent 的电视剧自动下载和管理工具。它可以获取、整理并重命名新剧集；当有更高画质的版本可用时，还能自动升级已下载文件的画质。 ([Source Code](https://github.com/Sonarr/Sonarr)) `GPL-3.0` `C#/Docker`
* [TrackWatch](https://trackwatch.emlopezr.com) `⚠` - Spotify 音乐发行自动追踪工具，支持电子邮件通知、唱片目录生成以及隐藏曲目清理（Release Radar 的替代品）。 ([Source Code](https://github.com/emlopezr/trackwatch)) `MIT` `Docker`
* [tubesync](https://github.com/meeb/tubesync) `⚠` - 将 YouTube 频道和播放列表同步到本地托管的媒体服务器。 `AGPL-3.0` `Docker/Python`
* [Watcharr](https://github.com/sbondCo/Watcharr) - 添加并追踪正在观看的所有电视剧和电影。提供用户身份验证、现代简洁的 UI，以及非常简单的安装配置流程。 `MIT` `Docker`
* [ydl\_api\_ng](https://github.com/Totonyus/ydl_api_ng) - 简单的 youtube-dl REST API，可在远程服务器上启动下载任务。 `GPL-3.0` `Python`
* [Youtarr](https://github.com/DialmasterOrg/Youtarr) `⚠` - 使用 yt-dlp 按计划定期下载 YouTube 频道的视频，并提供 Web UI 以浏览和选择性下载视频。可与 Plex Media Server 集成，并为 Jellyfin、Kodi 和 Emby 生成 NFO 元数据。 `ISC` `Docker`
* [youtube-dl-nas](https://hyeonsangjeon.github.io/youtube-dl-nas/) `⚠` - 支持身份验证的 yt-dlp 下载队列，可下载视频、音频和字幕，并提供历史记录、移动端分享和 NAS 文件管理功能（youtube-dl-server 的分支项目）。 ([Source Code](https://github.com/hyeonsangjeon/youtube-dl-nas)) `MIT` `Python/Docker`
* [YoutubeDL-Server](https://github.com/nbr23/youtube-dl-server) - Youtube-DL 的 Web 和 REST 接口，可将视频下载到服务器。 `MIT` `Python/Docker`

### <a id="media-streaming"></a>媒体流

**[`^        back to top        ^`](#awesome-selfhosted)**

[流媒体](https://en.wikipedia.org/wiki/Streaming_media) 是一种多媒体传输方式，内容从源端以连续的形式传输并供用户播放，网络设备中几乎不进行中间存储，或仅进行少量中间存储。

**请访问 [媒体流 - 音频流](#media-streaming---audio-streaming), [媒体流 - 多媒体流](#media-streaming---multimedia-streaming), [媒体流 - 视频流](#media-streaming---video-streaming), [媒体管理](#media-management)**

*Related: [媒体流](#media-streaming)*

*另请参阅： [流媒体系统列表 - Wikipedia](https://en.wikipedia.org/wiki/List_of_streaming_media_systems), [流媒体系统比较 - Wikipedia](https://en.wikipedia.org/wiki/Comparison_of_streaming_media_systems)*

### <a id="media-streaming---audio-streaming"></a>媒体流媒体 - 音频流媒体

**[`^        back to top        ^`](#awesome-selfhosted)**

[音频](https://en.wikipedia.org/wiki/Audio) 流媒体工具和软件。

*Related: [媒体管理](#media-management)*

* [Ampache](https://ampache.org/) - 基于 Web 的音频/视频流媒体应用程序。([演示](https://play.dogmazic.net/)，[源代码](https://github.com/ampache/ampache)) `AGPL-3.0` `PHP`
* [Audiobookshelf](https://www.audiobookshelf.org/) - 有声书和播客服务器。支持流式传输所有音频格式，可保存播放进度并在不同设备间同步。提供 Android 和 iOS 应用。([源代码](https://github.com/advplyr/audiobookshelf)，[客户端](https://github.com/advplyr/audiobookshelf-app)) `GPL-3.0` `Docker/deb/Nodejs`
* [Audioserve](https://github.com/izderadicka/audioserve) - 简单的个人服务器，用于提供目录中的音频文件（有声书、音乐、播客等）。注重简洁性，并支持在不同客户端之间同步播放位置。`MIT` `Rust`
* [AzuraCast](https://www.azuracast.com/) - 现代化且易于访问的网络广播电台管理套件。([源代码](https://github.com/AzuraCast/AzuraCast)) `Apache-2.0` `Docker`
* [Beets](https://beets.io/) - 音乐库管理器和 MusicBrainz 标签工具（支持命令行和 Web 界面）。([源代码](https://github.com/beetbox/beets)) `MIT` `Python/deb`
* [Black Candy](https://github.com/blackcandy-org/blackcandy) - 音乐流媒体服务器。`MIT` `Docker/Ruby`
* [BotWave](https://botwave.dpip.lol) - 采用服务器-客户端架构的 FM 广播系统，可远程管理多个 Raspberry Pi 发射器。([源代码](https://github.com/dpipstudio/botwave)) `GPL-3.0` `Python`
* [Funkwhale](https://dev.funkwhale.audio/funkwhale) - 现代化、基于 Web、易于使用且支持多用户的免费音乐服务器。`BSD-3-Clause` `Python`
* [gonic](https://github.com/sentriz/gonic) - 轻量级音乐流媒体服务器，兼容 Subsonic。`GPL-3.0` `Go/Docker`
* [koel](https://koel.dev/) - 实用的个人音乐流媒体服务器。([演示](https://demo.koel.dev/)，[源代码](https://github.com/koel/koel)) `MIT` `PHP`
* [LibreTime](https://libretime.org) - 在 Web 上提供广播流媒体服务（Airtime 的分支项目）。([源代码](https://github.com/LibreTime/libretime)) `AGPL-3.0` `Docker/PHP`
* [LMS](https://github.com/epoupon/lms) - 通过 Web 界面访问自己的音乐库。`GPL-3.0` `Docker/deb/C++`
* [Lyrion Music Server](https://lyrion.org/) - 用于控制各种 Squeezebox/Slim Devices 音频播放器及兼容硬件的服务器软件（前身为 Logitech Media Server）。([源代码](https://github.com/lms-community/slimserver)，[客户端](https://lyrion.org/extensions/applications/)) `GPL-2.0` `deb/Docker/Perl`
* [moOde Audio](https://moodeaudio.org/) - 为出色的 Raspberry Pi 系列单板计算机提供发烧级音乐播放体验。([源代码](https://github.com/moode-player/moode)) `GPL-3.0` `PHP`
* [Mopidy](https://docs.mopidy.com/) `⚠` - 可扩展的音乐服务器。提供超集形式的 mpd API，并支持与 Spotify、SoundCloud 等第三方服务集成。([源代码](https://github.com/mopidy/mopidy)) `Apache-2.0` `Python/deb`
* [mpd](https://www.musicpd.org/) - 用于远程播放和流式传输音乐，以及管理和整理播放列表的守护进程。提供多种客户端。([源代码](https://github.com/MusicPlayerDaemon/MPD)，[客户端](https://www.musicpd.org/clients/)) `GPL-2.0` `C++`
* [mStream](https://mstream.io/) - 提供 GUI 管理工具的音乐流媒体服务器，可运行于 Mac、Windows 和 Linux。([源代码](https://github.com/IrosTheBeggar/mStream)) `GPL-3.0` `Nodejs`
* [multi-scrobbler](https://foxxmd.github.io/multi-scrobbler) - 将来自多个来源的播放记录同步到多个 Scrobble 服务。([源代码](https://github.com/FoxxMD/multi-scrobbler)) `MIT` `Nodejs/Docker`
* [musikcube](https://github.com/clangen/musikcube) - 音频流媒体服务器，提供适用于 Linux/macOS/Windows/Android 的客户端。`BSD-3-Clause` `C++/deb`
* [Navidrome Music Server](https://www.navidrome.org) - 现代化音乐服务器和流媒体服务，兼容 Subsonic/Airsonic。([演示](https://www.navidrome.org/demo)，[源代码](https://github.com/navidrome/navidrome)，[客户端](https://www.navidrome.org/docs/overview/#apps)) `GPL-3.0` `Docker/Go`
* [Pinepods](https://www.pinepods.online/) - 支持多用户的播客管理系统。Pinepods 使用中央数据库，使收听时间、主题等设置能够在不同设备之间保持同步。([演示](https://try.pinepods.online)，[源代码](https://github.com/madeofpendletonwool/PinePods)) `GPL-3.0` `Docker`
* [Polaris](https://github.com/agersant/polaris) - 专为大型音乐收藏优化的音乐浏览和流媒体应用，注重易用性和高性能。`MIT` `Rust/Docker`
* [Snapcast](https://github.com/snapcast/snapcast) - 支持多房间音频同步播放的服务器。`GPL-3.0` `C++/deb`
* [Stretto](https://github.com/benkaiser/stretto) `⚠` - 支持导入 Youtube/Soundcloud 内容以及发现 iTunes/Spotify 音乐的音乐播放器。([演示](https://next.kaiserapps.com)，[客户端](https://github.com/benkaiser/stretto-mobile-next)) `MIT` `Nodejs`
* [Supysonic](https://github.com/spl0k/supysonic) - Subsonic 服务器 API 的 Python 实现。`AGPL-3.0` `Python/deb`
* [SwingMusic](https://swingmusic.vercel.app/) - 用于播放和流式传输本地音频文件的精美音乐播放器及服务器。就像一个更酷的 Spotify……但音乐由你自己提供。([源代码](https://github.com/swingmx/swingmusic)) `MIT` `Python/Docker`
* [vod2pod-rss](https://github.com/madiele/vod2pod-rss) `⚠` - 将 YouTube 和 Twitch 频道转换为播客，无需存储文件。实时将点播视频（VoD）转码为 192k MP3，并生成供播客客户端使用的 RSS 订阅源。`MIT` `Docker`

### <a id="media-streaming---multimedia-streaming"></a>媒体流 - 多媒体流

**[`^        back to top        ^`](#awesome-selfhosted)**

[多媒体](https://en.wikipedia.org/wiki/Multimedia) 流媒体工具和软件。

*Related: [媒体流 - 视频流](#media-streaming---video-streaming), [媒体流媒体 - 音频流媒体](#media-streaming---audio-streaming), [媒体管理](#media-management)*

* [ClipBucket](https://clipbucket.fr/) - 几分钟内即可搭建自己的视频分享网站（YouTube/Netflix 克隆版）。([演示](https://demo.clipbucket.oxygenz.fr/)，[源代码](https://github.com/MacWarrior/clipbucket-v5)) `AAL` `Docker/PHP`
* [cmyflix](https://github.com/farfalleflickan/cmyflix) - 简约的视频流媒体服务，是 Plex/Jellyfin 的替代方案。`AGPL-3.0` `C/deb`
* [Gerbera](https://gerbera.io/) - UPnP 媒体服务器，可在家庭网络中流式传输数字媒体，并通过各种兼容 UPnP 的设备收听或观看媒体内容。([源代码](https://github.com/gerbera/gerbera)) `GPL-2.0` `Docker/deb/C++`
* [Icecast 2](https://icecast.org) - 音视频流媒体服务器，可用于搭建网络电台、私人点唱机，以及介于两者之间的各种应用。([源代码](https://gitlab.xiph.org/xiph/icecast-server)，[客户端](https://icecast.org/apps/)) `GPL-2.0` `C`
* [Jellyfin](https://jellyfin.org) - 媒体服务器，支持音频、视频、书籍、漫画和照片，提供简洁的界面和强大的转码功能。几乎所有现代平台都有对应的客户端，包括 Roku、Android TV、iOS 和 Kodi。([演示](https://demo.jellyfin.org/stable)，[源代码](https://github.com/jellyfin/jellyfin)，[客户端](https://github.com/awesome-jellyfin/awesome-jellyfin)) `GPL-2.0` `C#/deb/Docker`
* [Karaoke Eternal](https://www.karaoke-eternal.com) - 打造精彩的卡拉 OK 派对，让每个人都能通过手机浏览器轻松查找和排队点歌。播放器完全基于浏览器运行，支持 MP3+G、MP4 和 WebGL 可视化效果。([源代码](https://github.com/bhj/KaraokeEternal)) `ISC` `Docker/Nodejs`
* [Kodi](https://kodi.tv/) - 多媒体娱乐中心，前身为 XBMC。可运行于 Android、BSD、Linux、macOS、iOS 和 Windows。([源代码](https://github.com/xbmc/xbmc)) `GPL-2.0` `C++/deb`
* [Kyoo](https://github.com/zoriya/kyoo) - 创新的媒体浏览器，专为流畅播放动漫、剧集和电影而设计，提供动态转码、自动记录观看历史和智能元数据检索等高级功能。([演示](https://kyoo.zoriya.dev)) `GPL-3.0` `Docker`
* [MediaMTX](https://mediamtx.org) - 开箱即用、零依赖的实时媒体服务器和代理，支持通过 SRT、WebRTC、RTSP、RTMP、HLS、MPEG-TS 和 RTP 发布、读取、录制、播放及路由视频/音频流。([源代码](https://github.com/bluenviron/mediamtx)，[客户端](https://mediamtx.org/docs/kickoff/introduction)) `MIT` `Go/Docker`
* [Meelo](https://github.com/Arthi-chaud/Meelo) - 专为音乐收藏者和狂热爱好者打造的个人音乐服务器。`GPL-3.0` `Docker`
* [MistServer](https://mistserver.org/) - 公有领域的流媒体服务器，兼容各种设备和媒体格式。([源代码](https://github.com/DDVTECH/mistserver)) `Unlicense` `C++`
* [NymphCast](http://nyanko.ws/nymphcast.php) - 将任意支持 Linux 的硬件设备变成电视或有源音箱的音视频源（Chromecast 的替代方案）。([源代码](https://github.com/MayaPosch/NymphCast)) `BSD-3-Clause` `C++`
* [RelayTV](https://relaytv.app) - 将连接到电视的 Linux 设备变成本地播放终端。可从手机发送链接、浏览 Jellyfin 或 Emby 媒体库、播放 IPTV 频道，并通过 Home Assistant 或 HTTP 控制播放（Chromecast 的替代方案）。([源代码](https://github.com/mcgeezy/relaytv)，[客户端](https://github.com/mcgeezy/relaytv-android)) `GPL-3.0` `Docker`
* [Rygel](https://gnome.pages.gitlab.gnome.org/rygel/) - UPnP AV 媒体服务器，可轻松共享音频、视频和图片。媒体播放器软件可以借助 Rygel 转变为 MediaRenderer，并通过 UPnP 或 DLNA 控制器进行远程控制。([源代码](https://gitlab.gnome.org/GNOME/rygel/)) `LGPL-2.1` `C`
* [Stash](https://stashapp.cc) - 基于 Web 的成人媒体库管理和播放工具，支持自动添加标签和抓取元数据。([源代码](https://github.com/stashapp/stash)) `AGPL-3.0` `Docker/Go`
* [µStreamer](https://github.com/pikvm/ustreamer) - 轻量且高速的服务器，可将任意 V4L2 设备的 MJPEG 视频流传输到网络。`GPL-3.0` `C/deb`
* [üWave](https://u-wave.net/) `⚠` - 协同听媒体平台。用户轮流播放来自 YouTube、SoundCloud 等各种媒体源的内容，包括歌曲、演讲、游戏视频等。([演示](https://wlk.yt/)，[源代码](https://github.com/u-wave)) `MIT` `Nodejs`

### <a id="media-streaming---video-streaming"></a>媒体流 - 视频流

**[`^        back to top        ^`](#awesome-selfhosted)**

[视频](https://en.wikipedia.org/wiki/Video)流媒体工具和软件。

*Related: [视频监控](#video-surveillance), [媒体流 - 多媒体流](#media-streaming---multimedia-streaming), [照片图库](#photo-galleries), [媒体管理](#media-management)*

* [CyTube](https://github.com/calzoneman/sync) - 在任意数量的频道中同步媒体播放、聊天等活动。([演示](https://cytu.be)) `MIT` `Nodejs`
* [Invidious](https://github.com/iv-org/invidious) `⚠` - YouTube 的替代前端。([演示](https://docs.invidious.io/instances/)) `AGPL-3.0` `Docker/Crystal`
* [MediaCMS](https://mediacms.io) - 现代化、功能齐全的视频和媒体内容管理系统（CMS），使用 Python/Django/React 编写，并提供 REST API。([源代码](https://github.com/mediacms-io/mediacms)) `AGPL-3.0` `Python/Docker`
* [OvenMediaEngine](https://github.com/OvenMediaLabs/OvenMediaEngine) - 超低延迟流媒体服务器，延迟低于一秒。([演示](https://demo.ovenplayer.com)) `AGPL-3.0` `C++/Docker`
* [Owncast](https://owncast.online/) - 去中心化的单用户实时视频流媒体和聊天服务器，可用于搭建自己的直播服务，提供类似大型主流平台的体验。([源代码](https://github.com/owncast/owncast)) `MIT` `Go`
* [PeerTube](https://joinpeertube.org/en/) - 去中心化视频流媒体平台，直接在 Web 浏览器中使用 P2P（BitTorrent）技术传输视频。([源代码](https://github.com/Chocobozzz/PeerTube)) `AGPL-3.0` `Nodejs`
* [Rapidbay](https://github.com/hauxir/rapidbay/) - 视频流媒体服务/BT 客户端，可在浏览器中搜索和播放种子文件中的视频，也支持通过 Chromecast、Apple TV 或智能电视播放。`MIT` `Python/Docker`
* [Restreamer](https://datarhei.github.io/restreamer/) - 无需流媒体服务提供商，即可在自己的网站上实现 H.264 实时视频流播放。([源代码](https://github.com/datarhei/restreamer)) `Apache-2.0` `Nodejs/Docker`
* [SRS](https://ossrs.io/) - 简单、高效的实时视频服务器，支持 RTMP、WebRTC、HLS、HTTP-FLV 和 SRT。([源代码](https://github.com/ossrs/srs)) `MIT` `Docker/C++`
* [SyncTube](https://github.com/RblSb/SyncTube) - 轻量且易于部署的 CyTube 替代方案，可与朋友一起观看视频和聊天。`MIT` `Nodejs/Haxe`
* [Tiramisu](https://github.com/MrRobotoGit/tiramisu) - 基于 BitTorrent 的引擎，配备 FUSE 虚拟文件系统，无需下载即可将种子内容实时流式传输到 Plex/Jellyfin（Real-Debrid 的替代方案）。`GPL-2.0` `Go/Docker`
* [Tube Archivist](https://tubearchivist.com/) `⚠` - 整理、搜索和欣赏自己的 YouTube 收藏内容。支持订阅、下载和观看记录跟踪，并提供元数据索引和易用的界面。([源代码](https://github.com/tubearchivist/tubearchivist)，[客户端](https://docs.tubearchivist.com/faq/#how-do-i-import-my-videos-to-emby-plex-jellyfin-kodi)) `GPL-3.0` `Docker`
* [Tube](https://git.mills.io/prologic/tube) - 类似 YouTube 的视频分享应用（没有审查，也没有不需要的功能！），使用 Go 编写，支持自动转码为 MP4 H.265 AAC、多个内容集合和 RSS 订阅源。`MIT` `Go`
* [VideoLAN Client (VLC)](https://www.videolan.org/) - 跨平台多媒体播放器客户端和服务器，支持大多数多媒体文件，以及 DVD、音频 CD、VCD 和各种流媒体协议。([源代码](https://code.videolan.org/videolan/vlc)) `GPL-2.0` `C/deb`

### <a id="miscellaneous"></a>其他

**[`^        back to top        ^`](#awesome-selfhosted)**

不属于其他任何分类的软件。

* [2FAuth](https://github.com/Bubka/2FAuth) - 管理双重身份验证（2FA）账户并生成安全验证码。([Demo](https://demo.2fauth.app/)) `AGPL-3.0` `PHP/Docker`
* [Anchr](https://anchr.io) - 用于处理互联网日常小任务的工具箱，包括书签集合、URL 缩短和（加密）图片上传。([Source Code](https://github.com/muety/anchr)) `GPL-3.0` `Nodejs`
* [Anubis](https://anubis.techaro.lol/) - Web AI 防火墙工具，用于保护上游资源免受爬虫机器人的侵扰。([Source Code](https://github.com/TecharoHQ/anubis)) `MIT` `Docker/deb/Go`
* [asciinema](https://asciinema.org/) - 用于托管 asciicast 终端录屏的 Web 应用。([Demo](https://asciinema.org/explore), [Source Code](https://github.com/asciinema/asciinema-server)) `Apache-2.0` `Elixir/Docker`
* [Baby Buddy](https://github.com/babybuddy/babybuddy) - 帮助看护者记录婴儿的睡眠、喂养、换尿布和俯卧活动时间。([Demo](https://github.com/babybuddy/babybuddy#-demo)) `BSD-2-Clause` `Python`
* [ClipCascade](https://github.com/Sathvik-Rao/ClipCascade) - 无需按下任何按钮，即可在多个设备之间即时同步剪贴板。支持 Windows、macOS、Linux 和 Android，通过端到端数据加密实现无缝且安全的剪贴板共享。 `GPL-3.0` `Java/Docker`
* [Cloudlog](https://magicbug.co.uk/cloudlog/) - 随时随地记录业余无线电通信联络。([Source Code](https://github.com/magicbug/cloudlog)) `MIT` `PHP/Docker`
* [ConvertX](https://github.com/C4illin/ConvertX) - 在线文件转换工具，支持一千多种不同的格式。 `AGPL-3.0` `Docker`
* [CUPS](https://www.cups.org/) - 通用 Unix 打印系统（CUPS）使用互联网打印协议（IPP），支持向本地和网络打印机发送打印任务。([Source Code](https://github.com/OpenPrinting/cups)) `GPL-2.0` `C`
* [CyberChef](https://github.com/gchq/CyberChef) - 在 Web 浏览器中执行各种操作，例如 AES、DES 和 Blowfish 加密与解密、生成十六进制转储、计算哈希值等。([Demo](https://gchq.github.io/CyberChef)) `Apache-2.0` `Javascript`
* [Digiboard](https://digiboard.app/) - 创建协作式在线白板（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digiboard)) `AGPL-3.0` `Nodejs`
* [Digicard](https://codeberg.org/ladigitale/digicard) - 创建简单的图形设计作品（文档为法语）。([Demo](https://ladigitale.dev/digicard/)) `AGPL-3.0` `Nodejs`
* [Digicut](https://ladigitale.dev/digicut/) - 使用 FFMPEG.wasm 剪辑音频和视频文件（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digicut)) `AGPL-3.0` `Nodejs`
* [Digiface](https://ladigitale.dev/digiface/) - 使用 Avataaars 库创建头像（文档为法语）。([Demo](https://ladigitale.dev/digiface/), [Source Code](https://codeberg.org/ladigitale/digiface)) `AGPL-3.0` `Nodejs`
* [Digiflashcards](https://ladigitale.dev/digiflashcards/) - 用于创建抽认卡的在线应用（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digiflashcards)) `AGPL-3.0` `Nodejs/PHP`
* [Digimerge](https://ladigitale.dev/digimerge/) - 直接在浏览器中合并音频和视频文件（文档为法语）。([Demo](https://ladigitale.dev/digimerge/), [Source Code](https://codeberg.org/ladigitale/Digimerge)) `AGPL-3.0` `Nodejs`
* [Digiquiz](https://ladigitale.dev/digiquiz/) - 用于在线发布 H5P 创建内容的应用（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digiquiz)) `AGPL-3.0` `Nodejs`
* [Digiread](https://ladigitale.dev/digiread/) `⚠` - 使用 Mozilla 的 Readability 清理网页和文章内容（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digiread)) `AGPL-3.0` `Nodejs/PHP`
* [Digisteps](https://ladigitale.dev/digisteps/) - 用于创建在线教育学习路径的简易应用（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digisteps)) `AGPL-3.0` `Nodejs/PHP`
* [Digitranscode](https://ladigitale.dev/digitranscode) - 直接在浏览器中转换音频和视频文件（文档为法语）。([Demo](https://ladigitale.dev/digitranscode), [Source Code](https://codeberg.org/ladigitale/digitranscode)) `AGPL-3.0` `Nodejs`
* [Digiview](https://ladigitale.dev/digiview/) `⚠` - 在无干扰的界面中观看 YouTube 视频（文档为法语）。([Demo](https://ladigitale.dev/digiview/), [Source Code](https://codeberg.org/ladigitale/digiview)) `AGPL-3.0` `Nodejs/PHP`
* [Digiwords](https://ladigitale.dev/digiwords/) - 用于在线创建词云的简易应用（文档为法语）。([Source Code](https://codeberg.org/ladigitale/digiwords)) `AGPL-3.0` `Nodejs/PHP`
* [DOCAT](https://github.com/docat-org/docat) - 托管文档，简单易用，支持版本管理，外观精美。 `MIT` `Python/Docker`
* [Domain Locker](https://domain-locker.com) - 域名资产组合管理与跟踪工具。([Demo](https://demo.domain-locker.com), [Source Code](https://github.com/lissy93/domain-locker)) `MIT` `Deno/Docker`
* [DOMJudge](https://www.domjudge.org/) - 用于举办编程竞赛的系统，例如 ICPC 区域赛和世界总决赛。([Demo](https://www.domjudge.org/demo), [Source Code](https://github.com/DOMjudge/domjudge)) `GPL-2.0/BSD-3-Clause/MIT` `PHP`
* [ESMira](https://esmira.kl.ac.at) - 开展纵向研究（ESM、AA、EMA），以完全匿名的方式收集数据并与参与者沟通。([Demo](https://demo-esmira.kl.ac.at/#admin,username\:demo,password\:demodemodemo), [Source Code](https://github.com/KL-Psychological-Methodology/ESMira)) `AGPL-3.0` `PHP`
* [F-Droid](https://f-droid.org) - 用于维护 F-Droid 仓库系统的服务器工具。([Source Code](https://gitlab.com/fdroid/fdroidserver)) `AGPL-3.0` `Python/Docker/deb`
* [Flyimg](https://flyimg.io) - 实时调整和裁剪图片尺寸。使用 ImageMagick 生成经过优化的 MozJPEG、WebP 或 PNG 图片，并提供高效的缓存系统。([Demo](https://demo.flyimg.io), [Source Code](https://github.com/flyimg/flyimg)) `MIT` `Docker`
* [Garlic-Hub](https://garlic-signage.com/garlic-hub/) - 数字标牌设备与内容管理系统，支持 SMIL 播放列表和定时播放。([Source Code](https://github.com/garlic-signage/garlic-hub)) `AGPL-3.0` `Docker`
* [Geeftlist](https://codeberg.org/nanawel/geeftlist) - 协作平台，用于在亲友之间管理、分享和预订礼物。 `GPL-3.0` `Docker`
* [google-webfonts-helper](https://github.com/majodev/google-webfonts-helper) `⚠` - 轻松实现 Google Fonts 自托管。获取 eot、ttf、svg、woff 和 woff2 文件以及 CSS 代码片段。([Demo](https://gwfh.mranftl.com/fonts)) `MIT` `Nodejs`
* [Habitica](https://habitica.com/) - 将个人目标转化为角色扮演游戏任务的习惯追踪应用。([Source Code](https://github.com/HabitRPG/habitica)) `GPL-3.0/CC-BY-SA-3.0` `Nodejs/Docker`
* [HortusFox](https://hortusfox.github.io) - 面向植物爱好者的协作式植物管理与追踪系统。([Source Code](https://github.com/danielbrendel/hortusfox-web)) `MIT` `PHP/Docker`
* [ImgCompress](https://imgcompress.karimzouine.com) - 完全运行在 Docker 中的图像处理工具。无需依赖云服务，即可使用本地 AI 压缩、转换、调整图片尺寸、批量处理图片以及移除背景。([Source Code](https://github.com/karimz1/imgcompress)) `GPL-3.0` `Docker`
* [Infisical Community Edition](https://infisical.com/) - 用于管理机密信息、证书和特权访问的平台。([Source Code](https://github.com/Infisical/infisical)) `MIT` `Docker/K8S/deb`
* [iSponsorBlockTV](https://github.com/dmunozv04/iSponsorBlockTV) `⚠` - 屏蔽并跳过 YouTube 视频中的赞助内容，同时自动静音并跳过广告。 `GPL-3.0` `Docker/Python`
* [IT-Tools by sharevb](https://github.com/sharevb/it-tools) - 实用的在线开发者工具集合（it-tools 的分支版本）。([Demo](https://sharevb-it-tools.vercel.app/)) `GPL-3.0` `Docker`
* [Jelu](https://bayang.github.io/jelu-web) - 图书阅读记录与待读清单管理工具。([Source Code](https://github.com/bayang/jelu)) `MIT` `Java/Docker`
* [jetlog](https://github.com/pbogre/jetlog) - 个人航班追踪与查看工具。 `GPL-2.0` `Docker`
* [Kasm Workspaces](https://kasmweb.com/) - 向终端用户流式传输容器化应用和桌面环境。例如，可以在浏览器中运行 Ubuntu，也可以单独运行 Chrome、OpenOffice、Gimp、Filezilla 等应用。([Demo](https://www.kasmweb.com/#demo), [Source Code](https://github.com/kasmtech)) `GPL-3.0` `Docker`
* [Koillection](https://koillection.github.io/) - 允许用户管理各种类型收藏品的服务。([Source Code](https://github.com/benjaminjonard/koillection)) `MIT` `Docker/PHP`
* [LanguageTool](https://languagetool.org/) - 校对 20 多种语言的文本，能够发现简单拼写检查器无法检测到的许多错误。([Source Code](https://github.com/languagetool-org/languagetool), [Clients](https://languagetool.org/insights/post/product-windows-app/)) `LGPL-2.1` `Java/Docker`
* [Libre Translate](https://libretranslate.com/) - 机器翻译 API。([Source Code](https://github.com/LibreTranslate/LibreTranslate)) `AGPL-3.0` `Docker/Python`
* [LubeLogger](https://lubelogger.com) - 基于 Web 的车辆维护与燃油里程追踪工具。([Demo](https://github.com/hargata/lubelog?tab=readme-ov-file#demo), [Source Code](https://github.com/hargata/lubelog)) `MIT` `Docker/K8S/C#`
* [Mirumoji](https://svdc1.github.io/mirumoji/docs) - 日语沉浸式学习工具包，提供可点击的分词字幕、词典查询和转录生成功能。([Demo](https://svdc1.github.io/mirumoji/), [Source Code](https://github.com/svdC1/mirumoji)) `MIT` `Docker/Python`
* [mosparo](https://mosparo.io/) - 现代化的垃圾信息防护工具，以简单易用的垃圾信息防护方案取代其他 CAPTCHA 验证方式。([Source Code](https://github.com/mosparo/mosparo)) `MIT` `PHP`
* [Movary](https://github.com/leepeuker/movary) `⚠` - 用于记录和评价已观看电影的 Web 应用。([Demo](https://github.com/leepeuker/movary?tab=readme-ov-file#demo)) `MIT` `Docker/PHP`
* [Neko](https://neko.m1k1o.net) - 基于 Docker 运行并使用 WebRTC 的虚拟浏览器。([Source Code](https://github.com/m1k1o/neko)) `Apache-2.0` `Docker/Go`
* [OmniTools](https://omnitools.app/) - 功能强大的 Web 工具集合，可处理日常任务，例如编写代码、编辑图片和视频、处理 PDF 或进行数值计算等。([Source Code](https://github.com/iib0011/omni-tools)) `MIT` `Docker`
* [Open-Meteo](https://open-meteo.com/) - 天气 API，提供基于开放数据的天气预报、历史天气数据和气候数据，数据来源涵盖各大国家气象服务机构。([Demo](https://open-meteo.com/en/docs), [Source Code](https://github.com/open-meteo/open-meteo)) `AGPL-3.0` `Docker`
* [OpenReader](https://docs.openreader.richardr.dev/) - 支持 EPUB、PDF、DOCX、MD 和 TXT 文件的文本转语音文档阅读器。可实时以高质量 TTS 朗读文档，也可提取并生成有声书。([Source Code](https://github.com/richardr1126/openreader)) `MIT` `Docker`
* [OpenZiti](https://openziti.io/) - 功能完善的零信任全网状覆盖网络，内置 2FA 支持，并为所有主流桌面和移动操作系统提供客户端。([Source Code](https://github.com/openziti/ziti)) `Apache-2.0` `Go`
* [Operational.co](https://operational.co) - 通过实时动态时间线接收产品告警。([Demo](https://app.operational.co/?signinas=kevin), [Source Code](https://github.com/operational-co/operational.co)) `AGPL-3.0` `Nodejs/Docker`
* [penpot](https://penpot.app/) - 面向跨领域团队的 Web 设计与原型制作平台。([Source Code](https://github.com/penpot/penpot)) `MPL-2.0` `Docker`
* [POMjs](https://password.oppetmoln.se/) - 随机密码生成器。([Source Code](https://github.com/joho1968/POMjs)) `GPL-2.0` `Javascript`
* [Pønskelisten](https://github.com/aunefyren/poenskelisten) - 分享愿望清单，并协作筹备礼物和赠品。 `GPL-3.0` `Docker/Go`
* [re:Director](https://re-director.github.io/) - 简易的域名重定向管理工具。([Source Code](https://github.com/re-Director/re-director)) `Apache-2.0` `Java/Docker`
* [Reactive Resume](https://rxresu.me/) - 独具特色的简历制作工具，充分考虑用户隐私。安全可靠、可自定义且便于迁移。([Demo](https://rxresu.me/), [Source Code](https://github.com/reactive-resume/reactive-resume)) `MIT` `Docker/Nodejs`
* [revealjs](https://revealjs.com) - 使用 HTML 轻松创建精美演示文稿的框架。([Demo](https://revealjs.com/), [Source Code](https://github.com/hakimel/reveal.js)) `MIT` `Javascript`
* [Revive Adserver](https://www.revive-adserver.com/) - 广告投放系统，前身为 OpenX Adserver 和 phpAdsNew。([Source Code](https://github.com/revive-adserver/revive-adserver)) `GPL-2.0` `PHP`
* [SANE Network Scanning](http://sane-project.org/) - 允许远程客户端访问本地主机上可用的图像采集设备（扫描仪）。([Source Code](http://www.sane-project.org/cvs.html)) `GPL-2.0` `C`
* [string.is](https://string.is/) - 面向开发者的在线字符串处理工具集。([Source Code](https://github.com/recurser/string-is)) `AGPL-3.0` `Nodejs`
* [Teleport](https://goteleport.com/) - 面向 SSH、Kubernetes、Web 应用和数据库的证书颁发机构与访问管理平台。([Source Code](https://github.com/gravitational/teleport)) `Apache-2.0` `Go/Docker/K8S`
* [TeslaMate](https://github.com/teslamate-org/teslamate) - 功能强大的 Tesla 车辆数据记录工具。 `MIT` `Elixir/Docker`
* [Transmute](https://transmute.sh) - 文件转换工具，支持图片、视频、音频、json、excel 等格式，提供 2,000 多种转换方式。([Source Code](https://github.com/transmute-app/transmute)) `MIT` `Docker`
* [URL-to-PNG](https://github.com/jasonraimondi/url-to-png) - URL 转 PNG 工具，使用 Playwright 并行渲染网页截图，并支持通过 Local、S3 或 CouchDB 缓存存储。 `MIT` `Nodejs/Docker`
* [Usertour](https://www.usertour.io/) - 用户引导平台，可轻松在几分钟内创建应用内产品导览、检查清单和调查问卷。([Source Code](https://github.com/usertour/usertour/)) `AGPL-3.0` `Docker`
* [Warracker](https://warracker.com) - 保修管理工具，可跟踪保修到期日期、上传收据和文件，并在保修到期前发送提醒。([Source Code](https://github.com/sassanix/Warracker)) `AGPL-3.0` `Docker`
* [Wavelog](https://www.wavelog.org) - 面向业余无线电爱好者的 Web 日志软件，提供增强型 QSO 日志记录、统计信息和地图功能。([Demo](https://demo.wavelog.org), [Source Code](https://github.com/wavelog/wavelog)) `MIT` `PHP/Docker`
* [WeeWX](https://weewx.com/) - 用于气象站的软件。([Demo](https://weewx.com/showcase.html), [Source Code](https://github.com/weewx/weewx)) `GPL-3.0` `Python/deb`
* [WeTTY](https://butlerx.github.io/wetty/#/) - 通过 HTTP/HTTPS 在浏览器中使用终端。([Source Code](https://github.com/butlerx/wetty)) `MIT` `Docker/Nodejs`
* [Wishlist](https://github.com/cmintey/wishlist) - 可与亲友分享的愿望清单应用。 `MIT` `Docker/K8S`
* [Yamtrack](https://github.com/FuzzyGrim/Yamtrack) `⚠` - 媒体追踪工具，可记录电影、电视剧、动漫、漫画、电子游戏和书籍。([Demo](https://github.com/FuzzyGrim/Yamtrack?tab=readme-ov-file#demo)) `AGPL-3.0` `Docker/Python`
* [Zero-TOTP](https://zero-totp.com) - 基于零知识加密技术构建的完整、可靠、安全且遵循零信任原则的 Web 应用，用于存储 TOTP 验证码。([Source Code](https://github.com/SeaweedbrainCY/zero-totp)) `GPL-3.0` `Docker`

### <a id="money-budgeting--management"></a>资金、预算与管理

**[`^        back to top        ^`](#awesome-selfhosted)**

[财务管理](https://en.wikipedia.org/wiki/Money_management)和预算管理软件。

*Related: [库存管理](#inventory-management), [资源规划](#resource-planning)*

* [Actual](https://actualbudget.org) - 基于零和预算理念的本地优先个人财务管理工具，支持跨设备同步、自定义规则、手动导入交易记录（支持 QIF、OFX 和 QFX 文件），并可选择与多家银行自动同步。([Source Code](https://github.com/actualbudget/actual)) `MIT` `Nodejs/Docker`
* [Bigcapital](https://bigcapital.app/) - 面向中小型企业的财务会计和库存管理软件。([Source Code](https://github.com/bigcapitalhq/bigcapital)) `AGPL-3.0` `Docker`
* [Bitcart](https://bitcart.ai) - 加密货币支付处理器和开发平台。([Demo](https://admin.bitcart.ai), [Source Code](https://github.com/bitcart/bitcart)) `MIT` `Docker/Python/Nodejs`
* [BTCPay Server](https://btcpayserver.org/) - Bitcoin 及其他加密货币支付处理器。([Demo](https://mainnet.demo.btcpayserver.org/), [Source Code](https://github.com/btcpayserver/btcpayserver)) `MIT` `C#`
* [Budget Board](https://budgetboard.net/) - 简单易用的应用，可用于跟踪每月支出并实现财务目标。([Source Code](https://github.com/teelur/budget-board)) `GPL-3.0` `Docker`
* [DePay](https://depay.com) - 通过点对点方式直接向钱包接收 Web3 支付。([Demo](https://depay.com/products/payments), [Source Code](https://github.com/depayfi/widgets)) `MIT` `Nodejs`
* [Econumo](https://econumo.com) - 用于管理个人和家庭财务的预算应用，支持多种货币、联名账户和预算管理。([Demo](https://demo.econumo.com), [Source Code](https://github.com/econumo/econumo)) `MIT` `Docker`
* [Expensave](https://github.com/algirdasc/expensave) - 用于个人和家庭预算管理的支出跟踪工具。可通过共享日历跟踪支出、导入银行对账单，并使用报告监控财务状况。`GPL-3.0` `Docker`
* [ezbookkeeping](https://ezbookkeeping.mayswind.net/) - 轻量级自托管个人记账应用。([Demo](https://ezbookkeeping-demo.mayswind.net/), [Source Code](https://github.com/mayswind/ezbookkeeping)) `MIT` `Go/Docker`
* [Family Accounting Tool](https://github.com/nymanjens/facto) - 基于 Web 的财务管理工具，适用于部分共同承担开支的伴侣。`Apache-2.0` `Scala`
* [Fava](https://beancount.github.io/fava/) - Beancount 的 Web 前端。Beancount 是一个基于文本的复式记账系统。([Demo](https://fava.pythonanywhere.com/example-with-budgets/income_statement/), [Source Code](https://github.com/beancount/fava)) `MIT` `Python`
* [Firefly III](https://firefly-iii.org/) - 现代化的财务管理工具，可帮助你跟踪资金流动并预测预算。支持信用卡，内置高级规则引擎，还能从多家银行导入数据。([Demo](https://demo.firefly-iii.org/), [Source Code](https://github.com/firefly-iii/firefly-iii)) `AGPL-3.0` `PHP/Docker`
* [FOSSBilling](https://fossbilling.org/) - 主机托管和账单自动化系统。可与 WHM、CWP、cPanel 和 HestiaCP 集成，提供完整的 API，且易于扩展。([Demo](https://fossbilling.org/demo), [Source Code](https://github.com/FOSSBilling/FOSSBilling)) `Apache-2.0` `PHP/Docker`
* [Galette](https://galette.eu/) - 面向非营利组织的会员管理 Web 应用程序。([Source Code](https://github.com/galette/galette)) `GPL-3.0` `PHP`
* [Ghostfolio](https://ghostfol.io/) - 财富管理软件，可用于跟踪股票、ETF 和加密货币。([Source Code](https://github.com/ghostfolio/ghostfolio)) `AGPL-3.0` `Docker/Nodejs`
* [GRR](https://grr.devome.com/?lang=en) - 面向中小型企业的资产管理和预订系统。([Source Code](https://github.com/JeromeDevome/GRR)) `GPL-2.0` `PHP`
* [HyperSwitch](https://hyperswitch.io/) `⚠` - 支付路由平台，旨在让支付更快速、可靠且经济实惠。只需集成一个 API，即可连接多个支付处理器并轻松路由支付流量。([Source Code](https://github.com/juspay/hyperswitch)) `Apache-2.0` `Docker/Rust`
* [IHateMoney](https://ihatemoney.org/) - 轻松管理共同开支。([Demo](https://ihatemoney.org/demo/), [Source Code](https://github.com/spiral-project/ihatemoney)) `BSD-3-Clause` `Docker/Python`
* [InvoicePlane](https://www.invoiceplane.com/) - 为小型企业管理报价单、发票、付款和客户信息。([Source Code](https://github.com/InvoicePlane/InvoicePlane)) `MIT` `PHP`
* [InvoiceShelf](https://invoiceshelf.com/) - 跟踪支出和付款，并创建专业的发票和报价单（Crater 的分支项目）。([Source Code](https://github.com/InvoiceShelf/InvoiceShelf)) `AGPL-3.0` `PHP/Docker`
* [Kill Bill](https://killbill.io/) - 订阅计费和支付平台，提供实时分析和财务报告。([Source Code](https://github.com/killbill/killbill)) `Apache-2.0` `Java/Docker`
* [Kresus](https://kresus.org/) - 个人财务管理工具。([Demo](https://kresus.org/en/demo.html), [Source Code](https://github.com/kresusapp/kresus)) `AGPL-3.0` `Nodejs/Docker`
* [Lago](https://www.getlago.com/) - 用量计量和按使用量计费系统。([Source Code](https://github.com/getlago/lago)) `AGPL-3.0` `Docker`
* [Mybucks.online](https://mybucks.online) - 安全的基于浏览器、仅通过密码访问的自托管加密货币钱包。([Demo](https://app.mybucks.online), [Source Code](https://github.com/mybucks-online/app)) `MIT` `Nodejs`
* [MyFin Budget](https://myfinbudget.com) - 个人财务管理平台（Web + REST API + Android），帮助你制定预算、跟踪收入和支出，并预测未来的财务状况。([Demo](https://github.com/afaneca/myfin?tab=readme-ov-file#demo-account---try-it-for-yourself), [Source Code](https://github.com/afaneca/myfin), [Clients](https://github.com/afaneca/myfin-api)) `GPL-3.0` `Nodejs/Docker`
* [OctoBot](https://www.octobot.cloud/) - 加密货币交易机器人。([Source Code](https://github.com/Drakkar-Software/OctoBot)) `GPL-3.0` `Python/Docker`
* [Ocular](https://simonwep.github.io/ocular/) - 简洁易用的预算管理应用，可按月和按年跟踪预算。([Demo](https://simonwep.github.io/ocular/demo/#demo), [Source Code](https://github.com/simonwep/ocular)) `MIT` `Docker`
* [OpenBudgeteer](https://github.com/TheAxelander/OpenBudgeteer) - 基于信封预算原则（Bucket Budgeting Principle）的预算管理应用。`AGPL-3.0` `Docker/C#`
* [Receipt Wrangler](https://receiptwrangler.io) `⚠` - 由 AI 驱动、易于使用的收据管理工具。用户可以轻松快速地创建收据、进行分类等操作。([Demo](https://demo.receiptwrangler.io), [Source Code](https://github.com/Receipt-Wrangler/receipt-wrangler)) `AGPL-3.0` `Docker`
* [REI3](https://rei3.de/home_en/) - 在企业内部管理任务、时间、资产等各类资源。([Demo](https://rei3.de/demo_en/), [Source Code](https://github.com/r3-team/r3)) `MIT` `Go`
* [SHKeeper](https://shkeeper.io/) - 加密货币支付处理器，结合支付网关和商户功能，让你无需支付手续费或依赖中间商，即可接收多种加密货币付款。([Demo](https://github.com/vsys-host/shkeeper.io?tab=readme-ov-file#11-demo), [Source Code](https://github.com/vsys-host/shkeeper.io)) `GPL-3.0` `Python`
* [SolidInvoice](https://solidinvoice.co) - 发票和报价单管理应用。([Source Code](https://github.com/SolidInvoice/SolidInvoice)) `MIT` `PHP`
* [Sure](https://github.com/we-promise/sure) - 面向所有人的个人财务管理应用（Maybe 的分支项目）。`AGPL-3.0` `Docker`
* [VoucherVault](https://github.com/l4rm4nd/VoucherVault) - 以数字化方式存储和管理代金券、优惠券、会员卡和礼品卡。支持到期提醒、交易记录、文件上传和 OIDC 单点登录（SSO）。`GPL-3.0` `Docker`
* [Wallos](https://wallosapp.com) - 轻量级个人订阅跟踪工具，提供统计信息和可选通知功能。([Demo](https://github.com/ellite/wallos?tab=readme-ov-file#demo), [Source Code](https://github.com/ellite/wallos)) `GPL-3.0` `PHP/Docker`
* [WYGIWYH](https://github.com/eitchtee/WYGIWYH) - 简单而强大的财务跟踪工具。([Demo](https://wygiwyh-demo.herculino.com/)) `AGPL-3.0` `Docker/Python`
* [YAFFA](https://www.yaffa.cc) - 个人财务管理 Web 应用，可用于跟踪资金、支出、预算和投资，还能帮助进行长期财务规划。([Demo](https://sandbox.yaffa.cc), [Source Code](https://github.com/kantorge/yaffa)) `MIT` `PHP`

### <a id="monitoring--status-pages"></a>监控与状态页面

**[`^        back to top        ^`](#awesome-selfhosted)**

用于监控系统、网络、应用程序和网站的软件。

**请访问 [awesome-sysadmin/Monitoring](https://github.com/awesome-foss/awesome-sysadmin#monitoring--status-pages), [awesome-sysadmin/Metrics and Metric Collection](https://github.com/awesome-foss/awesome-sysadmin#metrics--metric-collection)**

*Related: [个人仪表板](#personal-dashboards)*

### <a id="network-utilities"></a>网络工具

**[`^        back to top        ^`](#awesome-selfhosted)**

网络工具是用于管理、监控和排查计算机网络问题的工具和软件。

*另请参阅： [awesome-sysadmin/Monitoring](https://github.com/awesome-foss/awesome-sysadmin#monitoring)*

* [beelzebub](https://beelzebub-honeypot.com/) `⚠` - 蜜罐框架，旨在提供高度安全的环境，用于检测和分析网络攻击。([源代码](https://github.com/beelzebub-labs/beelzebub)) `MIT` `Docker/K8S/Go`
* [Canary Tokens](https://canarytokens.org) - 生成轻量级的嵌入式蜜罐触发器，称为 Canary Token，用于检测未经授权的访问。([源代码](https://github.com/thinkst/opencanary)) `BSD-3-Clause` `Docker/Python`
* [MyIP](https://ipcheck.ing) `⚠` - 一站式 IP 工具箱。可轻松查询 IP 地址、IP 地理位置、检测 DNS 泄漏、检查 WebRTC 连接、进行网速测试、Ping 测试和 MTR 测试、检查网站可用性等。([演示](https://ipcheck.ing), [源代码](https://github.com/jason5ng32/MyIP)) `MIT` `Nodejs/Docker`
* [MySpeed](https://myspeed.dev/) - 网速测试分析软件，可显示长达 30 天的互联网连接速度数据。([源代码](https://github.com/gnmyt/myspeed)) `MIT` `Docker/Nodejs`
* [NetAlertX](https://netalertx.com/) - 网络入侵与设备在线状态检测工具。扫描连接到网络的设备，并在发现新的未知设备时发出警报。([源代码](https://github.com/netalertx/NetAlertX)) `GPL-3.0` `Docker`
* [PlugNPiN](https://deepspace2.github.io/PlugNPiN) - 自动扫描带有特定标签的容器，并在 Pi-Hole/AdGuard Home 中创建本地 DNS/CNAME 记录，同时在 Nginx Proxy Manager 中创建代理主机。([源代码](https://github.com/deepspace2/plugnpin)) `GPL-3.0` `Docker`
* [Speed Test by OpenSpeedTest™](https://openspeedtest.com/) - 基于 HTML5 的网络性能评估工具。([源代码](https://github.com/openspeedtest/Speed-Test)) `MIT` `Docker`
* [Speedtest Tracker](https://docs.speedtest-tracker.dev/) - 监控互联网连接的性能和正常运行时间。([源代码](https://github.com/alexjustesen/speedtest-tracker)) `MIT` `Docker/K8S`
* [Upsnap](https://github.com/seriousm4x/UpSnap) - 简单的局域网唤醒（WOL）仪表板应用。可唤醒网络中的设备并查看其当前状态。`MIT` `Go/Docker`
* [Wakupator](https://github.com/Gibus21250/Wakupator) - 基于网络流量的局域网唤醒（Wake On LAN）设备管理器。`MIT` `C`
* [whois](https://github.com/KincaidYang/whois) - 用于查询域名、IP 地址、CIDR 前缀和 ASN 的 WHOIS/RDAP API，支持统一 JSON 输出、缓存、API 密钥身份验证、批量查询，以及面向 AI 助手的 MCP 支持。([演示](https://whois.ddnsip.cn/example.com)) `MIT` `Go/Docker`

### <a id="note-taking--editors"></a>笔记与编辑器

**[`^        back to top        ^`](#awesome-selfhosted)**

[笔记](https://en.wikipedia.org/wiki/Note-taking)编辑器。

*Related: [Wiki](#wikis)*

* [Blinko](https://blinko.space/) - 带有 AI 功能的个人笔记工具。([Source Code](https://github.com/blinkospace/blinko)) `AGPL-3.0` `Docker`
* [DailyTxT](https://github.com/PhiTux/DailyTxT) - 用于记录每日个人回忆的加密日记 Web 应用。支持搜索功能和加密文件上传。([Demo](https://dailytxt.phitux.de)) `MIT` `Docker`
* [Docs](https://docs.numerique.gouv.fr/) - 可扩展的协作笔记、Wiki 和文档平台。([Source Code](https://github.com/suitenumerique/docs)) `MIT` `K8S`
* [draw.io](https://draw.io) - 图表绘制软件，可用于创建流程图、工艺流程图、组织结构图、UML 图、ER 图和网络拓扑图。([Source Code](https://github.com/jgraph/drawio)) `Apache-2.0` `Javascript/Docker`
* [flatnotes](https://github.com/dullage/flatnotes) - 无需数据库的 Web 笔记应用，使用普通文件夹中的 Markdown 文件存储笔记。([Demo](https://demo.flatnotes.io)) `MIT` `Docker`
* [HedgeDoc](https://hedgedoc.org/) - 支持全平台的实时协作 Markdown 笔记工具，前身为 CodiMD 和 HackMD CE。([Demo](https://demo.hedgedoc.org/), [Source Code](https://github.com/hedgedoc/hedgedoc)) `AGPL-3.0` `Docker/Nodejs`
* [Joplin](https://joplinapp.org/) - 支持 Markdown 编辑器和加密功能的笔记应用，适用于移动设备和桌面平台。应用在客户端运行，并通过自建的 Nextcloud 实例或类似服务进行同步（Evernote 的替代品）。([Source Code](https://github.com/laurent22/joplin)) `MIT` `Nodejs`
* [Jotty](https://jotty.page) - 轻量但功能强大的替代方案，用于管理基于文件的个人笔记和检查清单。([Source Code](https://github.com/fccview/jotty)) `AGPL-3.0` `Docker`
* [Livebook](https://livebook.dev) - 基于 Markdown 的实时协作笔记本应用，支持运行 Elixir 代码片段、TeX 和 Mermaid 图表。可通过 Docker 或 Elixir 轻松部署。([Source Code](https://github.com/livebook-dev/livebook)) `Apache-2.0` `Elixir/Docker`
* [Many Notes](https://github.com/brufdev/many-notes) - 注重简洁性的 Markdown 笔记 Web 应用。 `MIT` `Docker`
* [Memos](https://usememos.com/) - 使用 SQLite 数据库文件的知识库。([Demo](https://demo.usememos.com/explore), [Source Code](https://github.com/usememos/memos)) `MIT` `Docker/Go`
* [Neverkin](https://neverkin.com/) - 支持协作写作、世界观构建和 D\&D 游戏会话规划的应用，提供用于整理笔记和故事的工具。([Demo](https://app.neverkin.com/guest-login), [Source Code](https://github.com/Tenebrie/neverkin/)) `GPL-3.0` `Nodejs/Docker`
* [Note Mark](https://notemark.docs.enchantedcode.co.uk/) - 简洁的 Web Markdown 笔记应用。([Source Code](https://github.com/enchant97/note-mark)) `AGPL-3.0` `Docker`
* [NoteDiscovery](https://www.notediscovery.com/) - Markdown 笔记应用，支持纯文件存储、关系图视图和 MCP 集成（Obsidian、Notion 的替代品）。([Demo](https://gamosoft-notediscovery-demo.hf.space), [Source Code](https://github.com/gamosoft/NoteDiscovery)) `MIT` `Docker/Python`
* [Overleaf](https://www.overleaf.com/) - 基于 Web 的协作式 LaTeX 编辑器。([Source Code](https://github.com/overleaf/overleaf)) `AGPL-3.0` `Ruby`
* [Plainpad](https://plainpad.org) - 现代云端笔记应用，充分利用渐进式 Web 应用（PWA）技术的优势。([Demo](https://demo.plainpad.org), [Source Code](https://github.com/alextselegidis/plainpad)) `GPL-3.0` `PHP`
* [plumio](https://plumio.app/) - Markdown 笔记应用，支持实时预览、文档加密、多用户和多组织管理等功能。([Demo](https://demo.plumio.app/homepage), [Source Code](https://github.com/albertasaftei/plumio)) `AGPL-3.0` `Nodejs/Docker`
* [SilverBullet](https://silverbullet.md/) - 专为具有黑客思维的人群优化的笔记应用。([Demo](https://play.silverbullet.md/), [Source Code](https://github.com/silverbulletmd/silverbullet), [Clients](https://silverbullet.md/Libraries)) `MIT` `Docker/Deno`
* [Standard Notes](https://docs.standardnotes.com/self-hosting/getting-started) - 简洁且注重隐私的笔记应用。保护隐私，提高效率。这就是 Standard Notes。([Demo](https://app.standardnotes.com/), [Source Code](https://github.com/standardnotes/app)) `GPL-3.0` `Ruby`
* [TriliumNext Notes](https://github.com/TriliumNext/Trilium) - 跨平台的层级式笔记应用，专注于构建大型个人知识库（Trilium Notes 的分支项目）。`AGPL-3.0` `Nodejs/Docker/K8S`
* [Turtl](https://turtl.it/) - 完全注重隐私的个人数据库和笔记应用。([Source Code](https://github.com/turtl)) `GPL-3.0` `CommonLisp`
* [Writing](https://josephernest.github.io/writing/) - 轻量、无干扰的浏览器文本编辑器（支持 Markdown 和 LaTeX），写作时不会出现延迟。([Source Code](https://github.com/josephernest/writing)) `MIT` `Javascript`

### <a id="office-suites"></a>办公套件

**[`^        back to top        ^`](#awesome-selfhosted)**

[办公套件](https://en.wikipedia.org/wiki/List_of_office_suites)是一组办公效率软件，通常至少包含文字处理、电子表格和演示文稿程序。

* [Collabora Online Development Edition](https://www.collaboraoffice.com/code) - 基于 LibreOffice 构建的强大在线办公套件，支持所有主流文档、电子表格和演示文稿文件格式，可集成到自己的基础设施中。([Source Code](https://gerrit.collaboraoffice.com/plugins/gitiles/online)) `MPL-2.0` `C++`
* [CryptPad](https://cryptpad.org) - 专为协作而构建的办公套件，支持实时同步文档变更。([Source Code](https://github.com/cryptpad/cryptpad)) `AGPL-3.0` `Nodejs/Docker`
* [Digislides](https://ladigitale.dev/digislides/) - 快速、轻松地创建多媒体演示文稿（文档为法语）。([Demo](https://ladigitale.dev/digislides/), [Source Code](https://codeberg.org/ladigitale/Digislides)) `AGPL-3.0` `Nodejs/PHP`
* [Etherpad](https://etherpad.org/) - 高度可定制的在线编辑器，支持实时协作编辑。([Demo](https://demo.sandstorm.io/appdemo/h37dm17aa89yrd8zuqpdn36p6zntumtv08fjpu8a8zrte7q1cn60), [Source Code](https://github.com/ether/etherpad)) `Apache-2.0` `Nodejs/Docker`
* [Grist](https://getgrist.com/) - 新一代电子表格，支持关系型数据结构、基于公式的访问控制，以及可移植的独立文件格式（Airtable 的替代品）。([Demo](https://docs.getgrist.com), [Source Code](https://github.com/gristlabs/grist-core)) `Apache-2.0` `Nodejs/Python/Docker`
* [ONLYOFFICE](https://helpcenter.onlyoffice.com/faq/server-opensource.aspx) - 办公套件，可在一个平台中统一管理文档、项目、团队和客户关系。([Source Code](https://github.com/ONLYOFFICE/DocumentServer)) `AGPL-3.0` `Nodejs/Docker`

### <a id="password-managers"></a>密码管理器

**[`^        back to top        ^`](#awesome-selfhosted)**

[密码管理器](https://en.wikipedia.org/wiki/Password_manager)允许用户存储、生成和管理本地应用及在线服务的密码。

* [AliasVault](https://www.aliasvault.net) - 端到端加密密码管理器，内置电子邮件别名生成器和服务器。([Source Code](https://github.com/aliasvault/aliasvault)) `MIT` `Docker`
* [Bitwarden](https://bitwarden.com/) `⚠` - 密码管理器，提供 Web 应用、浏览器扩展和移动应用。([Source Code](https://github.com/bitwarden/server)) `AGPL-3.0` `Docker/C#`
* [Passbolt](https://www.passbolt.com/) - 协作式密码管理器。([Source Code](https://github.com/passbolt/passbolt_api)) `AGPL-3.0` `PHP/deb/K8S/Docker`
* [PassIt](https://passit.io/) - 简单的密码管理工具，支持按群组和用户共享密码，但不提供管理界面。([Demo](https://app.passit.io/), [Source Code](https://gitlab.com/passit)) `AGPL-3.0` `Docker/Python`
* [Psono](https://psono.com/) - 面向企业的密码管理器。([Demo](https://www.psono.pw), [Source Code](https://gitlab.com/esaqa/psono/psono-fileserver)) `Apache-2.0` `Python`
* [Teampass](https://teampass.net/) - 专为协作式密码管理设计的密码管理器。使用一个对称密钥加密所有共享密码和团队密码，并将密钥存储在服务器端的文件和数据库中。可在运行 Apache、MySQL 和 PHP 的任何服务器上使用。([Source Code](https://github.com/nilsteampassnet/TeamPass)) `GPL-3.0` `PHP`
* [Vaultwarden](https://github.com/dani-garcia/vaultwarden) - 使用 Rust 编写的轻量级 Bitwarden 服务器 API 实现。 `GPL-3.0` `Rust/Docker`

### <a id="pastebins"></a>粘贴板

**[`^        back to top        ^`](#awesome-selfhosted)**

[pastebin](https://en.wikipedia.org/wiki/Pastebin) 是一种在线内容托管服务，用于分享和存储代码及文本。

* [1time](https://1time.io) - 零知识的一次性机密分享服务。可为密码、API 密钥或文件创建一次性链接。在浏览器客户端加密，明文永远不会发送到服务器，并在达到允许的查看次数后自动销毁（默认为一次）。([Demo](https://1time.io), [Source Code](https://github.com/shingrus/1time.io)) `MIT` `Docker`
* [BinPastes](https://github.com/querwurzel/BinPastes) - 极简粘贴板，支持客户端加密、全文搜索和一次性消息。适合希望简单部署粘贴板的个人或小型用户群体。 `Apache-2.0` `Java`
* [ByteStash](https://github.com/jordan-dalby/ByteStash) - 提供简洁 Web 界面的粘贴板和文件存储服务。支持语法高亮、可选的用户身份验证和公开分享。([Demo](https://github.com/jordan-dalby/ByteStash?tab=readme-ov-file#demo)) `GPL-3.0` `Docker`
* [Chiyogami](https://github.com/rhee876527/chiyogami) - 粘贴板，支持 API、客户端加密、用户账户、语法高亮、Markdown 渲染等功能。([Demo](https://chiyogami.myaddr.dev/)) `BSD-3-Clause` `Docker`
* [dpaste](https://dpaste.org/) - 简单的粘贴板，支持多种文本和代码格式，生成易于记忆的短 URL。([Source Code](https://github.com/DarrenOfficial/dpaste)) `MIT` `Docker/Python`
* [lesma](https://lesma.eu) - 简单易用的粘贴应用，支持通过浏览器和命令行操作。([Demo](https://lesma.eu), [Source Code](https://gitlab.com/ogarcia/lesma)) `GPL-3.0` `Rust/Docker`
* [Local Content Share](https://github.com/Tanq16/local-content-share) - 在本地网络中存储和分享文本片段及文件。 `MIT` `Docker/Go`
* [not-th.re](https://not-th.re) - 简单的粘贴内容分享平台，支持客户端加密，并集成基于浏览器的 Monaco 代码编辑器。([Demo](https://not-th.re), [Source Code](https://github.com/not-three/main)) `AGPL-3.0` `Nodejs/Docker`
* [Opengist](https://opengist.io) - 基于 Git 的粘贴板。([Demo](https://demo.opengist.io), [Source Code](https://github.com/thomiceli/opengist)) `AGPL-3.0` `Docker/Go/Nodejs`
* [paaster](https://paaster.io) - 以简洁易用为目标构建的端到端加密粘贴板。([Source Code](https://github.com/WardPearce/paaster)) `AGPL-3.0` `Docker`
* [pacebin](https://git.crueter.xyz/crueter/pacebin) - 超精简的粘贴板和文件上传服务，专注于缩小可执行文件体积、提高可移植性并简化配置。([Demo](https://paste.crueter.xyz)) `AGPL-3.0` `C`
* [Password Pusher](https://pwpush.com) - 极其简单的应用，可通过 Web 安全地传递密码（或文本）。密码会在达到指定查看次数和/或经过指定时间后自动过期。([Source Code](https://github.com/pglombardo/PasswordPusher)) `Apache-2.0` `Docker/K8S/Ruby`
* [Pastefy](https://pastefy.app/) - 美观、简洁且易于部署的粘贴板，支持可选的客户端加密、多标签粘贴、API、语法高亮编辑器等功能。([Source Code](https://github.com/interaapps/pastefy), [Clients](https://github.com/topics/pastefy-addon)) `MIT` `Docker/K8S/Java`
* [PrivateBin](https://privatebin.info/) - 极简粘贴板和讨论区，服务器无法获知所托管的数据内容。([Demo](https://privatebin.net/), [Source Code](https://github.com/PrivateBin/PrivateBin)) `Zlib` `PHP`
* [rustypaste](https://github.com/orhun/rustypaste) - 极简文件上传和粘贴板服务。 `MIT` `Rust`
* [Snipo](https://github.com/MohamedElashri/snipo) - 轻量级自托管代码片段管理器，可通过文件夹和标签保存、整理代码及文本片段，并支持 API 和 GitHub Gist 同步。([Demo](https://snipo.melashri.dev/)) `AGPL-3.0` `Go/Docker`
* [SnyPy](https://snypy.com) - 本地部署的代码片段管理器。([Demo](https://app.snypy.com), [Source Code](https://github.com/snypy)) `MIT` `Docker`
* [Spacebin](https://spaceb.in) - 粘贴板服务器，支持服务端语法高亮、无 JavaScript 的界面、密码加密粘贴内容、内容集合和可选的用户账户。([Demo](https://spaceb.in), [Source Code](https://github.com/lukewhrit/spacebin)) `Apache-2.0` `Go/Docker`
* [Sup3rS3cretMes5age](https://github.com/algolia/sup3rS3cretMes5age) - 非常简单易部署、易使用的秘密消息服务，使用 Hashicorp Vault 存储机密信息。 `MIT` `Go`
* [Wastebin](https://github.com/matze/wastebin) - 轻量、极简且快速的粘贴板，使用 SQLite 作为后端。([Demo](https://bin.bloerg.net)) `MIT` `Rust/Docker`
* [Yopass](https://github.com/jhaals/yopass) - 安全地分享机密信息、密码和文件。([Demo](https://yopass.se/)) `Apache-2.0` `Go/Docker`

### <a id="personal-dashboards"></a>个人仪表板

**[`^        back to top        ^`](#awesome-selfhosted)**

用于访问信息和应用程序的仪表板。

*Related: [监控与状态页面](#monitoring--status-pages), [书签与链接分享](#bookmarks-and-link-sharing)*

* * [Compass](https://adinhodovic.github.io/compass/) - 用于展示服务、仪表板和文档的起始页，支持从 Docker、Kubernetes 和 Tailscale 等来源自动发现内容。([源代码](https://github.com/adinhodovic/compass)) `Apache-2.0` `Go/Docker/K8S`
* * [Dashy](https://dashy.to/) - 功能丰富的家庭实验室主页，支持通过简单的 YAML 配置进行设置。([演示](https://demo.dashy.to/), [源代码](https://github.com/lissy93/dashy)) `MIT` `Nodejs/Docker`
* * [Glance](https://github.com/glanceapp/glance) - 高度可定制的仪表板，可将所有信息源集中展示在一个位置。`AGPL-3.0` `Docker/Go`
* * [gobookmarks](https://github.com/arran4/gobookmarks) - 用于展示存储在 GitHub、GitLab 或本地 Git 中的书签的起始页。`AGPL-3.0` `Go/Docker`
* * [Heimdall](https://heimdall.site/) - 优雅地集中管理所有 Web 应用程序的解决方案。([源代码](https://github.com/linuxserver/Heimdall)) `MIT` `PHP`
* * [Homarr](https://homarr.dev) - 简洁现代的仪表板，提供丰富的集成功能和基于 Web 的配置界面。([源代码](https://github.com/homarr-labs/homarr)) `MIT` `Docker/Nodejs`
* * [Homepage by gethomepage](https://github.com/gethomepage/homepage) - 高度可定制的主页（也称为起始页或应用程序仪表板），支持 Docker 和服务 API 集成。`GPL-3.0` `Docker/Nodejs`
* * [Homepage by tomershvueli](https://github.com/tomershvueli/homepage) - 简洁、独立的 PHP 页面，作为访问服务器和 Web 的入口。`MIT` `PHP`
* * [Homer](https://github.com/homer-dashboard/homer) - 极其简单的静态主页，用于展示服务器上的服务，支持简单的 YAML 配置和连通性检查。([演示](https://homer-demo.netlify.app)) `Apache-2.0` `Docker/K8S/Nodejs`
* * [Hubleys](https://github.com/knrdl/hubleys-dashboard) - 通过集中式 YAML 配置，为多个用户创建个人仪表板，以便整理和管理链接。`MIT` `Docker`
* * [LinkStack](https://linkstack.org/) - 将所有社交媒体平台的链接集中展示在一个页面上，并通过直观、易用的用户/管理员界面进行自定义（Linktree 和 Manylink 的替代方案）。([演示](https://linksta.cc/), [源代码](https://github.com/LinkStackOrg/LinkStack)) `AGPL-3.0` `PHP/Docker`
* * [LittleLink](https://littlelink.io/) - 简洁的个人简介链接页面解决方案，提供 100 多种品牌按钮（Linktree 的替代方案）。([演示](https://littlelink.io/), [源代码](https://github.com/sethcottle/littlelink)) `MIT` `Javascript`
* * [Mafl](https://mafl.hywax.space/) - 简约灵活的主页。([源代码](https://github.com/hywax/mafl)) `MIT` `Docker/Nodejs`
* * [Nimbus](https://nimbus.turboot.com/) - 现代化的家庭实验室仪表板，支持拖放操作、可视化编辑器和简单配置。([演示](https://nimbus.turboot.com/), [源代码](https://github.com/Turbootzz/Nimbus)) `AGPL-3.0` `Docker`
* * [Personal Management System](https://volmarg.github.io/) - 管理日常生活中的各项事务，涵盖简单的待办事项列表、笔记，以及付款和日程安排。([演示](https://github.com/Volmarg/personal-management-system#documentation--demo), [源代码](https://github.com/Volmarg/personal-management-system)) `MIT` `Docker`
* * [portkey](https://portkey.page) - 简单的 Web 门户，可用作启动页，集中展示各种链接和 URL，同时支持添加自定义页面，所有内容均通过单个配置文件管理。([演示](https://demo.portkey.page), [源代码](https://github.com/kodehat/portkey)) `AGPL-3.0` `Go/Docker`
* * [ryot](https://github.com/ignisda/ryot) - 追踪生活中的各个方面，例如媒体消费、健身等。([演示](https://github.com/IgnisDa/ryot?tab=readme-ov-file#-demo)) `GPL-3.0` `Docker`
* * [Starbase 80](https://github.com/notclickable-jordan/starbase-80) - 简洁的主页，采用 iPad 风格的应用程序网格布局，适用于移动设备和桌面设备。使用单个 JSON 配置文件。`MIT` `Docker`
* * [Your Spotify](https://github.com/Yooooomi/your_spotify) `⚠` - 可以记录 Spotify 的收听活动，并通过 Web 应用程序提供相关统计数据。`MIT` `Nodejs/Docker`

### <a id="photo-galleries"></a>照片图库

**[`^        back to top        ^`](#awesome-selfhosted)**

[图库](https://en.wikipedia.org/wiki/Gallery_Software)是一种帮助用户发布或分享照片、图片、视频及其他数字媒体的软件。

*Related: [静态站点生成器](#static-site-generators), [媒体流 - 视频流](#media-streaming---video-streaming), [内容管理系统 (CMS)](#content-management-systems-cms)*

* [Chevereto](https://chevereto.com/) - 功能全面的图像分享软件。只需几分钟，即可创建属于自己的个人图床网站。([Source Code](https://github.com/chevereto/chevereto)) `AGPL-3.0` `PHP/Docker`
* [ChronoFrame](https://chronoframe.bh8.ga/) - 个人相册应用，支持在线照片管理、Live/Motion Photos 和地图浏览。([Demo](https://lens.bh8.ga/), [Source Code](https://github.com/HoshinoSuzumi/chronoframe)) `MIT` `Nodejs/Docker`
* [Damselfly](https://damselfly.info) - 面向大型图像集合的高速服务器端照片管理系统。支持人脸检测、人脸和物体识别、强大的搜索功能以及 EXIF 关键词标记。可运行于 Linux、MacOS 和 Windows。([Source Code](https://github.com/webreaper/damselfly)) `GPL-3.0` `Docker/C#/.NET`
* [Ente](https://ente.com/) - 端到端加密的照片分享平台（Google Photos、Apple Photos 的替代方案）。([Source Code](https://github.com/ente/ente)) `AGPL-3.0` `Docker/Nodejs/Go`
* [HomeGallery](https://home-gallery.org) - 用于浏览个人照片和视频，支持标签管理、移动设备适配以及 AI 驱动的图像发现功能。([Demo](https://demo.home-gallery.org), [Source Code](https://github.com/xemle/home-gallery)) `MIT` `Nodejs/Docker`
* [Immich Kiosk](https://github.com/damongolding/immich-kiosk) - 轻量级幻灯片应用，可运行于信息亭设备和浏览器，并使用 Immich 作为数据源。([Clients](https://github.com/immich-app/immich)) `GPL-3.0` `Docker/Go`
* [Immich](https://immich.app/) - 直接从手机备份照片和视频的解决方案（Google Photos 的替代方案）。([Demo](https://github.com/immich-app/immich#demo), [Source Code](https://github.com/immich-app/immich)) `AGPL-3.0` `Docker`
* [LibrePhotos](https://github.com/LibrePhotos/librephotos) - 照片管理服务，特别注重提供丰富的数据图表（Google Photos 的替代方案）。([Clients](https://docs.librephotos.com/docs/user-guide/mobile/)) `MIT` `Python/Docker`
* [Lychee](https://lycheeorg.github.io/) - 基于网格和相册的照片管理系统。([Source Code](https://github.com/LycheeOrg/Lychee)) `MIT` `PHP/Docker`
* [Mediagoblin](https://mediagoblin.org) - 任何人都可以自行部署的媒体发布平台（Flickr、YouTube、SoundCloud 的替代方案）。([Source Code](https://git.savannah.gnu.org/cgit/mediagoblin.git/tree/)) `AGPL-3.0` `Python`
* [Memtly](https://docs.memtly.com/) - 活动照片分享平台和相册，提供幻灯片播放功能，访客可以通过 QR 码查看和分享回忆。([Demo](https://demo.memtly.com/), [Source Code](https://github.com/Memtly/Memtly.Community)) `GPL-3.0` `C#/Docker`
* [Nextcloud Memories](https://memories.gallery/) - 快速、现代且功能强大的照片管理套件，以 Nextcloud 应用的形式运行。([Demo](https://demo.memories.gallery/apps/memories/), [Source Code](https://github.com/pulsejet/memories)) `AGPL-3.0` `PHP`
* [Photofield](https://github.com/SmilyOrg/photofield) - 实验性的高速照片查看器。 `MIT` `Docker/Go`
* [PhotoPrism](https://photoprism.org) - 基于 Go 和 Google TensorFlow 构建的个人照片管理工具。利用最新技术自动为照片添加标签并查找图片，方便浏览、整理和分享个人照片集。([Demo](https://demo.photoprism.app/library/browse), [Source Code](https://github.com/photoprism/photoprism)) `AGPL-3.0` `Go/Docker`
* [Photoview](https://photoview.github.io/) - 适用于个人服务器的简单易用的照片图库。专为摄影师打造，旨在提供便捷、快速的目录浏览体验，轻松管理数千张高分辨率照片。([Demo](https://photoview.github.io/), [Source Code](https://github.com/photoview/photoview)) `GPL-3.0` `Go/Docker`
* [PiGallery 2](https://bpatrik.github.io/pigallery2/) - 以目录为核心的照片图库网站，提供丰富的 UI，并针对低资源服务器进行了优化。([Source Code](https://github.com/bpatrik/pigallery2)) `MIT` `Docker/Nodejs`
* [Piwigo](https://piwigo.org/) - 面向 Web 的照片图库软件，由活跃的用户和开发者社区共同打造。([Source Code](https://github.com/Piwigo/Piwigo)) `GPL-2.0` `PHP`
* [SPIS](https://github.com/gbbirkisson/spis) - 简单、轻量且快速的媒体服务器，提供良好的移动设备支持。 `GPL-3.0` `Docker/Rust`
* [This week in past](https://github.com/RouHim/this-week-in-past) - 汇总往年本周拍摄的照片，并通过简单的幻灯片在网页上展示。 `MIT` `Docker/Rust`
* [Thumbor](http://thumbor.org/) - 智能图像处理服务，支持按需裁剪、调整尺寸、应用滤镜和优化图像。([Source Code](https://github.com/thumbor/thumbor)) `MIT` `Python/Docker`
* [Zenphoto](https://www.zenphoto.org/) - 图库和 CMS 项目。([Source Code](https://github.com/zenphoto/zenphoto)) `GPL-2.0` `PHP`

### <a id="polls-and-events"></a>投票与活动

**[`^        back to top        ^`](#awesome-selfhosted)**

用于组织[投票](https://en.wikipedia.org/wiki/Opinion_poll)和[活动](https://en.wikipedia.org/wiki/Event)的软件。

*Related: [预订与日程安排](#booking-and-scheduling)*

* [Bitpoll](https://github.com/fsinfuhh/Bitpoll) - 用于针对日期、时间或一般问题发起投票。 ([Demo](https://bitpoll.de/)) `GPL-3.0` `Docker/Python`
* [Bracket](https://docs.bracketapp.nl/) - 灵活的锦标赛管理系统，可创建赛事赛制、添加队伍、安排比赛、跟踪比分，并实时向公众展示排名。 ([Demo](https://www.bracketapp.nl/demo), [Source Code](https://github.com/evroon/bracket)) `AGPL-3.0` `Docker/Nodejs`
* [Christmas Community](https://github.com/Wingysam/Christmas-Community) - 为整个家庭创建一个简单的平台，让家人查找彼此想要的礼物，避免重复送礼。 `AGPL-3.0` `Docker/Nodejs`
* [Claper](https://claper.co/) - 为演示幻灯片添加问答、投票、测验、表单、实时字幕和互动反馈功能（Slido、AhaSlides 和 Mentimeter 的替代方案）。 ([Source Code](https://github.com/ClaperCo/Claper)) `GPL-3.0` `Elixir/Docker`
* [ClearFlask](https://clearflask.com) - 社区反馈管理工具，用于收集用户反馈并确定公开产品路线图的优先级（Canny、UserVoice 和 Upvoty 的替代方案）。 ([Demo](https://product.clearflask.com), [Source Code](https://github.com/clearflask/clearflask)) `AGPL-3.0` `Docker`
* [docassemble](https://docassemble.org/) - 基于 Python、YAML 和 Markdown 的引导式访谈与文档自动生成系统。 ([Demo](https://demo.docassemble.org/run/legal), [Source Code](https://github.com/jhpyle/docassemble)) `MIT` `Docker/Python`
* [EventSchedule](https://eventschedule.com/) - 分享活动、出售门票，并促进社区交流。 ([Source Code](https://github.com/eventschedule/eventschedule)) `AAL` `PHP/Docker`
* [Fider](https://fider.io) - 用于收集反馈并确定反馈优先级的开放平台（UserVoice 的替代方案）。 ([Demo](https://demo.fider.io), [Source Code](https://github.com/getfider/fider)) `MIT` `Docker`
* [Formbricks](https://formbricks.com) - 基于全球规模最大的调查问卷技术栈构建的体验管理套件。可在客户旅程的每个阶段收集反馈，帮助了解客户的需求。 ([Demo](https://app.formbricks.com), [Source Code](https://github.com/formbricks/formbricks)) `AGPL-3.0` `Nodejs/Docker`
* [Framadate](https://framadate.org/abc/) - 在线服务，可快速、轻松地安排会面或做出决定：创建投票、设置待选日期或主题、将投票链接发送给朋友或同事，然后通过讨论达成决定。 ([Demo](https://framadate.org/aqg259dth55iuhwm), [Source Code](https://framagit.org/framasoft/framadate?)) `CECILL-B` `PHP`
* [Gancio](https://gancio.org/) - 用于分享本地社区活动和日程安排。 ([Demo](https://demo.gancio.org/), [Source Code](https://framagit.org/les/gancio)) `AGPL-3.0` `Nodejs`
* [gathio](https://docs.gath.io/) - 可自动销毁、可分享且无需注册的活动页面。 ([Demo](https://gath.io/), [Source Code](https://github.com/lowercasename/gathio)) `GPL-3.0` `Nodejs/Docker`
* [HeyForm](https://heyform.net) - 表单构建工具，任何人都可以使用它创建富有互动性的对话式表单，用于调查、问卷、测验和投票。 ([Source Code](https://github.com/heyform/heyform)) `AGPL-3.0` `Docker`
* [hitobito](https://hitobito.com) - 管理复杂的群组层级结构，包括成员、活动等内容。 ([Demo](https://demo.hitobito.com/en/users/sign_in), [Source Code](https://github.com/hitobito/hitobito)) `AGPL-3.0` `Ruby`
* [LimeSurvey](https://www.limesurvey.org) - 功能丰富的 Web 投票软件，支持复杂的调查逻辑。 ([Demo](https://demo.limesurvey.org), [Source Code](https://github.com/LimeSurvey/LimeSurvey)) `GPL-2.0` `PHP`
* [Meetable](https://events.indieweb.org) - 轻量级活动聚合工具。 ([Source Code](https://github.com/aaronpk/Meetable)) `MIT` `PHP`
* [Mobilizon](https://mobilizon.org) - 联邦式工具，帮助用户查找、创建和组织活动及群组。 ([Source Code](https://framagit.org/framasoft/mobilizon/)) `AGPL-3.0` `Elixir/Docker`
* [OpnForm](https://opnform.com) - 美观易用的表单构建工具。 ([Demo](https://opnform.com/forms/create/guest), [Source Code](https://github.com/OpnForm/OpnForm)) `AGPL-3.0` `PHP/Nodejs/Docker`
* [Revel](https://www.letsrevel.io) `⚠` - 面向社区的活动管理与票务平台。 ([Demo](https://demo.letsrevel.io), [Source Code](https://github.com/letsrevel/revel-backend), [Clients](https://github.com/letsrevel)) `MIT` `Python/Docker`

### <a id="proxy"></a>代理

**[`^        back to top        ^`](#awesome-selfhosted)**

[代理服务器](https://en.wikipedia.org/wiki/Proxy_server) 是一种服务器应用程序，充当请求资源的客户端与提供该资源的服务器之间的中介。本节介绍正向代理（即出站代理）。有关反向代理，请参阅 Web 服务器一节。

*Related: [Web 服务器](#web-servers)*

* [g3proxy](https://g3-project.readthedocs.io/projects/g3proxy/en/latest/) - 正向代理服务器，支持代理链、协议检查、MITM 拦截、ICAP 适配和透明代理。 ([Source Code](https://github.com/bytedance/g3/tree/master/g3proxy)) `Apache-2.0` `Rust/deb`
* [GitProxy](https://git-proxy.finos.org/) - Git 代理，可对所有出站 git push 操作应用规则和工作流，并确保操作符合规范。支持 HTTP/HTTPS 和 SSH 协议，并提供安全扫描与验证功能。 ([Source Code](https://github.com/finos/git-proxy)) `Apache-2.0` `Nodejs/Docker`
* [imagor](https://github.com/cshum/imagor) - 基于 libvips 构建的高性能、安全图像处理服务器和 Go 库，支持按需调整尺寸、裁剪、滤镜处理、格式转换、图像合成、签名 URL，以及适用于高并发吞吐量的流式处理管道。 `Apache-2.0` `Docker`
* [imgproxy](https://imgproxy.net/) - 快速、安全的独立服务器，用于调整远程图像的尺寸和转换图像格式。 ([Source Code](https://github.com/imgproxy/imgproxy)) `MIT` `Go/Docker/K8S`
* [Outline Server](https://getoutline.org/) - 代理服务器，为每个访问密钥运行一个 Shadowsocks 实例，并提供用于管理访问密钥的 REST API。 ([Source Code](https://github.com/OutlineFoundation/outline-server)) `Apache-2.0` `Docker/Nodejs`
* [Privoxy](https://www.privoxy.org) - 非缓存型 Web 代理，具有高级过滤功能，可增强隐私保护、修改网页数据和 HTTP 标头、控制访问权限，以及移除广告和其他令人厌烦的互联网内容。 `GPL-2.0` `C/deb`
* [sish](https://github.com/antoniomika/sish) - 仅使用 SSH 即可建立指向 localhost 的 HTTP(S)/WS(S)/TCP 隧道（serveo/ngrok 的替代方案）。 `MIT` `Go/Docker`
* [socks5-proxy-server](https://github.com/nskondratev/socks5-proxy-server) - SOCKS5 代理服务器，内置身份验证和 Telegram 机器人，可用于用户管理及流量使用统计（适合按 GB 流量计费的场景）。采用 Docker 容器化部署，安装简单。 `Apache-2.0` `Docker`
* [Squid](http://www.squid-cache.org/) - 支持 HTTP、HTTPS、FTP 等协议的 Web 缓存代理。通过缓存并重复使用经常请求的网页，减少带宽消耗并缩短响应时间。 ([Source Code](https://code.launchpad.net/squid)) `GPL-2.0` `C/deb`
* [Tinyproxy](https://tinyproxy.github.io/) - 轻量级 HTTP/HTTPS 代理守护进程。 ([Source Code](https://github.com/tinyproxy/tinyproxy)) `GPL-2.0` `C/deb`

### <a id="recipe-management"></a>食谱管理

**[`^        back to top        ^`](#awesome-selfhosted)**

用于管理[食谱](https://en.wikipedia.org/wiki/Recipe)的软件和工具。

* * [Bar Assistant](https://barassistant.app/) - 管理家庭酒吧，添加原料、搜索鸡尾酒并创建自定义鸡尾酒配方。([Demo](https://demo.barassistant.app/), [Source Code](https://github.com/karlomikus/bar-assistant)) `MIT` `PHP/Docker`
* * [CookCLI](https://cooklang.org) - 用于自动化膳食规划和购物的命令行工具，支持使用 Cooklang 食谱，可编写脚本以适配 UNIX 工作流，并内置 Web 服务器。([Source Code](https://github.com/cooklang/CookCLI)) `MIT` `Rust`
* * [Fork Recipes](https://mikebgrep.github.io/forkapi/latest/clients/) - 轻松管理食谱。([Source Code](https://github.com/mikebgrep/fork.recipes)) `BSD-3-Clause` `Docker`
* * [ManageMeals](https://managemeals.com/) - 管理食谱，通过 URL 导入食谱并进行整理，全程没有广告或多余文本。([Source Code](https://github.com/managemeals/manage-meals-web)) `GPL-3.0` `Docker`
* * [Mealie](https://nightly.mealie.io/) - 一款受 Material Design 启发的食谱管理工具，支持分类和标签管理、购物清单、膳食计划以及站点自定义。Mealie 注重简洁的交互体验，让全家人都能轻松使用这款应用。([Demo](https://demo.mealie.io), [Source Code](https://github.com/mealie-recipes/mealie)) `MIT` `Python`
* * [RecipeSage](https://github.com/julianpoy/recipesage) - 食谱收藏、膳食计划整理和购物清单管理工具，支持直接从任意 URL 导入食谱。([Demo](https://recipesage.com)) `AGPL-3.0` `Nodejs`
* * [Recipya](https://recipes.musicavis.ca) - 简洁、易用且功能强大的食谱管理工具，全家人都能轻松使用。([Demo](https://recipes.musicavis.ca/guide/login), [Source Code](https://github.com/reaper47/recipya)) `GPL-3.0` `Docker/Go`
* * [Tamari](https://tamariapp.com) - 内置食谱集的 Web 食谱管理应用。支持按收藏和分类整理食谱、创建购物清单以及规划膳食。([Demo](https://app.tamariapp.com), [Source Code](https://github.com/alexbates/Tamari)) `GPL-3.0` `Docker/Python`
* * [Vanilla Cookbook](https://vanilla-cookbook.readthedocs.io/en/) - 一款将复杂性隐藏在底层的食谱管理工具，力求让用户体验尽可能简洁、纯粹。([Source Code](https://github.com/jt196/vanilla-cookbook)) `GPL-3.0` `Docker/Nodejs`
* * [What To Cook?](https://github.com/kassner/whattocook) - 根据家中现有的食材，为你推荐今天可以烹饪的菜谱。`AGPL-3.0` `Docker`

### <a id="remote-access"></a>远程访问

**[`^        back to top        ^`](#awesome-selfhosted)**

[远程桌面](https://en.wikipedia.org/wiki/Remote_desktop_software) 和 [SSH](https://en.wikipedia.org/wiki/Secure_Shell) 服务器及 Web 管理界面，用于远程管理计算机系统。

* * [Cardea](https://github.com/hectorm/cardea) - SSH 堡垒服务器，支持访问控制、会话录制以及可选的 TPM 密钥保护。`EUPL-1.2` `Go/Docker`
* * [Engity's Bifröst](https://bifroest.engity.org/) - 高度可定制的 SSH 服务器，提供多种用户身份验证方式，并支持灵活配置用户会话的执行位置和方式。([Source Code](https://github.com/engity-com/bifroest)) `Apache-2.0` `Go/Docker`
* * [Firezone](https://www.firezone.dev/) - 支持 WireGuard 协议的安全远程访问网关。提供 Web GUI、一行安装脚本、多因素身份验证（MFA）和单点登录（SSO）。([Source Code](https://github.com/firezone/firezone)) `Apache-2.0` `Elixir/Docker`
* * [Guacamole](https://guacamole.apache.org) - 无需客户端的远程桌面网关，支持 VNC 和 RDP 等标准协议。([Source Code](https://github.com/apache/guacamole-server)) `Apache-2.0` `Java/C`
* * [MeshCentral](https://meshcentral.com/) - 运行自己的 Web 服务器，从而远程管理和控制本地网络或互联网中任意位置的计算机。([Source Code](https://github.com/Ylianst/MeshCentral)) `Apache-2.0` `Nodejs`
* * [ShellHub](https://www.shellhub.io) - 现代化 SSH 服务器，可通过命令行（使用任意 SSH 客户端）或基于 Web 的用户界面远程访问 Linux 设备，可作为 sshd 的替代方案。([Source Code](https://github.com/shellhub-io/shellhub)) `Apache-2.0` `Docker`
* * [Sshwifty](https://github.com/nirui/sshwifty) - 专为 Web 设计的 SSH 和 Telnet 连接器。([Demo](https://sshwifty-demo.nirui.org)) `AGPL-3.0` `Go/Docker`
* * [Termix](https://docs.termix.site/) - 无需客户端的 Web 服务器管理平台，提供 SSH 终端、隧道和文件编辑功能。([Source Code](https://github.com/Termix-SSH/Termix)) `Apache-2.0` `Docker`
* * [Warpgate](https://github.com/warp-tech/warpgate) - 完全透明的 SSH、HTTPS、Kubernetes、MySQL 和 Postgres 堡垒/PAM，无需安装额外的客户端软件。`Apache-2.0` `Rust/Docker`

### <a id="resource-planning"></a>资源规划

**[`^        back to top        ^`](#awesome-selfhosted)**

用于[资源与供应规划](https://en.wikipedia.org/wiki/Resource_planning)的软件和工具，包括[企业资源与供应规划（ERP）](https://en.wikipedia.org/wiki/Enterprise_resource_planning)。

*Related: [资金、预算与管理](#money-budgeting--management), [库存管理](#inventory-management)*

* * [Dolibarr](https://www.dolibarr.org/) - 现代化 CRM 软件套件，用于管理公司或基金会的各项业务活动（联系人、供应商、发票、订单、库存、日程安排、会计等）。([Demo](https://www.dolibarr.org/onlinedemo.php), [Source Code](https://github.com/Dolibarr/dolibarr)) `GPL-3.0` `PHP/deb`
* * [ERPNext](https://frappe.io/erpnext) - 帮助你管理和运营业务的 ERP 系统。([Source Code](https://github.com/frappe/erpnext)) `GPL-3.0` `Python/Docker`
* * [farmOS](https://farmos.org/) - 基于 Web 的农场记录管理应用。([Demo](https://farmos-demo.rootedsolutions.io/), [Source Code](https://github.com/farmOS/farmOS)) `GPL-2.0` `PHP/Docker`
* * [grocy](https://grocy.info/) - 超越冰箱管理的 ERP 系统，为家庭提供食品杂货和日常家居事务管理解决方案。([Demo](https://en.demo.grocy.info/), [Source Code](https://github.com/grocy/grocy)) `MIT` `PHP/Docker`
* * [LedgerSMB](https://ledgersmb.org/) - 面向中小型企业的集成式会计与 ERP 系统，支持复式记账、预算、发票、报价、项目、订单、库存管理、运输等功能。([Source Code](https://github.com/ledgersmb/LedgerSMB)) `GPL-2.0` `Docker/Perl`
* * [Odoo](https://www.odoo.com) - 一套基于 Web 的 ERP 商业应用程序。([Demo](https://demo.odoo.com/), [Source Code](https://github.com/odoo/odoo)) `LGPL-3.0` `Python/deb/Docker`
* * [OFBiz](https://ofbiz.apache.org/) - 企业资源规划系统，提供一套灵活的商业应用程序，可适用于各个行业。([Source Code](https://github.com/apache/ofbiz-framework)) `Apache-2.0` `Java`
* * [Tryton](https://www.tryton.org/) - 商业管理解决方案。([Demo](https://www.tryton.org/demo), [Source Code](https://foss.heptapod.net/tryton/tryton)) `GPL-3.0` `Python`

### <a id="search-engines"></a>搜索引擎

**[`^        back to top        ^`](#awesome-selfhosted)**

[搜索引擎](https://en.wikipedia.org/wiki/Search_engine_\(computing\))是一种[信息检索系统](https://en.wikipedia.org/wiki/Information_retrieval)，旨在帮助用户查找存储在计算机系统中的信息，其中包括 [Web 搜索引擎](https://en.wikipedia.org/wiki/Web_search_engine)。

* [Aleph](https://aleph.occrp.org/) - 用于索引大量文档（PDF、Word、HTML）和结构化数据（CSV、XLS、SQL）的工具，方便用户浏览和搜索。该工具主要面向调查性新闻报道场景构建。([演示](https://aleph.occrp.org/)，[源代码](https://github.com/alephdata/aleph)) `MIT` `Docker/K8S`
* [Amgix](https://amgix.io) - 混合搜索引擎，专为灵活部署和处理现实场景中的非规整数据而设计。([演示](https://findgovdata.org)，[源代码](https://github.com/amgix/amgix-server)，[客户端](https://github.com/orgs/amgix/repositories)) `AGPL-3.0` `Docker/K8S`
* [Apache Solr](https://lucene.apache.org/solr/) - 企业级搜索平台，提供全文搜索、命中高亮、分面搜索、实时索引、动态集群以及丰富的文档处理功能（例如 Word、PDF）。([源代码](https://github.com/apache/solr)) `Apache-2.0` `Java/Docker/K8S`
* [Fess](https://fess.codelibs.org/) - 功能强大且易于部署的企业级搜索服务器。([演示](https://search.n2sm.co.jp/)，[源代码](https://github.com/codelibs/fess)) `Apache-2.0` `Java/Docker`
* [Manticore Search](https://github.com/manticoresoftware/manticoresearch/) - 提供全文搜索和数据分析功能，能够快速响应小型、中型和大型数据集的查询（Elasticsearch 的替代方案）。 `GPL-3.0` `Docker/deb/C++/K8S`
* [MeiliSearch](https://www.meilisearch.com) - 高相关性、即时响应且支持容错拼写的全文搜索 API。([源代码](https://github.com/meilisearch/MeiliSearch)) `MIT` `Rust/Docker/deb`
* [Meme Search](https://github.com/neonwatty/meme-search) - 由 AI 驱动的表情包搜索引擎。使用视觉语言模型自动提取图像描述，然后通过向量嵌入建立索引，支持语义搜索和关键词搜索。([源代码](https://github.com/meme-search/meme-search)) `Apache-2.0` `Docker`
* [Nogon](https://nogon.eu/) - 个人网页搜索引擎，可自动为访问过的网站建立索引。支持离线查看本地搜索结果预览、本地文件、多用户管理以及可选的语义搜索。([演示](https://demo.nogon.eu/)，[源代码](https://github.com/asciimoo/nogon)) `AGPL-3.0` `Go/Docker`
* [OpenSearch](https://opensearch.org) - 分布式 RESTful 搜索引擎。([源代码](https://github.com/opensearch-project/OpenSearch)) `Apache-2.0` `Java/Docker/K8S/deb`
* [SearXNG](https://docs.searxng.org/) `⚠` - 网络元搜索引擎，可聚合来自各种搜索服务和数据库的结果（Searx 的分支项目）。([源代码](https://github.com/searxng/searxng/)) `AGPL-3.0` `Python/Docker`
* [Sosse](https://sosse.readthedocs.io/en/stable/) - 基于 Selenium 的搜索引擎和网络爬虫，支持离线归档。([源代码](https://gitlab.com/biolds1/sosse)) `AGPL-3.0` `Python/Docker`
* [Typesense](https://typesense.org) - 极速且支持容错拼写的搜索引擎，注重提升开发者体验和易用性。([源代码](https://github.com/typesense/typesense)) `GPL-3.0` `C++/Docker/K8S/deb`
* [Websurfx](https://github.com/neon-mmd/websurfx) `⚠` - 聚合其他搜索引擎的搜索结果（元搜索引擎），不含广告，同时注重隐私和安全。该工具速度极快，并提供高度可定制性（SearX 的替代方案）。 `AGPL-3.0` `Rust/Docker`
* [Yacy](https://yacy.net/en/index.html) - 基于对等网络的去中心化搜索引擎服务器。([源代码](https://github.com/yacy/yacy_search_server)) `GPL-2.0` `Java/Docker/K8S`

### <a id="self-hosting-solutions"></a>自托管解决方案

**[`^        back to top        ^`](#awesome-selfhosted)**

用于轻松安装、管理和配置自托管服务及应用程序的软件。

* [DietPi](https://dietpi.com/) - 针对单板计算机优化的精简版 Debian OS，可让你轻松安装和管理多个用于家庭自托管的服务。([Source Code](https://github.com/MichaIng/DietPi)) `GPL-2.0` `Shell`
* [DockSTARTer](https://dockstarter.com/) - 帮助你快速上手使用 Docker 运行家庭服务器应用。([Source Code](https://github.com/GhostWriters/DockSTARTer)) `MIT` `Shell`
* [Dropserver](https://dropserver.org) - 用于运行个人 Web 服务的应用平台。([Source Code](https://github.com/teleclimber/Dropserver/)) `Apache-2.0` `Go/Deno`
* [FreedomBox](https://freedombox.org/) - 一个社区项目，旨在开发、设计和推广运行自由软件的个人服务器，用于私人通信和个人通信需求。([Source Code](https://salsa.debian.org/freedombox-team/freedombox)) `AGPL-3.0` `Python/deb`
* [HomeButler](https://homebutler.dev) - 通过 Docker Compose 安装和管理经过筛选的应用目录，映射容器及其暴露的端口，验证备份能否成功恢复，并通过 CLI、JSON、Web 和 MCP 接口报告自上次运行以来的变更。([Source Code](https://github.com/Higangssh/homebutler)) `MIT` `Docker/Go`
* [HomelabOS](https://homelabos.com) - 注重隐私的离线数据中心。只需几条命令即可部署 100 多种服务。([Source Code](https://gitlab.com/NickBusey/HomelabOS)) `MIT` `Docker`
* [HomeServerHQ](https://www.homeserverhq.com/) - 一体化家庭服务器基础设施和安装程序。即使位于 CGNAT 网络之后，也能在不到一小时内搭建好配置完整的邮件服务器、VPN 和公共网站。([Source Code](https://github.com/homeserverhq/hshq)) `GPL-3.0` `Shell`
* [LibreServer](https://libreserver.org/) - 基于 Debian 的家庭服务器配置方案。([Source Code](https://github.com/bashrc2/libreserver)) `AGPL-3.0` `Shell`
* [Mother-of-All-Self-Hosting](https://github.com/mother-of-all-self-hosting/mash-playbook) - 一个 Ansible playbook，帮助你在自己的服务器上以 Docker 容器的形式托管服务。`AGPL-3.0` `Ansible/Docker`
* [NextCloudPi](https://github.com/nextcloud/nextcloudpi) - 预装并预配置了 Nextcloud，提供文本和 Web 管理界面，以及自托管私有数据所需的全部工具。提供适用于 Raspberry Pi、Odroid、Rock64 和 Docker 的安装镜像，以及用于 Armbian/Debian 的 curl 安装程序。`GPL-2.0` `Shell/PHP`
* [Nirvati](https://nirvati.org) - 通过便捷的 Web 界面，只需单击一次即可轻松启动常用应用。([Source Code](https://gitlab.com/nirvati-ug/nirvati/backend)) `AGPL-3.0` `Rust/K8S`
* [OpenMediaVault](https://www.openmediavault.org/) - 基于 Debian Linux 的网络附加存储（NAS）解决方案。包含 SSH、(S)FTP、SMB/CIFS、DAAP 媒体服务器、RSync、BitTorrent 客户端等多种服务。([Source Code](https://github.com/openmediavault/openmediavault)) `GPL-3.0` `PHP`
* [Sandstorm](https://sandstorm.io/) - 个人服务器，可让你轻松、安全地在自己的硬件上运行应用。([Demo](https://demo.sandstorm.io/), [Source Code](https://github.com/sandstorm-org/sandstorm)) `Apache-2.0` `C++/Shell`
* [Self Host Blocks](https://github.com/ibizaman/selfhostblocks) `⚠` - 基于 NixOS 模块的模块化服务器管理方案，注重最佳实践。`AGPL-3.0` `Nix`
* [StartOS](https://start9.com) - 基于浏览器的图形化操作系统（OS），让运行个人服务器像使用个人计算机一样简单。([Source Code](https://github.com/Start9Labs/start-technologies)) `MIT` `Rust`
* [Syncloud](https://syncloud.org/) - 提供应用商店和自动更新功能的操作系统，支持 Nextcloud、Jellyfin、Bitwarden 和 Paperless 等应用，还提供 HTTPS、域名和无需公共 IP 即可使用的远程访问功能。([Source Code](https://github.com/syncloud/platform)) `GPL-3.0` `Go/Shell`
* [Tipi](https://runtipi.io/) - 家庭服务器管理工具。只需一条命令即可完成设置，只需单击一次即可安装你喜欢的家庭服务器应用。([Source Code](https://github.com/runtipi/runtipi)) `GPL-3.0` `Shell`
* [UBOS](https://ubos.net/) - 适用于独立设备（个人服务器和 IoT 设备）的 Linux 发行版。支持通过单条命令安装和管理 Jenkins、Mediawiki、Owncloud、WordPress 等应用，并提供其他功能。`GPL-3.0` `Perl`
* [Websoft9](https://www.websoft9.com) `⚠` - 由 GitOps 驱动的多应用托管平台，适用于云服务器和家庭服务器，支持一键部署 200 多种应用。([Demo](https://www.websoft9.com/demo), [Source Code](https://github.com/websoft9/websoft9), [Clients](https://www.websoft9.com/apps)) `LGPL-3.0` `Shell/Python`
* [WikiSuite](https://wikisuite.org) - 功能最全面、集成度最高的自由企业软件套件。([Source Code](https://wikisuite.org/Source-Code)) `GPL-3.0/LGPL-2.1/Apache-2.0/MPL-2.0/MPL-1.1/MIT/AGPL-3.0` `Shell/Perl/deb`
* [xsrv](https://xsrv.readthedocs.io/) - 在自己的服务器上安装和管理服务及应用。([Source Code](https://github.com/nodiscc/xsrv)) `GPL-3.0` `Ansible/Shell`
* [YunoHost](https://yunohost.org/) - 旨在让所有人都能轻松使用自托管服务的服务器操作系统。([Demo](https://yunohost.org/#/try), [Source Code](https://github.com/YunoHost)) `AGPL-3.0` `Python/Shell`

### <a id="software-development"></a>软件开发

**[`^        back to top        ^`](#awesome-selfhosted)**

[软件开发](https://en.wikipedia.org/wiki/Software_development) 是创建和维护应用程序、框架或其他软件组件的过程，涵盖构思、需求规范、设计、编程、文档编写、测试和 Bug 修复等环节。

**请访问 [软件开发 - API 管理](#software-development---api-management), [软件开发 - 持续集成与持续部署](#software-development---continuous-integration--deployment), [软件开发 - FaaS 与无服务器](#software-development---faas--serverless), [软件开发 - IDE 与工具](#software-development---ide--tools), [软件开发 - 本地化](#software-development---localization), [软件开发 - 低代码](#software-development---low-code), [软件开发 - 项目管理](#software-development---project-management), [软件开发 - 测试](#software-development---testing), [软件开发 - 功能开关](#software-development---feature-toggle)**

### <a id="software-development---api-management"></a>软件开发 - API 管理

**[`^        back to top        ^`](#awesome-selfhosted)**

[API 管理](https://en.wikipedia.org/wiki/API_management) 是创建和发布[应用程序编程接口（API）](https://en.wikipedia.org/wiki/API)、执行其使用策略、控制访问权限、维护订阅者社区、收集和分析使用统计数据，以及报告性能情况的过程。

* [Aastro](https://capricont.github.io/aastro-docs/) - 使用 Go 编写的可扩展 API 网关。([Source Code](https://github.com/capricont/aastro)) `Apache-2.0` `Go/Docker`
* [DreamFactory](https://www.dreamfactory.com/) - 将任意 SQL/NoSQL/结构化数据转换为 RESTful API。([Source Code](https://github.com/dreamfactorysoftware/dreamfactory)) `Apache-2.0` `PHP/Docker/K8S`
* [Fusio](https://www.fusio-project.org/) - 用于构建和管理 REST API 的 API 管理平台。([Demo](https://fusio-project.org/demo), [Source Code](https://github.com/apioo/fusio)) `AGPL-3.0` `PHP/Docker`
* [Graphweaver](https://graphweaver.com/) - 将多个数据源整合为一个 GraphQL API。([Source Code](https://github.com/exogee-technology/graphweaver)) `MIT` `Nodejs`
* [Hasura](https://hasura.io) - 在 Postgres 上快速构建实时 GraphQL API，并提供细粒度的访问控制，还可以在数据库事件发生时触发 Webhook。([Source Code](https://github.com/hasura/graphql-engine)) `Apache-2.0` `Haskell/Docker/K8S`
* [Hoppscotch Community Edition](https://hoppscotch.io) - 快速、美观的 API 请求构建工具。([Source Code](https://github.com/hoppscotch/hoppscotch)) `MIT` `Nodejs/Docker`
* [Kong](https://konghq.com/kong/) - 微服务 API 网关及平台。([Source Code](https://github.com/Kong/kong)) `Apache-2.0` `Lua/Docker/K8S/deb`
* [Lura](https://luraproject.org/) - 高性能 API 网关。([Source Code](https://github.com/luraproject/lura)) `Apache-2.0` `Go`
* [Opik](https://www.comet.com/site/products/opik/) `⚠` - 提供一套可观测性工具，用于评估、测试和发布 LLM 应用，并在开发和生产的整个生命周期中校准语言模型的输出。([Source Code](https://github.com/comet-ml/opik)) `Apache-2.0` `Docker/Python`
* [Para](https://paraio.org) - 灵活、模块化的后端框架/服务器，用于对象持久化、API 开发和身份验证。([Source Code](https://github.com/erudika/para)) `Apache-2.0` `Java/Docker`
* [Svix](https://svix.com) - Webhook 即服务，让 API 提供商能够轻松发送 Webhook。([Source Code](https://github.com/svix/svix-webhooks)) `MIT` `Docker/Rust`
* [Tyk](https://tyk.io) - 快速且可扩展的 API 网关。Tyk 开箱即提供 API 管理平台，包含 API 网关、API 分析、开发者门户和 API 管理控制台。([Source Code](https://github.com/TykTechnologies/tyk)) `MPL-2.0` `Go/Docker/K8S`

### <a id="software-development---continuous-integration--deployment"></a>软件开发 - 持续集成与持续部署

**[`^        back to top        ^`](#awesome-selfhosted)**

[持续集成](https://en.wikipedia.org/wiki/Continuous_integration)和[持续部署](https://en.wikipedia.org/wiki/Continuous_deployment)相关软件和工具。

**请访问 [awesome-sysadmin/持续集成与持续部署](https://github.com/awesome-foss/awesome-sysadmin#continuous-integration--continuous-deployment)**

*Related: [自动化](#automation)*

### <a id="software-development---faas--serverless"></a>软件开发 - FaaS 与无服务器

**[`^        back to top        ^`](#awesome-selfhosted)**

用于管理[无服务器计算](https://en.wikipedia.org/wiki/Serverless_computing)、[函数即服务（FaaS）](https://en.wikipedia.org/wiki/Function_as_a_service)和[平台即服务（PaaS）](https://en.wikipedia.org/wiki/Platform_as_a_service)的软件。

**请访问 [awesome-sysadmin/PaaS](https://github.com/awesome-foss/awesome-sysadmin#paas)**

### <a id="software-development---feature-toggle"></a>软件开发 - 功能开关

**[`^        back to top        ^`](#awesome-selfhosted)**

在软件开发中，[功能开关](https://en.wikipedia.org/wiki/Feature_toggle)可以替代在源代码中维护多个功能分支。

*Related: [软件开发 - IDE 与工具](#software-development---ide--tools)*

* [Featbit](https://www.featbit.co/) - 可自托管的企业级功能标志平台。([Source Code](https://github.com/featbit/featbit)) `MIT` `Docker/K8S`
* [Flagsmith](https://flagsmith.com) - 提供控制面板、API 和 SDK，用于在应用程序中添加功能标志（LaunchDarkly 的替代方案）。([Source Code](https://github.com/flagsmith/flagsmith)) `BSD-3-Clause` `Docker/K8S`
* [Flipt](https://flipt.io) - 支持多种数据后端的功能标志解决方案（LaunchDarkly 的替代方案）。([Source Code](https://github.com/flipt-io/flipt)) `GPL-3.0` `Docker/K8S/Go`
* [GO Feature Flag](https://gofeatureflag.org) - 简单、完整且轻量级的功能标志解决方案（LaunchDarkly 的替代方案）。([Source Code](https://github.com/thomaspoignant/go-feature-flag)) `MIT` `Go`
* [Nona](https://nonaconfig.com) - 远程配置和功能标志服务，提供统一的 REST API、多个环境以及官方 JavaScript 和.NET 客户端（Firebase Remote Config 的替代方案）。([Source Code](https://github.com/Ryware/nona-config)) `Apache-2.0` `Docker`

### <a id="software-development---ide--tools"></a>软件开发 - IDE 与工具

**[`^        back to top        ^`](#awesome-selfhosted)**

[集成开发环境（IDE）](https://en.wikipedia.org/wiki/Integrated_development_environment)是一种软件应用程序，为计算机程序员提供全面的软件开发工具。

*Related: [软件开发 - 低代码](#software-development---low-code)*

* [Atheos](https://www.atheos.io) - 基于 Web 的 IDE 框架，由 Codiad 延续发展而来，体积小巧且系统要求低。([Source Code](https://github.com/Atheos/Atheos)) `MIT` `PHP/Docker`
* [code-server](https://github.com/coder/code-server) - 在浏览器中运行的 VS Code，托管于远程服务器。`MIT` `Nodejs/Docker`
* [Coder](https://coder.com/) - 在自己的基础设施上运行远程开发环境。([Source Code](https://github.com/coder/coder)) `AGPL-3.0` `Go/Docker/K8S/deb`
* [Eclipse Che](https://www.eclipse.org/che/) - 工作空间服务器和云端 IDE。([Source Code](https://github.com/eclipse-che/che)) `EPL-1.0` `Docker/Java`
* [Hopp](https://gethopp.app) - 远程结对编程应用，支持低延迟 4K 屏幕共享、绘图和远程控制，并提供 macOS 和 Windows 客户端（Tuple、Pop 和 Drovio 的替代方案）。([Source Code](https://github.com/gethopp/hopp)) `AGPL-3.0` `Docker`
* [Judge0 CE](https://judge0.com) - 用于编译和运行源代码的 API。([Source Code](https://github.com/judge0/judge0)) `GPL-3.0` `Docker`
* [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/) - 基于 Web 的交互式、可复现计算环境。([Demo](https://mybinder.org/v2/gh/jupyterlab/jupyterlab-demo/try.jupyter.org?urlpath=lab), [Source Code](https://github.com/jupyterlab/jupyterlab/)) `BSD-3-Clause` `Python/Docker`
* [Langfuse](https://langfuse.com) - 用于模型追踪、提示词管理和应用评估的 LLM 工程平台。Langfuse 帮助团队协作调试、分析和迭代 LLM 应用，例如聊天机器人或 AI Agent。([Demo](https://langfuse.com/docs/demo), [Source Code](https://github.com/langfuse/langfuse), [Clients](https://langfuse.com/docs/integrations/overview)) `MIT` `Docker`
* [LiveCodes](https://livecodes.io/docs/features/self-hosting) `⚠` - 功能丰富的客户端代码 Playground，支持 React、Vue、Svelte、Solid、Typescript、Python、Go、Ruby、PHP 以及其他 90 多种语言。([Demo](https://livecodes.io), [Source Code](https://github.com/live-codes/livecodes)) `MIT` `Nodejs`
* [Lowdefy](https://www.lowdefy.com/) - 使用 YAML / JSON，只需几分钟即可构建内部工具、BI 仪表板、管理面板、CRUD 应用和工作流。([Source Code](https://github.com/lowdefy/lowdefy)) `Apache-2.0` `Nodejs/Docker`
* [RapidForge](https://rapidforge.io/) - 用于构建 Webhook、定时任务和页面的轻量级平台。可以使用 Bash 或 Lua 实现业务逻辑。([Source Code](https://github.com/rapidforge-io/rapidforge)) `Apache-2.0` `Go/Nodejs`
* [RStudio Server](https://www.rstudio.com/products/rstudio/#Server) - 基于 Web 浏览器的 R 语言 IDE。([Source Code](https://github.com/rstudio/rstudio)) `AGPL-3.0` `Java/C++`

### <a id="software-development---localization"></a>软件开发 - 本地化

**[`^        back to top        ^`](#awesome-selfhosted)**

[本地化](https://en.wikipedia.org/wiki/Internationalization_and_localization)是指将代码和软件适配为支持其他语言的过程。

* [Accent](https://www.accent.reviews/) - 面向开发者的翻译工具。([Source Code](https://github.com/mirego/accent)) `BSD-3-Clause` `Elixir/Docker`
* [Tolgee](https://tolgee.io) - 面向开发者和译者的 Web 本地化平台，用户可以直接在自己开发的应用中进行翻译。([Source Code](https://github.com/tolgee/tolgee-platform)) `Apache-2.0` `Docker/Java`
* [Traduora](https://traduora.co) - 面向团队的翻译管理平台。([Source Code](https://github.com/ever-co/traduora)) `AGPL-3.0` `Docker/K8S/Nodejs`
* [Weblate](https://weblate.org) - 基于 Web 的翻译工具，与版本控制系统紧密集成。([Source Code](https://github.com/WeblateOrg/weblate)) `GPL-3.0` `Python/Docker/K8S`

### <a id="software-development---low-code"></a>软件开发 - 低代码

**[`^        back to top        ^`](#awesome-selfhosted)**

[低代码](https://en.wikipedia.org/wiki/Low-code_development_platform)开发平台（LCDP）提供一个开发环境，用户可以通过图形用户界面创建应用软件。

*Related: [软件开发 - IDE 与工具](#software-development---ide--tools)*

* [Appsmith](https://www.appsmith.com/) - 构建管理面板、CRUD 应用和工作流。以快 10 倍的速度构建所需的一切。([Source Code](https://github.com/appsmithorg/appsmith)) `Apache-2.0` `Java/Docker/K8S`
* [Appwrite](https://appwrite.io) - 面向 Web、原生应用和移动应用开发者的一站式后端服务器 🚀。([Source Code](https://github.com/appwrite/appwrite)) `BSD-3-Clause` `Docker`
* [Halo](https://www.halo.run) - 功能强大且易于使用的网站构建工具（提供中文文档）。([Demo](https://docs.halo.run/#%E5%9C%A8%E7%BA%BF%E4%BD%93%E9%AA%8C), [Source Code](https://github.com/halo-dev/halo), [Clients](https://github.com/halo-sigs/awesome-halo)) `GPL-3.0` `Java/Docker`
* [Manifest](https://manifest.build) - 完整的后端，只需一个 YAML 文件即可实现。([Demo](https://manifest.new), [Source Code](https://github.com/mnfst/llm-gateway)) `MIT` `Nodejs`
* [PocketBase](https://pocketbase.io/) - 只需一个文件，即可为你的下一个 SaaS 和移动应用提供后端服务。([Source Code](https://ganigeorgiev.com/pocketbase/pocketbase)) `MIT` `Go/Docker`
* [Saltcorn](https://saltcorn.com/) - 面向 Web 和移动应用的无代码数据库应用构建工具。一个平台即可提供用户界面、数据后端、持久化工作流、电子邮件、PDF 生成和 AI 应用功能。([Source Code](https://github.com/saltcorn/saltcorn)) `MIT` `Docker/Nodejs`
* [SQLPage](https://sql-page.com) - 仅使用 SQL 构建动态网站。([Source Code](https://github.com/sqlpage/SQLPage)) `MIT` `Rust/Docker`
* [ToolJet](https://tooljet.io/) - 低代码框架，只需极少的工程投入即可构建和部署内部工具（Retool 和 Mendix 的替代方案）。([Source Code](https://github.com/ToolJet/ToolJet)) `GPL-3.0` `Nodejs/Docker/K8S`
* [TrailBase](https://trailbase.io/) - 开源、亚毫秒级响应、单可执行文件的 Firebase 替代方案，提供类型安全的 REST 和实时 API、内置 JS/TS 运行时、身份验证及管理界面。([Demo](https://demo.trailbase.io), [Source Code](https://github.com/trailbaseio/trailbase)) `OSL-3.0` `Rust/Docker`

### <a id="software-development---project-management"></a>软件开发 - 项目管理

**[`^        back to top        ^`](#awesome-selfhosted)**

用于[软件项目管理](https://en.wikipedia.org/wiki/Software_project_management)的工具和软件。

*Related: [工单系统](#ticketing), [任务管理与待办事项列表](#task-management--to-do-lists)*

* [Cgit](https://git.zx2c4.com/cgit/about/) - 快速、轻量级的 Git 仓库 Web 界面。([源代码](https://git.zx2c4.com/cgit/tree/)) `GPL-2.0` `C`
* [Forgejo](https://forgejo.org) - 轻量级软件开发协作平台，专注于可扩展性、联邦化和隐私保护（Gitea 的分支）。([演示](https://next.forgejo.org), [源代码](https://codeberg.org/forgejo/forgejo/), [客户端](https://codeberg.org/forgejo-contrib/delightful-forgejo)) `MIT` `Docker/Go`
* [Fossil](https://www.fossil-scm.org/index.html/doc/trunk/www/index.wiki) - 集成 Wiki 和缺陷跟踪器的分布式版本控制系统。`BSD-2-Clause-FreeBSD` `C`
* [Gerrit](https://www.gerritcodereview.com/) - 面向基于 Git 的项目的代码审查和项目管理工具。([源代码](https://github.com/GerritCodeReview/gerrit)) `Apache-2.0` `Java/Docker`
* [gitbucket](https://gitbucket.github.io/) - 易于安装、扩展性强且兼容 GitHub API 的 Git 平台（GitHub 的替代方案）。([源代码](https://github.com/gitbucket/gitbucket)) `Apache-2.0` `Scala/Java`
* [Gitea](https://gitea.com) - 一杯茶，一套 Git！简单易用的一站式软件开发服务，涵盖 Git 托管、代码审查、团队协作、软件包仓库和 CI/CD。([演示](https://gitea.com/explore/repos), [源代码](https://github.com/go-gitea/gitea)) `MIT` `Go/Docker/K8S`
* [GitLab](https://about.gitlab.com) - 提供 Git 仓库管理、代码审查、问题跟踪、动态信息流和 Wiki。([演示](https://gitlab.com/), [源代码](https://gitlab.com/gitlab-org/gitlab-foss)) `MIT` `Ruby/deb/Docker/K8S`
* [Gogs](https://gogs.io/) - 使用 Go 编写的简单易用的 Git 服务。([源代码](https://github.com/gogs/gogs)) `MIT` `Go`
* [Huly](https://huly.io) - 一站式项目管理平台（Linear、Jira 和 Slack 的替代方案）。([演示](https://app.huly.io), [源代码](https://github.com/hcengineering/platform)) `EPL-2.0` `Docker/K8S/Nodejs`
* [Ideon](https://www.theideon.com) - 基于无限画布构建的项目工作空间；支持将 GitHub、GitLab、Gitea 和 Forgejo 仓库与笔记、链接和任务整合在一起，并提供实时协作功能。([源代码](https://github.com/3xpyth0n/ideon)) `AGPL-3.0` `Docker`
* [Kaneo](https://kaneo.app/) - 专注于简洁性和效率的项目管理平台。([演示](https://demo.kaneo.app/), [源代码](https://github.com/usekaneo/kaneo)) `MIT` `K8S/Docker`
* [Leantime](https://leantime.io) - 面向小型团队和初创公司的精益项目管理系统，帮助团队管理从构思到交付的整个项目流程。([源代码](https://github.com/leantime/leantime)) `AGPL-3.0` `PHP/Docker`
* [Mindwendel](https://www.mindwendel.com/) - 在团队内部开展头脑风暴，并为创意和想法投票。([演示](https://www.mindwendel.com), [源代码](https://github.com/b310-digital/mindwendel)) `AGPL-3.0` `Docker/Elixir`
* [minimal-git-server](https://github.com/mcarbonne/minimal-git-server) - 轻量级 Git 服务器，提供基础 CLI 用于管理仓库，支持多个账户，并可在容器中运行。`MIT` `Docker`
* [Octobox](https://octobox.io/) `⚠` - 重新掌控你的 GitHub 通知。([源代码](https://github.com/octobox/octobox)) `AGPL-3.0` `Ruby/Docker`
* [OneDev](https://onedev.io/) - 一站式 DevOps 平台，集成 Git 管理、问题跟踪和 CI/CD。简单而强大。([源代码](https://github.com/theonedev/onedev)) `MIT` `Java/Docker/K8S`
* [OpenProject](https://www.openproject.org) - 管理项目、任务和目标。通过工作包开展协作，并将其关联到 GitHub 上的 Pull Request。([源代码](https://github.com/opf/openproject)) `GPL-3.0` `Ruby/deb/Docker`
* [Paca](https://paca-ai.org) - AI 原生项目管理平台，AI 代理和人类可作为 Scrum 团队成员，在同一个看板和冲刺中协同工作。支持通过配置文件和 WASM 插件进行配置（Jira、Trello 和 ClickUp 的替代方案）。([源代码](https://github.com/Paca-AI/paca)) `Apache-2.0` `Docker/K8S`
* [Pagure](https://pagure.io/pagure) - 轻量、强大且灵活的 Git 中心化协作平台，提供支持联邦化和去中心化开发的基础功能。([演示](https://pagure.io/)) `GPL-2.0` `Docker/Python/deb`
* [Phorge](https://we.phorge.it/) - 由社区驱动的平台，用于软件开发项目的协作、管理、组织和审查。([源代码](https://we.phorge.it/source/phorge/)) `Apache-2.0` `PHP`
* [Plane](https://plane.so) - 以尽可能简单的方式跟踪问题、史诗任务和产品路线图（JIRA、Linear 和 Height 的替代方案）。([演示](https://app.plane.so), [源代码](https://github.com/makeplane/plane)) `AGPL-3.0` `Docker`
* [ProjeQtOr](https://www.projeqtor.org/) - 功能全面、成熟的多用户项目管理系统，覆盖项目各个阶段，并提供丰富的功能。([演示](https://demo.projeqtor.org/), [源代码](https://sourceforge.net/p/projectorria/code/HEAD/tree/branches/)) `AGPL-3.0` `PHP`
* [Redmine](https://www.redmine.org/) - 灵活的项目管理 Web 应用程序。([源代码](https://svn.redmine.org/redmine/)) `GPL-2.0` `Ruby`
* [Review Board](https://www.reviewboard.org/) - 可扩展且易于使用的代码审查工具，适用于各种规模的项目和企业。([演示](https://demo.reviewboard.org/), [源代码](https://github.com/reviewboard/reviewboard)) `MIT` `Python/Docker`
* [RhodeCode](https://rhodecode.com/) - 统一并简化 Git、Subversion 和 Mercurial 仓库的管理。([源代码](https://code.rhodecode.com/)) `AGPL-3.0` `Python`
* [Rukovoditel](https://www.rukovoditel.net/) - 可配置的 Web 项目管理应用程序。([源代码](https://www.rukovoditel.net/download.php)) `GPL-2.0` `PHP`
* [SCM Manager](https://www.scm-manager.org/) - 通过 HTTP 共享和管理 Git、Mercurial 和 Subversion 仓库的最简单方式。([源代码](https://github.com/scm-manager/scm-manager)) `BSD-3-Clause` `Java/deb/Docker/K8S`
* [Smederee](https://smeder.ee) - 一个轻量级平台，致力于借助 Darcs 版本控制系统的能力，帮助人们协作构建优秀的软件。([源代码](https://smeder.ee/~jan0sch/smederee)) `AGPL-3.0` `Scala`
* [Sourcehut](https://sourcehut.org/) - 完整的 Web Git 界面，无需使用 JavaScript。([演示](https://sr.ht/), [源代码](https://git.sr.ht/~sircmpwn/git.sr.ht/tree)) `GPL-2.0` `Go`
* [Taiga](https://www.taiga.io/) - 基于看板（Kanban）和 Scrum 方法的敏捷项目管理工具。([源代码](https://github.com/kaleidos-ventures)) `MPL-2.0` `Docker/Python/Nodejs`
* [Titra](https://titra.io/) - 面向自由职业者和小型团队的时间跟踪解决方案。([源代码](https://github.com/titraio/titra)) `GPL-3.0` `Javascript/Docker`
* [Trac](https://trac.edgewall.org/) - 面向软件开发项目的增强型 Wiki 和问题跟踪系统。`BSD-3-Clause` `Python/deb`
* [Traq](https://traq.io/) - 使用 PHP 编写的项目管理和问题跟踪系统。([源代码](https://github.com/nirix/traq)) `GPL-3.0` `PHP/Nodejs`
* [Tuleap](https://www.tuleap.org/) - 用于软件项目规划、跟踪、编码和协作的自由软件套件。([源代码](https://tuleap.net/plugins/git/tuleap/tuleap/stable?p=tuleap%2Fstable.git\&a=tree)) `GPL-2.0` `PHP`
* [ZenTao](https://www.zentao.pm/) - 敏捷（Scrum）项目管理系统/工具。([源代码](https://github.com/easysoft/zentaopms)) `AGPL-3.0` `PHP`

### <a id="software-development---testing"></a>软件开发 - 测试

**[`^        back to top        ^`](#awesome-selfhosted)**

用于[软件测试](https://en.wikipedia.org/wiki/Software_testing)的工具和软件。

* [Bencher](https://bencher.dev/) - 一套持续基准测试工具，旨在检测 CI 中的性能回退。([源代码](https://github.com/bencherdev/bencher)) `MIT/Apache-2.0` `Rust`
* [Request Inbox](https://request-inbox.com/) - 收集并检查 HTTP 请求，用于测试和调试。支持创建和管理收件箱、捕获详细的请求数据以及配置自定义响应。([演示](https://request-inbox.com/), [源代码](https://github.com/jesusnoseq/request-inbox)) `Apache-2.0` `Docker`
* [WebHook Tester](https://github.com/tarampampam/webhook-tester) - 功能强大的 WebHook 测试工具及更多功能。`MIT` `Docker/Go/deb/K8S`

### <a id="static-site-generators"></a>静态站点生成器

**[`^        back to top        ^`](#awesome-selfhosted)**

[静态站点生成器](https://en.wikipedia.org/wiki/Web_template_system#Static_site_generators) 根据原始数据、纯文本文件和一组模板生成完整的静态 HTML 网站。

**请访问 [staticsitegenerators.bevry.me](https://staticsitegenerators.bevry.me), [staticgen.com](https://www.staticgen.com)**

*Related: [博客平台](#blogging-platforms), [照片图库](#photo-galleries), [内容管理系统 (CMS)](#content-management-systems-cms)*

### <a id="task-management--to-do-lists"></a>任务管理与待办事项列表

**[`^        back to top        ^`](#awesome-selfhosted)**

[任务管理](https://en.wikipedia.org/wiki/Task_management#Task_management_software) 软件。

*Related: [软件开发 - 项目管理](#software-development---project-management), [工单系统](#ticketing)*

* [4ga Boards](https://4gaboards.com) - 简单易用的实时看板管理工具，帮助直观地跟踪任务。提供优雅的深色模式、可折叠的待办事项列表和多任务处理工具，全面提升团队工作效率。([演示](https://demo.4gaboards.com), [源代码](https://github.com/RARgames/4gaBoards)) `MIT` `Nodejs/Docker/K8S`
* [AppFlowy](https://appflowy.io/) - 为不同项目创建详细的待办事项列表，并跟踪每项任务的状态（Notion 的替代方案）。([源代码](https://github.com/AppFlowy-IO/appflowy)) `AGPL-3.0` `Rust/Dart/Docker`
* [dayGLANCE](https://dayglance.app) - 日程规划工具，支持拖放式时间分块、收件箱、重复任务、习惯、日常安排、目标、项目和番茄专注模式，还支持通过 iCal 和 CalDAV 同步日历。数据保留在浏览器中，也可选择通过 WebDAV 或 GLANCEvault 同步。([源代码](https://github.com/krelltunez/dayGLANCE), [客户端](https://github.com/glance-apps/glance-vault)) `MIT` `Javascript/Docker`
* [Donetick](https://donetick.com) - 面向个人和家庭的任务及家务管理工具，支持高级日程安排、灵活的任务分配和群组共享，并提供详细的历史记录、通过 API 实现自动化，以及简洁现代的设计。([演示](https://app.donetick.com/), [源代码](https://github.com/donetick/donetick)) `AGPL-3.0` `Go/Docker`
* [HamsterBase Tasks](https://tasks.hamsterbase.com) - 帮助整理想法、创造优秀成果的工具。规划、组织、构建并交付。([演示](https://tasks-app.hamsterbase.com), [源代码](https://github.com/hamsterbase/tasks)) `AGPL-3.0` `Docker`
* [Kan](https://kan.bn/) - 灵活的看板应用，帮助你组织工作、跟踪进度并交付成果（Trello 的替代方案）。([源代码](https://github.com/kanbn/kan)) `AGPL-3.0` `Docker`
* [Kanboard](https://kanboard.org/) - 简单直观的可视化任务看板。([源代码](https://github.com/kanboard/kanboard)) `MIT` `PHP`
* [Kept Notes](https://keepitkept.xyz) - 笔记应用，支持文本笔记、检查清单、图片、绘图、链接和附件，并可通过标签和颜色进行分类，还提供提醒功能（Google Keep 的替代方案）。([源代码](https://github.com/ericerkz/kept)) `AGPL-3.0/MIT` `Nodejs/Docker`
* [Listaway](https://github.com/jeffrpowell/listaway/) - 列表管理应用，可创建列表并公开分享其中的条目。支持身份验证、管理工具、条目备注和优先级设置，还可选择生成带随机 URL 的公开只读链接（Amazon Lists 的替代方案）。([源代码](https://github.com/jeffrpowell/listaway)) `MIT` `Docker`
* [myTinyTodo](https://www.mytinytodo.net/) - 采用 AJAX 风格管理待办事项列表的简易工具。使用 PHP、jQuery、SQLite/MySQL 开发，符合 GTD 方法论。([演示](https://www.mytinytodo.net/demo/), [源代码](https://github.com/maxpozdeev/mytinytodo/)) `GPL-2.0` `PHP`
* [Nullboard](https://github.com/apankrat/nullboard) - 单页面极简看板，布局紧凑、易于阅读且操作快捷。([演示](https://nullboard.io/preview)) `BSD-2-Clause` `Javascript`
* [OpenHabitTracker](https://openhabittracker.net) - 跟踪习惯、任务和笔记，并提供时间跟踪、日历视图和完成情况统计。([演示](https://pwa.openhabittracker.net), [源代码](https://github.com/Jinjinov/OpenHabitTracker)) `GPL-3.0` `Docker`
* [Our Shopping List](https://codeberg.org/nanawel/our-shopping-list) - 简单的共享列表应用，支持购物清单以及其他需要多人协作使用的小型待办事项列表。([演示](https://osl.lanterne-rouge.info/)) `AGPL-3.0` `Docker`
* [Super Productivity](https://super-productivity.com) - 功能强大的待办事项应用，集成了时间分块和时间跟踪功能。支持与 Jira、GitHub、GitLab、Redmine 和 OpenProject 集成。([源代码](https://github.com/super-productivity/super-productivity)) `MIT` `Docker`
* [Task Keeper](https://github.com/nymanjens/piga) - 面向高级用户的列表编辑器，由服务器提供支持。`Apache-2.0` `Scala`
* [Tasks.md](https://github.com/BaldissaraMatheus/Tasks.md) - 基于文件的任务管理看板，支持 Markdown 语法。`MIT` `Docker`
* [Taskwarrior](https://taskwarrior.org/) - 用于管理待办事项列表的命令行工具。灵活、快速、高效且不会干扰用户。完成任务后便会退出，不会妨碍你的工作。([源代码](https://taskwarrior.org/download/#git)) `MIT` `C++`
* [Tellor](https://tellor.cc/) - 极简的单用户看板待办应用。界面简洁、精简且紧凑。支持从 Trello 导入看板。([演示](https://tellor.cc/demo/?b=18486f63be6bb5f2), [源代码](https://github.com/Voldrix/Tellor)) `MIT` `PHP`
* [Tracks](https://www.getontracks.org/) - 基于 Web 的应用，帮助你实践 David Allen 提出的 Getting Things Done™（GTD）方法论。([源代码](https://github.com/TracksApp/tracks)) `GPL-2.0` `Ruby`
* [tududi](https://tududi.com/) - 任务管理工具，支持层级结构、智能重复任务以及与 Telegram 的无缝集成。([源代码](https://github.com/chrisvel/tududi)) `MIT` `Docker`
* [Vikunja](https://vikunja.io/) - 帮助你规划和管理生活的待办事项应用。([演示](https://try.vikunja.io/login), [源代码](https://github.com/go-vikunja/vikunja)) `AGPL-3.0/GPL-3.0` `Go`
* [Wekan](https://wekan.github.io/) - 类似 Trello 的看板工具。([源代码](https://github.com/wekan/wekan)) `MIT` `Nodejs`
* [Will Be Done](https://will-be-done.app/) - 以离线优先为设计理念的任务管理器，支持每周计划、项目看板、实时同步、Vim 快捷键、桌面端快速添加，以及从主流任务管理器导入数据（TickTick、Todoist 的替代方案）。([演示](https://demo.will-be-done.app/), [源代码](https://github.com/will-be-done/will-be-done)) `AGPL-3.0` `Docker/Nodejs`

### <a id="ticketing"></a>工单系统

**[`^        back to top        ^`](#awesome-selfhosted)**

[帮助台](https://en.wikipedia.org/wiki/Help_desk_software)、[Bug](https://en.wikipedia.org/wiki/Bug_tracking_system) 和 [Issue](https://en.wikipedia.org/wiki/Issue_tracking_system) 跟踪软件，用于跟踪用户请求、软件缺陷和缺失功能。

*Related: [任务管理与待办事项列表](#task-management--to-do-lists), [软件开发 - 项目管理](#software-development---project-management)*

* [BugPin](https://bugpin.io) - 面向 Web 应用的可视化 Bug 报告与工单管理工具。([Source Code](https://github.com/aranticlabs/bugpin)) `AGPL-3.0/MIT` `Docker`
* [Bugzilla](https://www.bugzilla.org/) - 通用 Bug 跟踪与测试工具，最初由 Mozilla 项目开发并使用。([Source Code](https://github.com/bugzilla/bugzilla)) `MPL-2.0` `Perl`
* [Frappe Helpdesk](https://frappe.io/helpdesk) - 帮助台软件，可简化公司的客户支持流程，提供便捷的安装配置、简洁的用户界面和自动化工具，帮助高效解决客户问题。([Source Code](https://github.com/frappe/helpdesk)) `AGPL-3.0` `Docker`
* [FreeScout](https://freescout.net/) - 基于电子邮件的客户支持应用、帮助台和共享邮箱（Zendesk 和 Help Scout 的替代方案）。([Demo](https://demo.freescout.net/login), [Source Code](https://github.com/freescout-help-desk/freescout)) `AGPL-3.0` `PHP/Docker`
* [GlitchTip](https://glitchtip.com) - 错误跟踪应用，用于收集应用报告的错误。([Source Code](https://gitlab.com/glitchtip/glitchtip)) `MIT` `Python/Docker/K8S`
* [ITFlow](https://itflow.org) - 面向 MSP（托管服务提供商）的客户 IT 文档管理、工单管理、开票和会计工具。([Demo](https://demo.itflow.org), [Source Code](https://github.com/itflow-org/itflow)) `GPL-3.0` `PHP`
* [Libredesk](https://libredesk.io/) - 现代化的全渠道客户支持平台。通过单个二进制文件提供在线聊天、电子邮件等功能。([Demo](https://demo.libredesk.io), [Source Code](https://github.com/abhinavxd/libredesk)) `AGPL-3.0` `Docker/Go/Nodejs`
* [MantisBT](https://www.mantisbt.org/) - Bug 跟踪工具，尤其适合软件开发。([Demo](https://www.mantisbt.org/bugs/my_view_page.php), [Source Code](https://github.com/mantisbt/mantisbt)) `GPL-2.0` `PHP`
* [OTOBO](https://otobo.io/en/) - 灵活的 Web 工单系统，适用于客户服务、帮助台和 IT 服务管理。([Demo](https://otobo.io/en/service-management-plattform/otobo-demo/), [Source Code](https://github.com/RotherOSS/otobo)) `GPL-3.0` `Perl/Docker`
* [Request Tracker](https://www.bestpractical.com/rt/) - 企业级问题跟踪系统。([Source Code](https://github.com/bestpractical/rt)) `GPL-2.0` `Perl`
* [Roundup Issue Tracker](https://www.roundup-tracker.org/) - 简单易用、易于安装的问题跟踪系统，支持命令行、Web、REST、XML-RPC 和电子邮件接口。设计时充分考虑了灵活性，不只是又一个 Bug 跟踪工具。([Source Code](https://www.roundup-tracker.org/code.html)) `MIT/ZPL-2.0` `Python/Docker`
* [Rustrak](https://rustrak.github.io/rustrak/) - 兼容 Sentry SDK 的错误跟踪服务器，使用 SQLite 存储，空闲时内存占用仅为 32 MB。([Source Code](https://github.com/rustrak/rustrak)) `GPL-3.0` `Rust/Docker`
* [Zammad](https://zammad.org/) - 易于使用且功能强大的客户支持与工单管理系统。([Source Code](https://github.com/zammad/zammad)) `AGPL-3.0` `Ruby/deb`

### <a id="time-tracking"></a>时间跟踪

**[`^        back to top        ^`](#awesome-selfhosted)**

[时间跟踪软件](https://en.wikipedia.org/wiki/Time-tracking_software) 是一类计算机软件，允许用户记录在任务或项目上花费的时间。

* [ActivityWatch](https://activitywatch.net) - 自动跟踪你在各种设备上的时间使用情况。([Source Code](https://github.com/ActivityWatch/activitywatch)) `MPL-2.0` `Python`
* [Beaver Habit Tracker](https://github.com/daya0576/beaverhabits) - 习惯跟踪应用，帮助你珍藏短暂人生中的宝贵时光。([Demo](https://beaverhabits.com/demo)) `BSD-3-Clause` `Docker`
* [Ever Gauzy](https://gauzy.co) - 面向协作经济、按需经济和共享经济的开放式业务管理平台（ERP/CRM/HRM/ATS/PM）。([Demo](https://demo.gauzy.co), [Source Code](https://github.com/ever-co/gauzy)) `AGPL-3.0` `Docker/Nodejs`
* [Kimai](https://www.kimai.org/) - 跟踪工作时间，并可按需生成活动摘要。([Demo](https://www.kimai.org/demo/), [Source Code](https://github.com/kimai/kimai)) `AGPL-3.0` `PHP`
* [solidtime](https://www.solidtime.io) - 面向自由职业者和代理机构的现代化时间跟踪应用。([Source Code](https://github.com/solidtime-io/solidtime)) `AGPL-3.0` `Docker`
* [TimeTagger](https://timetagger.app) - 基于交互式时间轴和强大报表功能的时间跟踪工具。([Demo](https://timetagger.app/app/demo), [Source Code](https://github.com/almarklein/timetagger)) `GPL-3.0` `Python`
* [TimeTracker](https://timetracker.drytrix.com/) - 跨项目和客户跟踪时间，支持计时器、看板任务、CRM、费用跟踪、多币种开票（PDF、Peppol/ZugFerd 电子发票）、报表、OIDC/SSO 和 REST API。([Source Code](https://github.com/drytrix/TimeTracker)) `GPL-3.0` `Docker`
* [Traggo](https://traggo.net/) - 基于标签的时间跟踪工具。Traggo 不使用任务，而是通过标签记录时间段。([Source Code](https://github.com/traggo/server)) `GPL-3.0` `Docker/Go`
* [Wakapi](https://wakapi.dev/) - 用于跟踪编码统计数据的工具，兼容 WakaTime。([Source Code](https://github.com/muety/wakapi)) `GPL-3.0` `Go/Docker`
* [Ziit](https://ziit.app) - 功能全面的代码时间跟踪工具（WakaTime 的替代方案）。([Source Code](https://github.com/0pandadev/ziit)) `AGPL-3.0` `Docker`

### <a id="travel-organization"></a>旅行规划

**[`^        back to top        ^`](#awesome-selfhosted)**

旅行规划软件用于记录预订信息、查看行程安排、规划活动和跟踪开支。

*Related: [预订与日程安排](#booking-and-scheduling), [地图与全球定位系统（GPS）](#maps-and-global-positioning-system-gps)*

* [Surmai](https://surmai.app/) - 支持协作的个人及家庭旅行规划工具。([Demo](https://demo.surmai.app), [Source Code](https://github.com/rohitkumbhar/surmai)) `MIT` `Docker`
* [TREK](https://github.com/liketrek/TREK) - 协作式旅行规划工具，支持交互式地图、每日行程、预算、行李清单、预订、旅行日志和 PWA。([Demo](https://demo.liketrek.com/)) `AGPL-3.0` `Docker/K8S`

### <a id="url-shorteners"></a>URL 缩短工具

**[`^        back to top        ^`](#awesome-selfhosted)**

[URL 缩短](https://en.wikipedia.org/wiki/URL_shortening) 是将 [URL](https://en.wikipedia.org/wiki/Uniform_Resource_Locator) 缩短，使其长度大幅减少，同时仍能指向目标页面的操作。在自行托管此类服务之前，请先了解 URL 缩短工具的[缺点](https://en.wikipedia.org/wiki/URL_shortening#Disadvantages)。

* * [bit](https://github.com/sjdonado/bit) - 快速、轻量、资源占用低的编译型 URL 缩短服务。`MIT` `Docker/Crystal`
* * [Chhoto URL](https://chhoto.link) - 简单、极速、无冗余功能的 URL 缩短服务（fork 自 simply-shorten）。([演示](https://github.com/SinTan1729/chhoto-url?tab=readme-ov-file#demo), [源代码](https://github.com/SinTan1729/chhoto-url), [客户端](https://github.com/SinTan1729/chhoto-url/blob/main/TOOLS.md)) `MIT` `Rust/Docker`
* * [clink](https://git.crueter.xyz/crueter/clink) - 使用纯 C 编写的极简链接缩短服务，注重缩小可执行文件体积、可移植性和配置便捷性。([演示](https://short.crueter.xyz)) `AGPL-3.0` `C`
* * [Flink](https://gitlab.com/rtraceio/web/flink) - 创建 QR Code、为网站生成可嵌入的链接预览，并抓取和提取元数据。([演示](https://flink.is)) `MIT` `Docker`
* * [Kutt](https://kutt.to) - 现代化 URL 缩短服务，支持自定义域名和自定义 URL。([演示](https://kutt.to), [源代码](https://github.com/thedevs-network/kutt)) `MIT` `Nodejs/Docker`
* * [rs-short](https://git.42l.fr/42l/rs-short) - 使用 Rust 编写的轻量级链接缩短服务，支持缓存、垃圾邮件机器人防护和钓鱼检测等功能。([演示](https://s.42l.fr/)) `MPL-2.0` `Rust`
* * [Shlink](https://shlink.io) - 提供 REST API 和命令行界面的 URL 缩短服务。包含官方渐进式 Web 应用和 Docker 镜像。([源代码](https://github.com/shlinkio/shlink), [客户端](https://shlink.io/apps)) `MIT` `PHP/Docker`
* * [Simple-URL-Shortener](https://github.com/azlux/Simple-URL-Shortener) - 遵循 KISS 原则的 URL 缩短服务，支持公开或私有模式（需要账户）。设计简约、轻量，无依赖项。([演示](https://u.azlux.fr)) `MIT` `PHP`
* * [YOURLS](https://yourls.org/) - 一组 PHP 脚本，可用于搭建自己的 URL 缩短服务。功能包括密码保护、URL 自定义、书签工具、统计信息、API、插件和 JSONP。([源代码](https://github.com/YOURLS/YOURLS)) `MIT` `PHP`

### <a id="video-surveillance"></a>视频监控

**[`^        back to top        ^`](#awesome-selfhosted)**

视频监控（也称为[闭路电视（CCTV）](https://en.wikipedia.org/wiki/Closed-circuit_television)）是指在需要额外安全保障或持续监控的区域使用摄像机进行监视。

*Related: [媒体流 - 视频流](#media-streaming---video-streaming)*

* * [Bluecherry](https://github.com/bluecherrydvr/bluecherry-apps) - 支持 IP 摄像机和模拟摄像机的闭路电视（CCTV）软件。`GPL-2.0` `PHP`
* * [Frigate](https://frigate.video/) - 使用本地处理的 AI 监控安防摄像机。([源代码](https://github.com/blakeblackshear/frigate)) `MIT` `Docker/Python/Nodejs`
* * [motionEye](https://github.com/motioneye-project/motioneye) - Motion 软件的 Web 界面。Motion 是一款支持运动检测的视频监控程序。`GPL-3.0` `Python/Docker`
* * [Secluso](https://secluso.com) - 面向 Raspberry Pi 的私有 DIY 家庭安防摄像机系统，支持端到端加密的远程访问，并提供移动应用，可用于实时视频查看、接收警报和回放录像。([源代码](https://github.com/secluso/core)) `GPL-3.0` `Rust`
* * [SentryShot](https://codeberg.org/SentryShot/sentryshot) - 视频监控管理系统。`GPL-2.0` `Docker/Rust`
* * [Strix](https://github.com/eduard256/Strix) - 自动发现 IP 摄像机可用的流 URL，并生成可直接使用的 Frigate 和 go2rtc 配置。`MIT` `Go/Docker`
* * [Viseron](https://viseron.netlify.app/) - 仅在本地运行的 NVR 和 AI 计算机视觉软件。支持物体检测、运动检测、人脸识别等功能，可帮助你监控家庭、办公室或任何需要监控的场所。([源代码](https://github.com/roflcoopter/viseron)) `MIT` `Docker`
* * [Zoneminder](https://www.zoneminder.com/) - 支持 IP、USB 和模拟摄像机的闭路电视（CCTV）软件。([源代码](https://github.com/ZoneMinder/ZoneMinder)) `GPL-2.0` `PHP/deb`

### <a id="vpn"></a>VPN

**[`^        back to top        ^`](#awesome-selfhosted)**

[虚拟专用网络（VPN）](https://en.wikipedia.org/wiki/Virtual_private_network)通过公共网络扩展私有网络，使用户能够通过共享网络或公共网络收发数据，就像其计算设备直接连接到私有网络一样。

**请访问 [awesome-sysadmin/VPN](https://github.com/awesome-foss/awesome-sysadmin#vpn)**

*另请参阅： [Awesome-Tunneling](https://github.com/anderspitman/awesome-tunneling)*

### <a id="web-servers"></a>Web 服务器

**[`^        back to top        ^`](#awesome-selfhosted)**

Web 服务器和反向代理。 [Web 服务器](https://en.wikipedia.org/wiki/Web_server)是一种软件及其底层硬件，可通过 [HTTP](https://en.wikipedia.org/wiki/Hypertext_Transfer_Protocol)（用于分发 Web 内容的网络协议）或其安全版本 [HTTPS](https://en.wikipedia.org/wiki/HTTPS) 接收请求。[反向代理](https://en.wikipedia.org/wiki/Reverse_proxy)是一种代理服务器，对客户端而言看起来像普通的 Web 服务器，但实际上仅充当中间层，将请求转发到一个或多个普通 Web 服务器。

*Related: [代理](#proxy)*

* [Algernon](https://algernon.roboticoverlords.org/) - 轻量、独立运行的纯 Go Web 服务器，支持 Lua、Markdown、HTTP/2、QUIC、Redis 和 PostgreSQL。 ([Source Code](https://github.com/xyproto/algernon)) `BSD-3-Clause` `Go/Docker`
* [Apache HTTP Server](https://httpd.apache.org/) - 安全、高效且可扩展的服务器，提供符合当前 HTTP 标准的 HTTP 服务。 ([Source Code](https://svn.apache.org/repos/asf/httpd/httpd/trunk/)) `Apache-2.0` `C/deb/Docker`
* [BunkerWeb](https://www.bunkerweb.io) - 新一代 Web 应用防火墙（WAF），用于保护 Web 服务。 ([Demo](https://demo.bunkerweb.io), [Source Code](https://github.com/bunkerity/bunkerweb), [Clients](https://docs.bunkerweb.io/latest/plugins/)) `AGPL-3.0` `deb/Docker/K8S/Python`
* [Caddy](https://caddyserver.com/) - 功能强大、适用于企业环境的 Web 服务器，支持自动配置 HTTPS。 ([Source Code](https://github.com/caddyserver/caddy)) `Apache-2.0` `Go/deb/Docker`
* [Ferron](https://ferron.sh/) - 使用 Rust 编写的高速、内存安全型 Web 服务器。 ([Source Code](https://github.com/ferronweb/ferron)) `MIT` `Rust/Docker/deb`
* [go-doxy](https://github.com/yusing/godoxy) - 轻量、简单且高性能的反向代理，提供 WebUI 和 Docker 集成，并可根据流量自动启动或关闭容器。 `MIT` `Docker/Go`
* [HAProxy](https://www.haproxy.org/) - 高速且可靠的反向代理，为基于 TCP 和 HTTP 的应用提供高可用性、负载均衡和代理服务。 ([Source Code](https://git.haproxy.org/?p=haproxy.git;a=tree)) `GPL-2.0` `C/deb/Docker`
* [Lighttpd](https://www.lighttpd.net/) - 安全、高速、符合标准且高度灵活的 Web 服务器，针对高性能环境进行了优化。 ([Source Code](https://git.lighttpd.net/lighttpd/lighttpd1.4)) `BSD-3-Clause` `C/deb/Docker`
* [Nginx Proxy Manager](https://nginxproxymanager.com/) - 用于管理 Nginx 代理主机的 Docker 容器，提供简单而强大的操作界面。 ([Source Code](https://github.com/NginxProxyManager/nginx-proxy-manager)) `MIT` `Docker`
* [NGINX](https://nginx.org/en/) - HTTP 和反向代理服务器、邮件代理服务器，以及通用 TCP/UDP 代理服务器。 ([Source Code](https://github.com/nginx/nginx)) `BSD-2-Clause` `C/deb/Docker`
* [Pangolin](https://digpangolin.com/) - 支持身份感知的隧道式反向代理，提供仪表板 UI、访问控制和基于 WireGuard 的隧道（Cloudflare Tunnel、Tailscale 的替代方案）。 ([Source Code](https://github.com/fosrl/pangolin)) `AGPL-3.0` `Docker`
* [Pomerium](https://www.pomerium.io) - 支持身份感知的反向代理，是现已弃用的 oauth\_proxy 的后继项目。它会在将请求代理到后端之前插入 OAuth 身份验证步骤，让你能够安全地将自己的网站公开到互联网。 ([Source Code](https://github.com/pomerium/pomerium)) `Apache-2.0` `Go/Docker`
* [SafeLine](https://waf.chaitin.com/) - Web 应用防火墙 / 反向代理，用于保护 Web 应用免受攻击和漏洞利用。 ([Demo](https://demo.waf.chaitin.com/), [Source Code](https://github.com/chaitin/SafeLine)) `GPL-3.0` `Docker`
* [Static Web Server](https://static-web-server.net/) - 跨平台、高性能、异步的静态文件 Web 服务器。 ([Source Code](https://github.com/static-web-server/static-web-server)) `Apache-2.0/MIT` `Rust/Docker`
* [SWAG (Secure Web Application Gateway)](https://github.com/linuxserver/docker-swag) - 支持 PHP 的 Nginx Web 服务器和反向代理，内置 Certbot (Let's Encrypt) 客户端，并集成 fail2ban。 `GPL-3.0` `Docker`
* [Traefik](https://traefik.io/) - HTTP 反向代理和负载均衡器，让微服务部署更加简单。 ([Source Code](https://github.com/traefik/traefik)) `MIT` `Go/Docker`
* [UUSEC WAF](https://waf.uusec.com/) - 行业领先的高性能 Web 应用防火墙和 API 安全网关，采用 AI 和语义技术（nginx 的分支项目）。 ([Source Code](https://github.com/Safe3/uusec-waf)) `GPL-3.0` `C/Lua/Docker`
* [Vinyl Cache](https://vinyl-cache.org/) - Web 应用加速器 / 缓存型 HTTP 反向代理（前身为 Varnish）。 ([Source Code](https://code.vinyl-cache.org/vinyl-cache/vinyl-cache)) `BSD-2-Clause` `Go/deb/Docker`
* [Zoraxy](https://zoraxy.aroz.org/) - 通用 HTTP 反向代理和转发工具。 ([Source Code](https://github.com/tobychui/zoraxy)) `AGPL-3.0` `Go/Docker`

### <a id="wikis"></a>Wiki

**[`^        back to top        ^`](#awesome-selfhosted)**

[Wiki](https://en.wikipedia.org/wiki/Wiki) 是一种由其受众直接通过 Web 浏览器协作编辑和管理的出版物。

*Related: [笔记与编辑器](#note-taking--editors), [静态站点生成器](#static-site-generators), [知识管理工具](#knowledge-management-tools)*

*另请参阅： [Wikimatrix](https://www.wikimatrix.org/), [Wiki 软件列表 - Wikipedia](https://en.wikipedia.org/wiki/List_of_wiki_software), [Wiki 软件对比 - Wikipedia](https://en.wikipedia.org/wiki/Comparison_of_wiki_software)*

* [AmuseWiki](https://amusewiki.org/) - AmuseWiki 基于 Emacs Muse 标记语言构建，与原始实现基本兼容。它既可以作为只读网站、经过审核的 Wiki，也可以作为完全开放的 Wiki，甚至可以用作私有网站。([源代码](https://github.com/melmothx/amusewiki)) `GPL-1.0` `Perl/Docker`
* [BookStack](https://www.bookstackapp.com/) - 用于组织和存储信息，以类似书籍的形式组织文档。([演示](https://www.bookstackapp.com/#demo), [源代码](https://codeberg.org/bookstack/bookstack)) `MIT` `PHP/Docker`
* [django-wiki](https://github.com/django-wiki/django-wiki) - 功能丰富的 Wiki 系统，易于集成，并提供出色的用户界面。以优雅的方式管理知识：使用 django models。([演示](https://demo.django-wiki.org/)) `GPL-3.0` `Python`
* [docmost Community Edition](https://docmost.com/) - 协作式 Wiki 和文档管理软件（Confluence、Notion 的替代方案）。([源代码](https://github.com/docmost/docmost)) `AGPL-3.0` `Docker/Nodejs`
* [Documize](https://documize.com) - 现代化的文档和 Wiki 软件，内置工作流，提供单一二进制可执行文件，只需配置 MySQL/Percona 即可使用。([源代码](https://github.com/documize/community)) `AGPL-3.0` `Go`
* [Dokuwiki](https://www.dokuwiki.org/DokuWiki) - 易于使用、轻量且符合标准的 Wiki 引擎，采用简单的语法，支持在 Wiki 之外读取数据。所有数据均以纯文本文件形式存储，因此无需数据库。([源代码](https://github.com/dokuwiki/dokuwiki)) `GPL-2.0` `PHP`
* [Feather Wiki](https://feather.wiki) - 一款速度极快且可无限扩展的工具，用于创建个人非线性笔记本、数据库和 Wiki。它完全独立运行，可直接在浏览器中使用，体积仅为 58 KB。([演示](https://feather.wiki/?page=gallery#wikis), [源代码](https://codeberg.org/Alamantus/FeatherWiki), [客户端](https://feather.wiki/?page=gallery#extensions)) `AGPL-3.0` `Javascript`
* [Gitit](https://github.com/jgm/gitit) - 一款 Wiki 程序，将页面和上传的文件存储在 git 仓库中。用户可以使用 VCS 命令行工具或 Wiki 的 Web 界面修改这些内容。`GPL-2.0` `Haskell`
* [LeafWiki](https://github.com/perber/leafwiki) - 专为习惯使用文件夹而非信息流的用户打造的高速 Wiki。支持快速编辑、树状导航，并将 Markdown 文件存储在磁盘上。([演示](https://demo.leafwiki.com)) `MIT` `Docker/Go`
* [Mediawiki](https://www.mediawiki.org/wiki/MediaWiki) - 为 Wikipedia 及所有其他 Wikimedia 项目提供支持的 Wiki 软件包，每月服务数亿用户。([演示](https://en.wikipedia.org/wiki/Main_Page), [源代码](https://phabricator.wikimedia.org/source/mediawiki/)) `GPL-2.0` `PHP`
* [Otter Wiki](https://otterwiki.com/) - 一款简单易用的 Markdown Wiki 软件。([源代码](https://github.com/redimp/otterwiki)) `MIT` `Docker`
* [PmWiki](https://www.pmwiki.org) - 基于 Wiki 的系统，用于协作创建和维护网站。`GPL-3.0` `PHP`
* [Raneto](https://raneto.com/) - 使用静态 Markdown 文件的知识库平台。([源代码](https://github.com/ryanlelek/Raneto)) `MIT` `Nodejs`
* [TiddlyWiki](https://tiddlywiki.com/) - 可重复使用的非线性个人 Web 笔记本。([源代码](https://github.com/TiddlyWiki/TiddlyWiki5)) `BSD-3-Clause` `Nodejs`
* [Tiki](https://tiki.org/HomePage) - 内置功能最丰富的 Wiki CMS 群件平台。([演示](https://tiki.org/Try-Tiki), [源代码](https://gitlab.com/tikiwiki/tiki)) `LGPL-2.1` `PHP`
* [W](https://w.club1.fr) - 轻量级、多用户、基于平面文件数据库的 Wiki 引擎。使用 Markdown/HTML/CSS/JS 在 Web 浏览器中快速创建和编辑页面。与其他 Wiki 的主要区别在于，它鼓励用户为每个页面单独自定义样式。([源代码](https://github.com/vincent-peugnet/wcms)) `AGPL-3.0` `PHP`
* [WackoWiki](https://wackowiki.org/) - 轻量、易于安装的多语言 Wiki 引擎。([源代码](https://github.com/WackoWiki/wackowiki)) `BSD-3-Clause` `PHP`
* [Wiki-Go](https://leomoon.com/downloads/web-apps/wiki-go/) - 现代化、功能丰富且无需数据库的平面文件 Wiki 平台。([演示](https://wikigo.leomoon.com), [源代码](https://github.com/leomoon-studios/wiki-go)) `GPL-3.0` `Go/Docker`
* [Wiki.js](https://js.wiki/) - 一款现代化、轻量且功能强大的 Wiki 应用，使用 Git 和 Markdown。([演示](https://docs.requarks.io), [源代码](https://github.com/Requarks/wiki)) `AGPL-3.0` `Nodejs/Docker/K8S`
* [WikiDocs](https://www.wikidocs.app/) - 无需数据库、基于 Markdown 平面文件的 Wiki 引擎。([源代码](https://github.com/Zavy86/WikiDocs)) `MIT` `PHP/Docker`
* [WiKiss](https://wikiss.tuxfamily.org/) - 一款简单易用且易于安装的 Wiki。([源代码](https://svnweb.tuxfamily.org/listing.php?repname=wikiss/svn\&path=%2F\&sc=0)) `GPL-2.0` `PHP`
* [XWiki](https://www.xwiki.org) - 第二代 Wiki，采用强大的扩展架构，允许用户扩展其功能。([演示](https://www.xwikiplayground.org/xwiki/bin/view/Main/), [源代码](https://github.com/xwiki/xwiki-platform)) `LGPL-2.1` `Java/Docker/deb`
* [Zim](https://zim-wiki.org/) - 用于维护 Wiki 页面集合的图形化文本编辑器。每个页面都可以包含指向其他页面的链接、简单的格式设置和图片。([源代码](https://github.com/zim-desktop-wiki/zim-desktop-wiki)) `GPL-2.0` `Python/deb`

***

## <a id="list-of-licenses"></a>许可证列表

**[`^        back to top        ^`](#awesome-selfhosted)**

* `0BSD` - [BSD 零条款许可证](https://spdx.org/licenses/0BSD.html)
* `AAL` - [署名保证许可证](https://spdx.org/licenses/AAL.html)
* `AGPL-3.0` - [GNU Affero 通用公共许可证 3.0](https://spdx.org/licenses/AGPL-3.0.html)
* `Apache-2.0` - [Apache 许可证 2.0 版](https://spdx.org/licenses/Apache-2.0.html)
* `APSL-2.0` - [Apple 公共源代码许可证 2.0 版](https://spdx.org/licenses/APSL-2.0.html)
* `Artistic-2.0` - [艺术许可证 2.0 版](https://spdx.org/licenses/Artistic-2.0.html)
* `Beerware` - [Beerware 许可证](https://spdx.org/licenses/Beerware.html)
* `BSD-2-Clause` - [BSD 双条款简化许可证](https://spdx.org/licenses/BSD-2-Clause.html)
* `BSD-2-Clause-FreeBSD` - [BSD 双条款 FreeBSD 许可证](https://spdx.org/licenses/BSD-2-Clause-FreeBSD.html)
* `BSD-3-Clause` - [BSD 三条款新许可证或修订版许可证](https://spdx.org/licenses/BSD-3-Clause.html)
* `BSD-3-Clause-Attribution` - [带署名要求的 BSD 许可证](https://spdx.org/licenses/BSD-3-Clause-Attribution.html)
* `BSD-4-Clause` - [BSD 四条款原始许可证](https://spdx.org/licenses/BSD-4-Clause.html)
* `CAL-1.0` - [加密自主许可证 1.0](https://spdx.org/licenses/CAL-1.0.html)
* `CC-BY-SA-3.0` - [知识共享署名-相同方式共享 3.0 许可证](https://spdx.org/licenses/CC-BY-SA-3.0.html)
* `CC-BY-SA-4.0` - [知识共享署名-相同方式共享 4.0 许可证](https://spdx.org/licenses/CC-BY-SA-4.0.html)
* `CC0-1.0` - [公有领域/知识共享零协议 1.0](https://spdx.org/licenses/CC0-1.0.html)
* `CDDL-1.0` - [通用开发与分发许可证](https://spdx.org/licenses/CDDL-1.0.html)
* `CECILL-B` - [CEA CNRS INRIA 自由软件许可证](https://spdx.org/licenses/CECILL-B.html)
* `CPAL-1.0` - [通用公共署名许可证 1.0 版](https://spdx.org/licenses/CPAL-1.0.html)
* `ECL-2.0` - [教育社区许可证 2.0 版](https://spdx.org/licenses/ECL-2.0.html)
* `EPL-1.0` - [Eclipse 公共许可证 1.0 版](https://spdx.org/licenses/EPL-1.0.html)
* `EPL-2.0` - [Eclipse 公共许可证 2.0 版](https://spdx.org/licenses/EPL-2.0.html)
* `EUPL-1.2` - [欧盟公共许可证 1.2 版](https://spdx.org/licenses/EUPL-1.2.html)
* `GPL-1.0` - [GNU 通用公共许可证 1.0](https://spdx.org/licenses/GPL-1.0.html)
* `GPL-2.0` - [GNU 通用公共许可证 2.0](https://spdx.org/licenses/GPL-2.0.html)
* `GPL-3.0` - [GNU 通用公共许可证 3.0](https://spdx.org/licenses/GPL-3.0.html)
* `IPL-1.0` - [IBM 公共许可证](https://spdx.org/licenses/IPL-1.0.html)
* `ISC` - [Internet Systems Consortium 许可证](https://spdx.org/licenses/ISC.html)
* `LGPL-2.1` - [GNU 宽通用公共许可证 2.1](https://spdx.org/licenses/LGPL-2.1.html)
* `LGPL-3.0` - [GNU 宽通用公共许可证 3.0](https://spdx.org/licenses/LGPL-3.0.html)
* `MIT` - [MIT 许可证](https://spdx.org/licenses/MIT.html)
* `MPL-1.1` - [Mozilla 公共许可证 1.1 版](https://spdx.org/licenses/MPL-1.1.html)
* `MPL-2.0` - [Mozilla 公共许可证](https://spdx.org/licenses/MPL-2.0.html)
* `OSL-3.0` - [开放软件许可证 3.0](https://spdx.org/licenses/OSL-3.0.html)
* `Sendmail` - [Sendmail 许可证](https://spdx.org/licenses/Sendmail.html)
* `Ruby` - [Ruby 许可证](https://spdx.org/licenses/Ruby.html)
* `Unlicense` - [Unlicense 许可证](https://spdx.org/licenses/Unlicense.html)
* `WTFPL` - [随心所欲公共许可证](https://spdx.org/licenses/WTFPL.html)
* `Zlib` - [Zlib/libpng 许可证](https://spdx.org/licenses/Zlib.html)
* `ZPL-2.0` - [Zope 公共许可证 2.0](https://spdx.org/licenses/ZPL-2.0.html)

***

## <a id="anti-features"></a>反功能特性

* `⚠ ` - 依赖于用户无法控制的专有服务

***

## <a id="external-links"></a>外部链接

**[`^        back to top        ^`](#awesome-selfhosted)**

* 用于发现和筛选 awesome-selfhosted 应用的替代前端/门户：[awweso.me](https://awweso.me/)、[awesome-web.theravenhub](https://awesome-web.theravenhub.com/browse.html)
* [Awesome Sysadmin](https://github.com/awesome-foss/awesome-sysadmin) - 精选的优秀开源系统管理资源列表。
* 专注于隐私保护和去中心化的软件列表：[PRISM Break](https://prism-break.org/en/)、[privacytools.io](https://www.privacytools.io/)、[Alternative Internet](https://redecentralize.github.io/alternative-internet/)、[Libre Projects](https://libreprojects.net/)、[Easy Indie App](https://easyindie.app)
* 其他 Awesome 列表：[Awesome Big Data](https://github.com/0xnr/awesome-bigdata)、[Awesome Public Datasets](https://github.com/awesomedata/awesome-public-datasets)
* 动态域名服务：[Afraid.org](https://freedns.afraid.org/domain/registry/)、[Pagekite](https://pagekite.net/)
* 社区/论坛：[/c/selfhosted on lemmy.world](https://lemmy.world/c/selfhosted)、[/c/selfhost on lemmy.ml](https://lemmy.ml/c/selfhost)、[/r/selfhosted on reddit](https://old.reddit.com/r/selfhosted/)、[/r/selfhosted Matrix Channel](https://matrix.to/#/#selfhosted\:selfhosted.chat)、[/r/homelab on reddit](https://old.reddit.com/r/homelab/)、[IndieWeb](https://indieweb.org/)
* [theme.park](https://theme-park.dev/) - 为 50 款自托管应用提供的主题/皮肤集合！([源代码](https://github.com/GilbN/theme.park/)) `MIT` `CSS`

***

## <a id="contributing"></a>参与贡献

贡献指南请参阅[此处](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/CONTRIBUTING.md)。

## <a id="license"></a>许可证

本列表采用 [Creative Commons Attribution-ShareAlike 3.0 Unported](https://github.com/awesome-selfhosted/awesome-selfhosted/blob/master/LICENSE) 许可证。
许可证条款摘要请参阅[此处](https://creativecommons.org/licenses/by-sa/3.0/)。
作者名单可在 [AUTHORS](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/AUTHORS) 文件中找到。
