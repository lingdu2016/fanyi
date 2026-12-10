# <a id="awesome-php-awesome"></a>Awesome PHP [![Awesome](https://cdn.jsdelivr.net/gh/sindresorhus/awesome@d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/sindresorhus/awesome)

精选的 PHP 优秀库、资源和实用工具列表。

## <a id="contributing-and-collaborating"></a>贡献与协作

详情请参阅 [CONTRIBUTING](https://github.com/ziadoz/awesome-php/blob/master/CONTRIBUTING.md)、[CODE-OF-CONDUCT](https://github.com/ziadoz/awesome-php/blob/master/CODE-OF-CONDUCT.md) 和 [COLLABORATING](https://github.com/ziadoz/awesome-php/blob/master/COLLABORATING.md)。

## <a id="table-of-contents"></a>目录

* [Awesome PHP](#awesome-php)
  * [Composer 仓库](#composer-repositories)
  * [依赖管理](#dependency-management)
  * [依赖管理扩展工具](#dependency-management-extras)
  * [框架](#frameworks)
  * [框架扩展工具](#framework-extras)
  * [内容管理系统](#content-management-systems-cms)
  * [组件](#components)
  * [微型框架](#micro-frameworks)
  * [微型框架扩展工具](#micro-framework-extras)
  * [路由器](#routers)
  * [模板引擎](#templating)
  * [静态站点生成器](#static-site-generators)
  * [HTTP](#http)
  * [网页抓取](#scraping)
  * [中间件](#middlewares)
  * [URL](#url)
  * [电子邮件](#email)
  * [文件](#files)
  * [流](#streams)
  * [依赖注入](#dependency-injection)
  * [图像处理](#imagery)
  * [测试](#testing)
  * [持续集成](#continuous-integration)
  * [文档](#documentation)
  * [安全](#security)
  * [密码](#passwords)
  * [代码分析](#code-analysis)
  * [代码质量](#code-quality)
  * [静态分析](#static-analysis)
  * [架构设计](#architectural)
  * [调试与性能分析](#debugging-and-profiling)
  * [错误跟踪与监控服务](#error-tracking-and-monitoring-services)
  * [构建工具](#build-tools)
  * [任务运行器](#task-runners)
  * [导航](#navigation)
  * [资源管理](#asset-management)
  * [地理定位](#geolocation)
  * [日期与时间](#date-and-time)
  * [事件](#event)
  * [日志记录](#logging)
  * [电子商务](#e-commerce)
  * [PDF](#pdf)
  * [办公文档](#office)
  * [数据库](#database)
  * [数据库迁移](#migrations)
  * [NoSQL](#nosql)
  * [队列](#queue)
  * [搜索](#search)
  * [命令行](#command-line)
  * [身份验证与授权](#authentication-and-authorization)
  * [标记语言与 CSS](#markup-and-css)
  * [JSON](#json)
  * [字符串](#strings)
  * [数字](#numbers)
  * [过滤、清理与验证](#filtering-sanitizing-and-validation)
  * [API](#api)
  * [缓存与锁](#caching-and-locking)
  * [数据结构与存储](#data-structure-and-storage)
  * [通知](#notifications)
  * [部署](#deployment)
  * [国际化与本地化](#internationalisation-and-localisation)
  * [无服务器](#serverless)
  * [配置](#configuration)
  * [大语言模型（LLM）](#llms)
  * [第三方 API](#third-party-apis)
  * [扩展](#extensions)
  * [其他](#miscellaneous)
* [软件](#software)
  * [PHP 安装](#php-installation)
  * [开发环境](#development-environment)
  * [虚拟机](#virtual-machines)
  * [文本编辑器与 IDE](#text-editors-and-ides)
  * [Web 应用程序](#web-applications)
  * [基础设施](#infrastructure)
* [资源](#resources)
  * [PHP 相关网站](#php-websites)
  * [PHP 图书](#php-books)
  * [PHP 视频](#php-videos)
  * [PHP 大会](#php-conferences)
  * [PHP 播客](#php-podcasts)
  * [PHP 新闻简报](#php-newsletters)
  * [PHP 阅读资料](#php-reading)
  * [PHP 内部机制阅读资料](#php-internals-reading)

### <a id="composer-repositories"></a>Composer 仓库

*Composer 仓库。*

* [Firegento](https://packages.firegento.com/) - Magento 模块的 Composer 仓库。
* [Packagist](https://packagist.org/) - PHP 包仓库。
* [Packalyst](https://packalyst.com/) - Laravel 包仓库。
* [Private Packagist](https://packagist.com/) - 面向 PHP 的 Composer 包归档服务。
* [WordPress Packagist](https://wpackagist.org/) - 使用 Composer 管理插件。

### <a id="dependency-management"></a>依赖管理

*用于依赖和包管理的库。*

* [Composer](https://getcomposer.org/) - 包和依赖管理工具。
* [Composer Installers](https://github.com/composer/installers) - 支持多个框架的 Composer 库安装器。
* [Phive](https://phar.io/) - PHAR 管理工具。
* [Pie](https://github.com/php/pie) - PHP 官方扩展安装工具。

### <a id="dependency-management-extras"></a>依赖管理扩展工具

*与依赖管理相关的扩展工具。*

* [Composer Merge Plugin](https://github.com/wikimedia/composer-merge-plugin) - 用于合并多个 `composer.json` 文件的 Composer 插件。
* [Composer Normalize](https://github.com/ergebnis/composer-normalize) - 用于规范化 `composer.json` 文件的插件。
* [Composer Patches](https://github.com/cweagans/composer-patches) - 用于通过 Composer 应用补丁的插件。
* [Composer Prefer Lowest Validator](https://github.com/dereuromark/composer-prefer-lowest) - 用于检查最低版本依赖项是否可以安装和测试的插件。
* [Composer Require Checker](https://github.com/maglnet/ComposerRequireChecker) - 用于分析 Composer 依赖关系并验证包源代码中是否使用了未知符号的 CLI 工具。
* [Composer Unused](https://github.com/composer-unused/composer-unused) - 用于扫描未使用的 Composer 包的 CLI 工具。
* [Repman](https://repman.io) - 私有 PHP 包仓库管理器和 Packagist 代理。
* [Satis](https://github.com/composer/satis) - 静态 Composer 仓库生成器。

### <a id="frameworks"></a>框架

*Web 开发框架。*

* [CakePHP](https://cakephp.org/) - 快速应用开发框架。
* [CodeIgniter](https://codeigniter.com/) - 轻量且功能强大的 PHP 框架。
* [Ecotone](https://docs.ecotone.tech/) - 基于 DDD、CQRS 和事件溯源架构原则的 PHP 服务总线。
* [Laminas](https://getlaminas.org/) - 由多个独立组件构成的框架（前身为 Zend Framework）。
* [Laravel](https://laravel.com/) - 采用简洁优雅语法的 Web 应用程序框架。
* [Nette](https://nette.org) - 由成熟组件构成的 Web 框架。
* [Phalcon](https://phalcon.io/) - 以 C 扩展形式实现的框架。
* [Spiral](https://spiral.dev/) - 高性能 PHP/Go 框架。
* [Symfony](https://symfony.com/) - 一组可复用组件和一个 Web 框架。
* [Tempest](https://github.com/tempestphp/tempest-framework) - 尽可能减少对开发者干扰的框架。
* [Yii2](https://github.com/yiisoft/yii2/) - 快速、安全且高效的 Web 框架。

### <a id="framework-extras"></a>框架扩展工具

*与 Web 开发框架相关的扩展工具。*

* [CakePHP CRUD](https://github.com/friendsofcake/crud) - 用于 CakePHP 的快速应用开发（RAD）插件。
* [Filament PHP](https://filamentphp.com/) - 功能强大的 Laravel 开源 UI 框架。
* [Inertia.js](https://inertiajs.com/) - 用于构建单页应用程序的适配器，可使用服务端路由和控制器，无需单独的 API。
* [LaravelS](https://github.com/hhxsv5/laravel-s) - 开箱即用的 Laravel/Lumen 与 Swoole 适配器。
* [Livewire](https://livewire.laravel.com/) - 无需离开 PHP 即可构建强大、动态的前端 UI。

### <a id="content-management-systems-cms"></a>内容管理系统（CMS）

*用于管理数字内容的工具。*

* [Backdrop](https://backdropcms.org) - 面向中小型企业和非营利组织的 CMS（Drupal 的一个分支）。
* [Concrete5](https://www.concretecms.com/) - 面向技术技能要求较低的用户的 CMS。
* [CraftCMS](https://github.com/craftcms/cms) - 灵活且易于使用的 CMS，用于在 Web 及其他平台上创建定制化数字体验。
* [Drupal](https://new.drupal.org/home) - 企业级 CMS。
* [Grav](https://github.com/getgrav/grav) - 现代化的扁平文件 CMS。
* [Joomla](https://www.joomla.org/) - 另一个主流 CMS。
* [Kirby](https://getkirby.com/) - 能够适应各种项目的扁平文件 CMS。
* [Magento](https://github.com/magento/magento2) - 广泛使用的开源电子商务平台。
* [Moodle](https://github.com/moodle/moodle) - 开源学习平台。
* [OctoberCMS](https://octobercms.com/) - 基于 Laravel 构建的 CMS。
* [OpenMage](https://github.com/OpenMage/magento-lts) - 基于已结束生命周期的 Magento 1 电子商务平台开发的分支。
* [Pico CMS](https://picocms.org/) - 轻量级扁平文件 CMS。
* [Silverstripe](https://www.silverstripe.org/) - 简单、灵活且安全的 CMS。
* [Statamic](https://statamic.com/) - 基于 Laravel 构建的扁平文件和 Git 驱动型 CMS。
* [Sulu](https://sulu.io/) - 基于 Symfony Framework 构建、对用户和开发者友好的 CMS。
* [TYPO3](https://typo3.org) - 企业级 CMS。
* [WinterCMS](https://wintercms.com) - 基于 Laravel 构建、由社区维护的 OctoberCMS 分支。
* [WordPress](https://github.com/WordPress/WordPress) - 博客平台和 CMS。

### <a id="components"></a>组件

*来自 Web 开发框架和开发团队的独立组件。*

* [Aura](https://auraphp.com/) - 各组件相互独立，且与任何框架完全解耦。
* [CakePHP Plugins](https://plugins.cakephp.org/) - CakePHP 插件目录。
* [Laminas Components](https://docs.laminas.dev/components/) - 构成 Laminas Framework 的各个组件。
* [Laravel Components](https://github.com/illuminate) - Laravel Framework 的组件。
* [League of Extraordinary Packages](https://thephpleague.com/) - PHP 包开发组织。
* [Spatie Open Source](https://spatie.be/open-source) - PHP 和 Laravel 开源包集合。
* [Symfony Packages](https://symfony.com/packages) - 用于 PHP 应用程序的解耦库。

### <a id="micro-frameworks"></a>微型框架

*微型框架和路由器。*

* [Laravel Zero](https://laravel-zero.com) - 用于控制台应用程序的微型框架。
* [Mezzio](https://getexpressive.org/) - Laminas 推出的微型框架。
* [Minicli](https://github.com/minicli/minicli) - 极简、无依赖的框架，用于构建以 CLI 为核心的 PHP 应用程序。
* [Silly](https://github.com/mnapoli/silly) - 用于 CLI 应用程序的微型框架。
* [Slim](https://www.slimframework.com/) - 另一个简单的微型框架。

### <a id="micro-framework-extras"></a>微型框架扩展工具

*与微型框架和路由器相关的扩展工具。*

* [Slim Skeleton](https://github.com/slimphp/Slim-Skeleton) - Slim 的项目骨架。
* [Slim PHP View](https://github.com/slimphp/PHP-View) - 用于 Slim 的简单 PHP 渲染器。

### <a id="routers"></a>路由器

*用于处理应用程序路由的库。*

* [Aura.Router](https://github.com/auraphp/Aura.Router) - 功能齐全的路由库。
* [Fast Route](https://github.com/nikic/FastRoute) - 快速路由库。
* [Klein](https://github.com/klein/klein.php) - 灵活的路由器。
* [Route](https://github.com/thephpleague/route) - 基于 Fast Route 构建的路由库。

### <a id="templating"></a>模板引擎

*用于模板处理和词法分析的库与工具。*

* [Latte](https://latte.nette.org/) - 面向 PHP 的安全且真正直观的模板引擎。
* [MtHaml](https://github.com/arnaud-lb/MtHaml) - HAML 模板语言的 PHP 实现。
* [Mustache](https://github.com/bobthecow/mustache.php) - Mustache 模板语言的 PHP 实现。
* [PHPTAL](https://phptal.org/) - [TAL](https://en.wikipedia.org/wiki/Template_Attribute_Language) 模板语言的 PHP 实现。
* [Plates](https://platesphp.com/) - 原生 PHP 模板库。
* [Smarty](https://www.smarty.net/) - 用于扩展 PHP 功能的模板引擎。
* [Twig](https://twig.symfony.com/) - 功能全面的模板语言。

### <a id="static-site-generators"></a>静态站点生成器

*用于预处理内容并生成网页的工具。*

* [Cecil](https://cecil.app/) - 简单而强大的内容驱动型静态站点生成器。
* [Couscous](https://couscous.io) - 将 Markdown 文档转换为网站的工具。
* [Jigsaw](https://jigsaw.tighten.com/) - 使用 Laravel 的 Blade 构建简单的静态网站。
* [Sculpin](https://sculpin.io) - 将 Markdown 和 Twig 转换为静态 HTML 的工具。

### <a id="http"></a>HTTP

*用于处理 HTTP 的库。*

* [Buzz](https://github.com/kriswallsmith/Buzz) - 另一个 HTTP 客户端。
* [Guzzle](https://github.com/guzzle/guzzle) - 功能全面的 HTTP 客户端。
* [HTTPlug](https://httplug.io) - 不绑定特定实现的 HTTP 客户端抽象层。
* [Nyholm PSR-7](https://github.com/Nyholm/psr7) - 超轻量级的 PSR-7 实现，规范严格且运行速度快。
* [PHP VCR](https://php-vcr.github.io/) - 用于录制和重放 HTTP 请求的库。
* [Requests](https://github.com/WordPress/Requests) - 简单的 HTTP 库。
* [Retrofit](https://github.com/tebru/retrofit-php) - 简化 REST API 客户端创建过程的库。
* [Saloon](https://github.com/saloonphp/saloon) - 用于构建优雅的 API 集成和 SDK 的框架。
* [Symfony HTTP Client](https://github.com/symfony/http-client) - 用于同步或异步获取 HTTP 资源的组件。
* [Laminas Diactoros](https://github.com/laminas/laminas-diactoros) - PSR-7 HTTP 消息实现。

### <a id="scraping"></a>网页抓取

*用于抓取网站和检测爬虫的库。*

* [Chrome PHP](https://github.com/chrome-php/chrome) - 通过 PHP 控制无头模式下的 Chrome/Chromium 实例。
* [CrawlerDetect](https://github.com/JayBizzle/Crawler-Detect) - 通过 User-Agent 检测机器人、爬虫和网络蜘蛛的 PHP 类。
* [DiDOM](https://github.com/Imangazaliev/DiDOM) - 超快速的 HTML 抓取和解析工具。
* [Embed](https://github.com/php-embed/Embed) - 从任意 Web 服务或网页中提取信息的工具。
* [PHP Spider](https://github.com/mvdbos/php-spider) - 可配置且可扩展的 PHP 网络蜘蛛。
* [Symfony Panther](https://github.com/symfony/panther) - 用于 PHP 和 Symfony 的浏览器测试与网络爬取库。

### <a id="middlewares"></a>中间件

*用于通过中间件构建应用程序的库。*

* [PSR-15 Middlewares](https://github.com/middlewares/psr15-middlewares) - 精选的实用中间件集合。
* [Stack](https://github.com/stackphp) - 用于 Symfony 的可堆叠中间件库。
* [Laminas Stratigility](https://github.com/laminas/laminas-stratigility) - 基于 PSR-7 构建的 PHP 中间件。

### <a id="url"></a>URL

*用于解析 URL 的库。*

* [PHP Domain Parser](https://github.com/jeremykendall/php-domain-parser) - 域名后缀解析库。
* [sabre/uri](https://github.com/sabre-io/uri) - 功能式 URI 操作库。
* [Uri](https://github.com/thephpleague/uri) - 另一个 URL 操作库。

### <a id="email"></a>电子邮件

*用于发送和解析电子邮件的库。*

* [CssToInlineStyles](https://github.com/tijsverkoyen/CssToInlineStyles) - 用于将 CSS 内联到电子邮件模板中的库。
* [ddeboer/imap](https://github.com/ddeboer/imap) - 面向对象且经过全面测试的 PHP IMAP 库。
* [Email Reply Parser](https://github.com/willdurand/EmailReplyParser) - 电子邮件回复解析库。
* [Fetch](https://github.com/tedious/Fetch) - IMAP 库。
* [Mautic](https://github.com/mautic/mautic) - 电子邮件营销自动化工具。
* [PHPMailer](https://github.com/PHPMailer/PHPMailer) - 另一个邮件发送解决方案。
* [Symfony Mailer](https://github.com/symfony/mailer) - 用于创建和发送电子邮件的强大库。

### <a id="files"></a>文件

*用于文件操作和 MIME 类型检测的库。*

* [CSV](https://github.com/thephpleague/csv) - CSV 数据处理库。
* [Flysystem](https://github.com/thephpleague/Flysystem) - 本地和远程文件系统的抽象层。
* [Gaufrette](https://github.com/KnpLabs/Gaufrette) - 文件系统抽象层。
* [PHP FFmpeg](https://github.com/PHP-FFmpeg/PHP-FFmpeg/) - [FFmpeg](https://www.ffmpeg.org/) 视频库的封装。
* [UnifiedArchive](https://github.com/wapmorgan/UnifiedArchive) - 统一的压缩归档文件读写工具。
* [Parquet](https://github.com/flow-php/parquet) - Parquet 文件格式的 PHP 实现。

### <a id="streams"></a>流

*用于处理流的库。*

* [ByteStream](https://amphp.org/byte-stream) - 异步流抽象层。

### <a id="dependency-injection"></a>依赖注入

*实现依赖注入设计模式的库。*

* [Aura.Di](https://github.com/auraphp/Aura.Di) - 可序列化的依赖注入容器，支持构造函数注入和 Setter 注入、接口与 Trait 感知、配置继承等功能。
* [Acclimate](https://github.com/AcclimateContainer/acclimate-container) - 为依赖注入容器和服务定位器提供通用接口。
* [Auryn](https://github.com/rdlowrey/Auryn) - 递归依赖注入器。
* [Container](https://github.com/thephpleague/container) - 另一个灵活的依赖注入容器。
* [Disco](https://github.com/bitExpert/disco) - 兼容 PSR-11、基于注解的依赖注入容器。
* [PHP-DI](https://php-di.org/) - 支持自动装配的依赖注入容器。
* [Pimple](https://github.com/silexphp/Pimple) - 轻量级依赖注入容器。
* [Symfony DI](https://github.com/symfony/dependency-injection) - 依赖注入容器组件。

### <a id="imagery"></a>图像处理

*用于处理图像的库。*

* [Color Extractor](https://github.com/thephpleague/color-extractor) - 从图像中提取颜色的库。
* [Glide](https://github.com/thephpleague/glide) - 按需处理图像的库。
* [Image Hash](https://github.com/jenssegers/imagehash) - 用于生成图像感知哈希的库。
* [Image Optimizer](https://github.com/psliwa/image-optimizer) - 图像优化库。
* [Imagine](https://imagine.readthedocs.io/en/latest/index.html) - 图像处理库。
* [Intervention Image](https://github.com/Intervention/image) - 另一个图像处理库。
* [PHP Image Workshop](https://github.com/Sybio/ImageWorkshop) - 另一个图像处理库。
* [PHP QR Code](https://github.com/chillerlan/php-qrcode/) - QR Code 生成与读取工具。

### <a id="testing"></a>测试

*用于测试代码库和生成测试数据的库。*

* [Alice](https://github.com/nelmio/alice) - 表达力丰富的测试固件生成库。
* [Behat](https://docs.behat.org/en/latest/) - 行为驱动开发（BDD）测试框架。
* [Codeception](https://github.com/Codeception/Codeception) - 全栈测试框架。
* [Faker](https://github.com/fakerphp/faker) - 虚假数据生成库。
* [Foundry](https://github.com/zenstruck/foundry) - 用于 Doctrine 的测试固件工厂生成库。
* [Infection](https://github.com/infection/infection) - 基于 AST 的 PHP 变异测试框架。
* [Kahlan](https://github.com/kahlan/kahlan) - 全栈单元测试/BDD 测试框架，内置 Stub、Mock 和代码覆盖率支持。
* [Mink](https://mink.behat.org/en/latest/) - Web 验收测试工具。
* [Mockery](https://github.com/mockery/mockery) - 用于测试的 Mock 对象库。
* [Nette Tester](https://github.com/nette/tester) - 高效且易用的并行单元测试框架。
* [ParaTest](https://github.com/paratestphp/paratest) - 用于 PHPUnit 的并行测试库。
* [Pest](https://pestphp.com/) - 注重简洁性的测试框架。
* [Phake](https://github.com/phake/phake) - 另一个用于测试的 Mock 对象库。
* [PHP-Mock](https://github.com/php-mock/php-mock) - 用于模拟 PHP 内置函数（例如 time()）的 Mock 库。
* [PHP MySQL Engine](https://github.com/vimeo/php-mysql-engine) - 使用纯 PHP 编写的 MySQL 引擎。
* [PHPSpec](https://github.com/phpspec/phpspec) - 基于规格说明进行设计的单元测试库。
* [PHPT](https://php.github.io/php-src/miscellaneous/writing-tests.html) - PHP 自身使用的测试工具。
* [PHPUnit](https://github.com/sebastianbergmann/phpunit) - 单元测试框架。
* [PHPUnit Polyfills](https://github.com/Yoast/PHPUnit-Polyfills/) - 简化在多个 PHPUnit 版本上运行 PHPUnit 测试的过程。
* [Prophecy](https://github.com/phpspec/prophecy) - 一款具有鲜明设计理念的 Mock 框架。
* [VFS Stream](https://github.com/bovigo/vfsStream) - 用于测试的虚拟文件系统流包装器。

### <a id="continuous-integration"></a>持续集成

*用于持续集成的库和应用程序。*

* [CircleCI](https://circleci.com) - 持续集成平台。
* [GitLab CI](https://about.gitlab.com/solutions/continuous-integration/) - 持续集成平台。
* [Jenkins](https://www.jenkins.io/) - 支持 [PHP](https://www.jenkins.io/solutions/php/) 的持续集成平台。
* [SemaphoreCI](https://semaphore.io/) - 面向开源项目和私有项目的持续集成平台。
* [Travis CI](https://www.travis-ci.com) - 持续集成平台。
* [Setup PHP](https://github.com/shivammathur/setup-php) - 用于 PHP 的 GitHub Action。

### <a id="documentation"></a>文档

*用于生成项目文档的库。*

* [APIGen](https://github.com/apigen/apigen) - 另一个 API 文档生成器。
* [daux.io](https://github.com/dauxio/daux.io) - 使用 Markdown 文件生成文档的工具。
* [phpDocumentor](https://phpdoc.org/) - 文档生成器。
* [Scramble](https://github.com/dedoc/scramble) - 无需注解即可从代码自动生成 OpenAPI 文档。
* [zircote/swagger-php](https://github.com/zircote/swagger-php) - 为 RESTful API 生成 OpenAPI 文档。

### <a id="security"></a>安全

*用于生成安全的随机数、加密数据，以及扫描和测试安全漏洞的库。*

* [AntiXSS](https://github.com/voku/anti-xss) - 通过黑名单机制尝试防止跨站脚本攻击（XSS）的库。
* [Halite](https://paragonie.com/project/halite) - 使用 [libsodium](https://github.com/jedisct1/libsodium) 进行加密的简易库。
* [Optimus](https://github.com/jenssegers/optimus) - 基于 Knuth 乘法哈希方法的 ID 混淆工具。
* [OWASP](https://owasp.org/) - 探索网络安全领域。
* [PHPGGC](https://github.com/ambionics/phpggc) - PHP 可反序列化载荷库，并提供用于生成这些载荷的工具。
* [PHP Encryption](https://github.com/defuse/php-encryption) - 安全的 PHP 加密库。
* [PHPSecLib](https://github.com/phpseclib/phpseclib) - 纯 PHP 实现的安全通信库。
* [Roave Security Advisories](https://github.com/Roave/SecurityAdvisories) - 此软件包可确保应用程序不会安装存在已知安全漏洞的依赖项。
* [Secure Headers](https://github.com/BePsvPT/secure-headers) - 为 HTTP 响应添加安全相关标头的软件包。
* [SQLMap](https://github.com/sqlmapproject/sqlmap) - 自动化 SQL 注入和数据库接管工具。
* [Zap](https://github.com/zaproxy/zaproxy) - 集成式 Web 应用程序渗透测试工具。

### <a id="passwords"></a>密码

*用于处理和存储密码的库与工具。*

* [GenPhrase](https://github.com/timoh6/GenPhrase) - 用于生成安全随机口令短语的库。
* [Password Validator](https://github.com/jeremykendall/password-validator) - 用于验证和升级密码哈希的库。
* [Password-Generator](https://github.com/hackzilla/password-generator) - 用于生成随机密码的 PHP 库。
* [phpass](https://www.openwall.com/phpass/) - 可移植的密码哈希框架。
* [Zxcvbn PHP](https://github.com/bjeavons/zxcvbn-php) - 基于 Zxcvbn JS 的实用 PHP 密码强度评估库。

### <a id="code-analysis"></a>代码分析

*用于分析、解析和处理代码库的库与工具。*

* [Better Reflection](https://github.com/Roave/BetterReflection) - 基于 AST 的反射库，可用于分析和处理代码。
* [Bladestan](https://github.com/bladestan/bladestan) - 用于对 Blade 模板进行静态分析的 PHPStan 扩展。
* [Code Climate](https://codeclimate.com) - 自动化代码审查工具。
* [Editorconfig-Checker](https://github.com/editorconfig-checker/editorconfig-checker.php) - 命令行工具，用于验证文件是否遵循 `.editorconfig` 规则。
* [GrumPHP](https://github.com/phpro/grumphp) - PHP 代码质量工具。
* [PHP AST Viewer](https://php-ast-viewer.com/) - 用于查看 PHP 代码抽象语法树的工具。
* [PHP Magic Number Detector](https://github.com/povils/phpmnd) - 用于检测代码中魔术数字的库。
* [PHP Parser](https://github.com/nikic/PHP-Parser) - 使用 PHP 编写的 PHP 解析器。
* [PHP Semantic Versioning Checker](https://github.com/tomzx/php-semver-checker) - 命令行工具，用于比较两个源代码集并确定应采用的语义化版本规范。
* [Phpactor](https://github.com/phpactor/phpactor) - PHP 代码补全、重构和内省工具。
* [PHPQA](https://github.com/EdgedesignCZ/phpqa) - 用于运行 QA 工具（phploc、phpcpd、phpcs、pdepend、phpmd、phpmetrics）的工具。
* [Rector](https://github.com/rectorphp/rector) - 用于升级和重构代码的工具。
* [Scrutinizer](https://scrutinizer-ci.com/) - 用于[检查 PHP 代码](https://github.com/scrutinizer-ci/php-analyzer)的 Web 工具。
* [UBench](https://github.com/devster/ubench) - 简易微基准测试库。

### <a id="code-quality"></a>代码质量

*用于管理代码质量、格式化代码和执行代码检查的库。*

* [CaptainHook](https://github.com/captainhook-git/captainhook) - 易于使用且灵活的 Git Hook 库。
* [Laravel Pint](https://github.com/laravel/pint) - 用于 Laravel 的编码规范修复库。
* [PHP CodeSniffer](https://github.com/PHPCSStandards/PHP_CodeSniffer) - 用于检测并自动修复 PHP、CSS 和 JS 编码规范违规问题的库。
* [PHP CS Fixer](https://github.com/PHP-CS-Fixer/PHP-CS-Fixer) - 编码规范修复库。
* [PHP CS Fixer Configurator](https://mlocati.github.io/php-cs-fixer-configurator/) - 用于配置 PHP CS Fixer 规则集的 Web 应用程序。
* [PHP Mess Detector](https://github.com/phpmd/phpmd) - 用于扫描代码中的错误、欠佳代码、未使用的参数等问题的库。
* [PHPCheckstyle](https://github.com/PHPCheckstyle/phpcheckstyle) - 帮助遵循特定编码规范的工具。

### <a id="static-analysis"></a>静态分析

*用于对 PHP 代码执行静态分析的库。*

* [Dead Code Detector](https://github.com/shipmonk-rnd/dead-code-detector) - 用于查找未使用 PHP 代码的 PHPStan 扩展。
* [Deptrac](https://github.com/deptrac/deptrac) - 用于强制执行架构分层之间依赖规则的静态分析工具。
* [Exakat](https://github.com/exakat/exakat) - PHP 静态分析引擎。
* [Larastan](https://github.com/larastan/larastan) - Laravel 的 PHPStan 封装，为 Laravel 项目添加静态分析功能。
* [Mago](https://github.com/carthage-software/mago) - 一套旨在改善开发者体验的 PHP 工具链。
* [phan](https://github.com/phan/phan) - 基于 PHP 7+ 和 php-ast 扩展的静态分析器。
* [PHP Architecture Tester](https://github.com/carlosas/phpat) - 易于使用的架构测试工具。
* [PHPCompatibility](https://github.com/PHPCompatibility/PHPCompatibility) - 用于 PHP CodeSniffer 的 PHP 兼容性检查器。
* [PHPDoc Parser](https://github.com/phpstan/phpdoc-parser) - 新一代 phpDoc 解析器，支持交叉类型和泛型。
* [PHP Metrics](https://github.com/phpmetrics/PhpMetrics) - 静态代码度量库。
* [PHPStan](https://github.com/phpstan/phpstan) - PHP 静态分析工具。
* [Psalm](https://github.com/vimeo/psalm) - 用于查找 PHP 应用程序中错误的静态分析工具。

### <a id="architectural"></a>架构设计

*与设计模式、编程方法和代码组织方式相关的库。*

* [Design Patterns PHP](https://github.com/DesignPatternsPHP/DesignPatternsPHP) - 使用 PHP 实现的软件设计模式集合。
* [Finite](https://github.com/yohang/Finite) - 简易 PHP 有限状态机。
* [Functional PHP](https://github.com/lstrojny/functional-php) - 函数式编程库。
* [Iter](https://github.com/nikic/iter) - 使用生成器提供迭代基础功能的库。
* [IterTools PHP](https://github.com/markrogoyski/itertools-php) - 提供可迭代对象处理功能的库（类似于 Python 中的 itertools 库）。
* [Pipeline](https://github.com/thephpleague/pipeline) - 管道模式的实现。
* [Porter](https://github.com/ScriptFUSION/Porter) - 用于使用 Web API 和其他数据源导入数据的抽象库。
* [RulerZ](https://github.com/K-Phoen/rulerz) - 功能强大的规则引擎，也是 Specification 模式的一种实现。

### <a id="debugging-and-profiling"></a>调试与性能分析

*用于调试错误和分析代码性能的库与工具。*

* [APM](https://pecl.php.net/package/APM) - 监控扩展，可将错误和统计信息收集到 SQLite/MySQL/StatsD 中。
* [Barbushin PHP Console](https://github.com/barbushin/php-console) - 另一个使用 Google Chrome 的 Web 调试控制台。
* [Kint](https://github.com/kint-php/kint) - 调试与性能分析工具。
* [LaraDumps](https://github.com/laradumps/laradumps) - 用于 Laravel 的调试工具，配有专用桌面应用程序。
* [Metrics](https://github.com/beberlei/metrics) - 简易指标 API 库。
* [PCOV](https://github.com/krakjoe/pcov) - 独立的代码覆盖率兼容驱动程序。
* [PHP Console](https://github.com/Seldaek/php-console) - Web 调试控制台。
* [PHP Debug Bar](https://php-debugbar.com/) - 调试工具栏。
* [PHPBench](https://github.com/phpbench/phpbench) - 基准测试框架。
* [PHPSpy](https://github.com/adsr/phpspy) - 低开销采样分析器。
* [Symfony VarDumper](https://github.com/symfony/var-dumper) - 变量转储组件。
* [Tracy](https://github.com/nette/tracy) - 简易错误检测、日志记录和时间测量库。
* [Trap](https://github.com/buggregator/trap) - 扩展版变量转储工具，提供 Web 界面和 IDE 插件。
* [Whoops](https://github.com/filp/whoops) - 美观易用的错误处理库。
* [xDebug](https://github.com/xdebug/xdebug) - PHP 调试与性能分析工具。
* [XHProf](https://github.com/longxinH/xhprof) - 最初由 Facebook 开发的性能分析工具。
* [Z-Ray](https://www.zend.com/products/z-ray) - 用于 Zend Server 的调试与性能分析工具。

### <a id="error-tracking-and-monitoring-services"></a>错误跟踪与监控服务

*自托管或基于云的应用程序性能监控与错误跟踪工具。*

* [Blackfire](https://www.blackfire.io) - 低开销代码分析器。
* [Buggregator](https://buggregator.dev) - 调试服务器，可聚合变量转储、性能分析数据、电子邮件、日志和 Sentry 事件。
* [BugSnag](https://www.bugsnag.com/) - 错误监控和真实用户监控服务。
* [Honeybadger](https://www.honeybadger.io/) - 面向开发者的错误跟踪与应用程序监控服务。
* [Rollbar](https://rollbar.com/) - 面向软件团队的错误日志记录与跟踪服务。
* [Sentry](https://sentry.io/welcome/) - 应用程序性能监控与错误跟踪软件。
* [Tideways](https://tideways.com/) - 监控与性能分析工具。

### <a id="build-tools"></a>构建工具

*项目构建与自动化工具。*

* [Box](https://github.com/box-project/box) - 用于构建 PHAR 文件的工具。
* [PHPacker](https://github.com/phpacker/phpacker) - PHAR 构建工具，可将 PHP 应用程序编译为独立可执行文件。
* [Phing](https://www.phing.info/) - 受 Apache Ant 启发的 PHP 项目构建系统。
* [RMT](https://github.com/liip/RMT) - 用于软件版本管理和发布的库。

### <a id="task-runners"></a>任务运行器

*用于自动化和执行任务的库。*

* [Jobby](https://github.com/jobbyphp/jobby) - 无需修改 crontab 的 PHP 定时任务管理器。
* [Robo](https://github.com/consolidation/Robo) - 支持面向对象配置的 PHP 任务运行器。

### <a id="navigation"></a>导航

*用于构建导航结构的工具。*

* [KnpMenu](https://github.com/KnpLabs/KnpMenu) - 一个菜单库。
* [Menu](https://github.com/spatie/menu) - 一个具有流式接口的灵活菜单库。

### <a id="asset-management"></a>资源管理

*用于管理、压缩和最小化网站资源的工具。*

* [JShrink](https://github.com/tedious/JShrink) - 一个 JavaScript 压缩库。
* [Laravel Mix](https://github.com/laravel-mix/laravel-mix) - 一个优雅的 Webpack 封装工具，适用于 80% 的常见使用场景。
* [Symfony Asset](https://github.com/symfony/asset) - 用于管理 Web 资源的 URL 生成和版本控制。
* [Symfony Encore](https://github.com/symfony/webpack-encore) - 一个基于 Webpack 构建的简单而强大的资源处理与编译 API。

### <a id="geolocation"></a>地理定位

*用于地址地理编码以及处理经纬度的库。*

* [Country List](https://github.com/umpirsky/country-list) - 包含所有国家名称及其 ISO 3166-1 代码的列表。
* [GeoCoder](https://geocoder-php.org/) - 一个地理编码库。
* [GeoJSON](https://github.com/jmikola/geojson) - 一个 GeoJSON 实现。
* [GeoTools](https://github.com/thephpleague/geotools) - 一个地理相关工具库。
* [PHPGeo](https://github.com/mjaschen/phpgeo) - 一个简单的地理信息库。

### <a id="date-and-time"></a>日期与时间

*用于处理日期和时间的库。*

* [Business Time](https://github.com/kylekatarnls/business-time) - 一个 Carbon 扩展，用于处理营业时间和工作日。
* [CalendR](https://github.com/yohang/CalendR) - 一个日历管理库。
* [Carbon](https://github.com/briannesbitt/Carbon) - 一个简单的 DateTime API 扩展。
* [Chronos](https://github.com/cakephp/chronos) - 一个 DateTime API 扩展，同时支持可变和不可变的日期与时间。
* [Moment.php](https://github.com/fightbulc/moment.php) - 一个受 Moment.js 启发的 PHP DateTime 处理库，支持国际化。
* [PHP RRule](https://github.com/rlanvin/php-rrule) - 一个基于 iCalendar RRule 规范处理重复日期和时间的库。
* [Yasumi](https://github.com/azuyalabs/yasumi) - 一个用于计算节假日日期和名称的库。

### <a id="event"></a>事件

*采用事件驱动架构或实现非阻塞事件循环的库。*

* [Amp](https://github.com/amphp/amp) - 一个事件驱动的非阻塞 I/O 库。
* [CakePHP Event](https://github.com/cakephp/event) - 一个事件分发器库。
* [Elephant.io](https://github.com/ElephantIO/elephant.io) - 另一个 WebSocket 库。
* [Evenement](https://github.com/igorw/evenement) - 一个事件分发器库。
* [Event](https://github.com/thephpleague/event) - 一个专注于领域事件的事件库。
* [Fast CGI Client](https://github.com/hollodotme/fast-cgi-client) - 一个通过 php-fpm socket 发起同步或异步请求的客户端。
* [FrankenPHP](https://frankenphp.dev/) - 一个使用 Go 编写的现代 PHP 应用服务器。
* [Pawl](https://github.com/ratchetphp/Pawl) - 一个异步 WebSocket 客户端。
* [Prooph Event Store](https://github.com/prooph/event-store) - 一个用于持久化事件消息的事件溯源组件。
* [PHP Defer](https://github.com/php-defer/php-defer) - 为 PHP 实现的 Golang defer 语句。
* [Ratchet](https://github.com/ratchetphp/Ratchet) - 一个 WebSocket 库。
* [ReactPHP](https://github.com/reactphp/reactphp) - 一个事件驱动的非阻塞 I/O 库。
* [RxPHP](https://github.com/ReactiveX/RxPHP) - 一个响应式扩展库。
* [Swoole](https://github.com/swoole/swoole-src) - 一个使用 C 语言编写的高性能 PHP 网络通信框架，支持事件驱动、异步和并发处理。
* [Workerman](https://github.com/walkor/Workerman) - 一个事件驱动的非阻塞 I/O 库。

### <a id="logging"></a>日志记录

*用于生成和处理日志文件的库。*

* [Monolog](https://github.com/Seldaek/monolog) - 一个功能全面的日志记录器。

### <a id="e-commerce"></a>电子商务

*用于处理支付和构建在线电子商务商店的库与应用程序。*

* [Money](https://github.com/moneyphp/money) - Fowler 货币模式的 PHP 实现。
* [Brick Money](https://github.com/brick/money) - 一个 PHP 货币处理库，支持上下文、现金舍入和货币转换。
* [OmniPay](https://github.com/thephpleague/omnipay) - 一个与框架无关、支持多个支付网关的支付处理库。
* [Payum](https://github.com/payum/payum) - 一个支付抽象库。
* [Shopsys Framework](https://github.com/shopsys/shopsys/) - 一个面向内部开发团队的开源电子商务平台。
* [Shopware](https://github.com/shopware/shopware) - 一款高度可定制的电子商务软件。
* [Swap](https://github.com/florianv/swap) - 一个汇率处理库。
* [Sylius](https://sylius.com/) - 一个开源电子商务解决方案。

### <a id="pdf"></a>PDF

*用于处理 PDF 文件的库和软件。*

* [Browsershot](https://github.com/spatie/browsershot) - 将 HTML 转换为图像、PDF 或字符串。
* [Dompdf](https://github.com/dompdf/dompdf) - 一个 HTML 转 PDF 转换器。
* [Gotenberg](https://github.com/gotenberg/gotenberg-php) - 一个用于与 Gotenberg 交互的 PHP 客户端。
* [Snappy](https://github.com/KnpLabs/snappy) - 一个 PDF 和图像生成库。
* [TCPDF](https://tcpdf.org/) - 一个用于生成 PDF 文档的开源 PHP 类库。

### <a id="office"></a>办公文档

*用于处理办公套件文档的库。*

* [PHPPowerPoint](https://github.com/PHPOffice/PHPPresentation) - 一个用于处理 Microsoft PowerPoint 演示文稿的库。
* [PHPWord](https://github.com/PHPOffice/PHPWord) - 一个用于处理 Microsoft Word 文档的库。
* [PHPSpreadsheet](https://github.com/PHPOffice/PhpSpreadsheet) - 一个纯 PHP 库，用于读写电子表格文件（PHPExcel 的继任者）。
* [OpenSpout](https://github.com/openspout/openspout) - 一个由社区驱动的 `box/spout` 分支项目，这是一个用于快速、可扩展地读写电子表格文件（CSV、XLSX 和 ODS）的 PHP 库。

### <a id="database"></a>数据库

*使用对象关系映射（ORM）或数据映射技术与数据库交互的库。*

* [Atlas.Orm](https://github.com/atlasphp/Atlas.Orm) - 一个用于 PHP 持久化模型的数据映射器实现。
* [Aura.Sql](https://github.com/auraphp/Aura.Sql) - 为原生 PDO 提供扩展，同时包含性能分析器和连接定位器。
* [Aura.SqlQuery](https://github.com/auraphp/Aura.SqlQuery) - 适用于 MySQL、PostgreSQL、SQLite 和 Microsoft SQL Server 的独立查询构建器。
* [Baum](https://github.com/etrepat/baum) - 一个适用于 Eloquent 的嵌套集实现。
* [CakePHP ORM](https://github.com/cakephp/orm) - 使用 DataMapper 模式实现的对象关系映射器。
* [Cycle ORM](https://github.com/cycle/orm) - 一个 PHP 数据映射器和 ORM。
* [Doctrine Extensions](https://github.com/doctrine-extensions/DoctrineExtensions) - 一组用于扩展 Doctrine 行为的扩展。
* [Doctrine](https://www.doctrine-project.org/) - 一个功能全面的 DBAL 和 ORM。
* [Laravel Eloquent](https://github.com/illuminate/database) - 一个简单的 ORM。
* [ProxyManager](https://github.com/Ocramius/ProxyManager) - 一组用于为数据映射器生成代理对象的实用工具。
* [RedBean](https://redbeanphp.com/index.php) - 一个轻量级、无需配置的 ORM。
* [Slimdump](https://github.com/webfactory/slimdump) - 一个简单易用的 MySQL 数据导出工具。
* [Spot2](https://github.com/spotorm/spot2) - 一个适用于 MySQL 的数据映射 ORM。

### <a id="migrations"></a>数据库迁移

*用于管理数据库架构和迁移的库。*

* [Doctrine Migrations](https://www.doctrine-project.org/projects/migrations.html) - 一个适用于 Doctrine 的迁移库。
* [Phinx](https://github.com/cakephp/phinx) - 另一个数据库迁移库。
* [PHPMig](https://github.com/davedevelopment/phpmig) - 另一个迁移管理库。
* [Ruckusing](https://github.com/ruckus/ruckusing-migrations) - 一个适用于 PHP 的数据库迁移工具，采用类似 ActiveRecord Migrations 的方式，支持 MySQL、Postgres 和 SQLite。

### <a id="nosql"></a>NoSQL

*用于处理“NoSQL”后端的库。*

* [MongoDB](https://github.com/mongodb/mongo-php-driver) - MongoDB PHP 驱动程序。
* [MongoDB PHP Library](https://github.com/mongodb/mongo-php-library) - 基于 MongoDB PHP Driver 构建的官方高级 MongoDB PHP 库。
* [Predis](https://github.com/predis/predis) - 一个功能齐全的 Redis 库。

### <a id="queue"></a>队列

*用于处理事件队列和任务队列的库。*

* [BunnyPHP](https://github.com/jakubkulhan/bunny) - 一个高性能的纯 PHP AMQP（RabbitMQ）库，支持同步处理和异步处理（ReactPHP）。
* [Pheanstalk](https://github.com/pheanstalk/pheanstalk) - 一个 Beanstalkd 客户端库。
* [PHP AMQP](https://github.com/php-amqplib/php-amqplib) - 一个纯 PHP AMQP 库。
* [Tarantool Queue](https://github.com/tarantool-php/queue) - Tarantool Queue 的 PHP 绑定。
* [Thumper](https://github.com/php-amqplib/Thumper) - 一个 RabbitMQ 模式库。
* [Enqueue](https://github.com/php-enqueue/enqueue-dev) - 一个适用于 PHP 的消息队列包，支持 RabbitMQ、AMQP、STOMP、Amazon SQS、Redis 和 Doctrine 传输方式。

### <a id="search"></a>搜索

*用于对数据建立索引和执行搜索查询的库与软件。*

* [Elastica](https://github.com/ruflin/Elastica) - 一个 ElasticSearch 客户端库。
* [ElasticSearch PHP](https://github.com/elastic/elasticsearch-php) - 官方的 [ElasticSearch](https://www.elastic.co/) 客户端库。
* [Solarium](https://www.solarium-project.org/) - 一个 [Solr](https://solr.apache.org/) 客户端库。
* [SphinxQL Query Builder](https://foolcode.github.io/SphinxQL-Query-Builder/) - 一个适用于 [Sphinx](https://sphinxsearch.com/) 和 [Manticore](https://manticoresearch.com/) 搜索引擎的查询库。

### <a id="command-line"></a>命令行

*与命令行相关的库。*

* [Aura.Cli](https://github.com/auraphp/Aura.Cli) - 为命令行界面提供等效于请求（Context）和响应（Stdio）的对象，包括对 Getopt 的支持，以及一个用于描述命令的独立 Help 对象。
* [CLI Menu](https://github.com/php-school/cli-menu) - 一个用于构建 CLI 菜单的库。
* [CLIFramework](https://github.com/c9s/CLIFramework) - 一个命令行框架，支持生成 zsh/bash 自动补全、子命令和选项约束，同时也是 phpbrew 的底层框架。
* [CLImate](https://github.com/thephpleague/climate) - 一个用于输出颜色和特殊格式文本的库。
* [Commando](https://github.com/nategood/commando) - 另一个简单的命令行选项解析器。
* [Cron Expression](https://github.com/dragonmantank/cron-expression) - 一个用于计算 cron 任务执行日期的库。
* [GetOpt](https://github.com/getopt-php/getopt-php) - 一个命令行选项解析器。
* [GetOptionKit](https://github.com/c9s/GetOptionKit) - 另一个命令行选项解析器。
* [PsySH](https://github.com/bobthecow/psysh) - 另一个 PHP REPL。
* [ShellWrap](https://github.com/MrRio/shellwrap) - 一个简单的命令行封装库。

### <a id="authentication-and-authorization"></a>身份验证与授权

*用于实现用户身份验证和授权的库。*

* [Aura.Auth](https://github.com/auraphp/Aura.Auth) - 使用各种适配器提供身份验证功能和会话跟踪。
* [SocialConnect Auth](https://github.com/socialConnect/auth) - 一个开源社交登录库（OAuth1\OAuth2\OpenID\OpenIDConnect）。
* [Json Web Token](https://github.com/lcobucci/jwt) - 用于身份验证和信息传输的 JSON 令牌。
* [OAuth 1.0 Client](https://github.com/thephpleague/oauth1-client) - 一个 OAuth 1.0 客户端库。
* [OAuth 2.0 Client](https://github.com/thephpleague/oauth2-client) - 一个 OAuth 2.0 客户端库。
* [OAuth2 Server](https://bshaffer.github.io/oauth2-server-php-docs/) - 另一个 OAuth2 服务器实现。
* [OAuth2 Server](https://oauth2.thephpleague.com/) - 一个 OAuth2 身份验证服务器、资源服务器和客户端库。
* [Paseto](https://github.com/paragonie/paseto) - 与平台无关的安全令牌。
* [PHP oAuthLib](https://github.com/daviddesberg/PHPoAuthLib) - 另一个 OAuth 库。
* [TwitterOAuth](https://github.com/abraham/twitteroauth) - 一个 Twitter OAuth 库。

### <a id="markup-and-css"></a>标记语言与 CSS

*用于处理标记语言和 CSS 格式的库。*

* [Carve](https://github.com/markup-carve/carve-php) - 一个 PHP 解析器，用于解析 [Carve](https://markup-carve.github.io/carve/)，这是一种源自 Markdown 和 Djot 的轻量级标记语言。
* [Cebe Markdown](https://github.com/cebe/markdown) - 一个快速且可扩展的 Markdown 解析器。
* [CommonMark PHP](https://github.com/thephpleague/commonmark) - 一个高度可扩展的 Markdown 解析器，完全支持 [CommonMark 规范](https://spec.commonmark.org/)。
* [Decoda](https://github.com/milesj/decoda) - 一个轻量级标记语言解析库。
* [Djot](https://github.com/php-collective/djot-php) - 一个 PHP 解析器，用于解析 [Djot](https://djot.net/)，这是一种现代轻量级标记语言（Markdown 的继任者）。
* [Essence](https://github.com/essence/essence) - 一个用于提取 Web 媒体内容的库。
* [Embera](https://github.com/mpratt/Embera) - 一个 OEmbed 消费端库。
* [HTML to Markdown](https://github.com/thephpleague/html-to-markdown) - 将 HTML 转换为 Markdown。
* [HTML5 PHP](https://github.com/Masterminds/html5-php) - 一个 HTML5 解析和序列化库。
* [Parsedown](https://github.com/erusev/parsedown) - 另一个 Markdown 解析器。
* [PHP CSS Parser](https://github.com/MyIntervals/PHP-CSS-Parser) - 一个使用 PHP 编写的 CSS 文件解析器。
* [PHP Markdown](https://github.com/michelf/php-markdown) - 一个 Markdown 解析器。
* [Shiki PHP](https://github.com/spatie/shiki-php) - 一个 PHP 代码高亮包，基于 [Shiki](https://github.com/shikijs/shiki)。
* [VObject](https://github.com/sabre-io/vobject) - 一个用于解析 VCard 和 iCalendar 对象的库。

### <a id="json"></a>JSON

*用于处理 JSON 的库。*

* [JSON Lint](https://github.com/Seldaek/jsonlint) - 一个 JSON 语法检查工具。
* [JSONMapper](https://github.com/JsonMapper/JsonMapper) - 一个用于将 JSON 映射为 PHP 对象的库。
* [Lazy JSON](https://github.com/cerbero90/lazy-json) - 一个适用于大型 JSON 文件的内存高效型惰性解析器。

### <a id="strings"></a>字符串

*用于解析和处理字符串的库。*

* [Agent](https://github.com/jenssegers/agent) - 一个基于 Mobiledetect 的 PHP 桌面端和移动端 User-Agent 解析器。
* [ANSI to HTML5](https://github.com/sensiolabs/ansi-to-html) - 一个将 ANSI 转换为 HTML5 的库。
* [Color Jizz](https://github.com/mikeemoo/ColorJizz-PHP) - 一个用于处理和转换颜色的库。
* [Device Detector](https://github.com/matomo-org/device-detector) - 另一个用于解析 User-Agent 字符串的库。
* [Hyphenation](https://github.com/heiglandreas/Org_Heigl_Hyphenator) - 一个基于 TeX 断字算法的文本断字库。
* [Jieba-PHP](https://github.com/fukuball/jieba-php) - Python jieba 的 PHP 移植版本，用于自然语言处理中的中文分词。
* [Mobile-Detect](https://github.com/serbanghita/Mobile-Detect) - 一个用于检测移动设备（包括平板电脑）的轻量级 PHP 类。
* [Patchwork UTF-8](https://github.com/nicolas-grekas/Patchwork-UTF8) - 一个用于处理 UTF-8 字符串的跨平台库。
* [Portable ASCII](https://github.com/voku/portable-ascii) - 一个用于将字符串转换为 ASCII 的库。
* [Portable UTF-8](https://github.com/voku/portable-utf8) - 一个字符串处理库，提供 UTF-8 安全的替换方法。
* [Slugify](https://github.com/cocur/slugify) - 一个用于将字符串转换为 slug 的库。
* [SQL Formatter](https://github.com/doctrine/sql-formatter) - 一个用于格式化 SQL 语句的库。
* [Stringy](https://github.com/voku/Stringy) - 一个支持多字节字符的字符串处理库。
* [Url highlight](https://github.com/vstelmakh/url-highlight) - 一个用于从文本中解析 URL 并将其转换为可点击链接的库。
* [URLify](https://github.com/jbroadway/urlify) - Django URLify.js 的 PHP 移植版本。
* [UUID](https://github.com/ramsey/uuid) - 一个用于生成 UUID 的库。

### <a id="numbers"></a>数字

*用于处理数字的库。*

* [Brick Math](https://github.com/brick/math) - 提供大数支持的库，包括：`BigInteger`、`BigDecimal` 和 `BigRational`。
* [ByteUnits](https://github.com/gabrielelana/byte-units) - 用于解析、格式化和转换二进制及公制体系中字节单位的库。
* [DecimalObject](https://github.com/php-collective/decimal-object) - 用于轻松、精确地处理十进制数和浮点数的值对象。
* [IP](https://github.com/darsyn/ip) - 用于处理 IPv4 和 IPv6 地址的不可变值对象。
* [PHP Conversion](https://github.com/cniska/php-conversion) - 另一个用于转换计量单位的库。
* [PHP Units of Measure](https://github.com/triplepoint/php-units-of-measure) - 用于转换计量单位的库。
* [MathPHP](https://github.com/markrogoyski/math-php) - PHP 数学库。

### <a id="filtering-sanitizing-and-validation"></a>过滤、清理与验证

*用于过滤、清理和验证数据的库。*

* [Assert](https://github.com/beberlei/assert) - 提供丰富断言功能的验证库，支持断言链式调用和延迟断言。
* [Aura.Filter](https://github.com/auraphp/Aura.Filter) - 提供用于验证和清理对象及数组的工具。
* [CakePHP Validation](https://github.com/cakephp/validation) - 另一个验证库。
* [Filterus](https://github.com/ircmaxell/filterus) - 一个简单的 PHP 过滤库。
* [HTML Purifier](https://github.com/ezyang/htmlpurifier) - 符合标准规范的 HTML 过滤器。
* [ISO-codes](https://github.com/ronanguilloux/IsoCodes) - 根据 ISO、国际金融、公共行政、GS1、图书行业、电话号码以及多个国家的邮政编码等标准验证输入数据的库。
* [JSON Schema](https://github.com/jsonrainbow/json-schema) - 一个 [JSON Schema](https://json-schema.org/) 验证库。
* [LibPhoneNumber for PHP](https://github.com/giggsey/libphonenumber-for-php) - Google 电话号码处理库的 PHP 实现。
* [MetaYaml](https://github.com/romaricdrigon/MetaYaml) - 支持 YAML、JSON 和 XML 的模式验证库。
* [Respect Validation](https://github.com/Respect/Validation) - 一个简单的验证库。
* [Symfony HTML Sanitizer](https://github.com/symfony/html-sanitizer) - 一个 HTML 清理库。
* [Valitron](https://github.com/vlucas/valitron) - 另一个验证库。
* [Valinor](https://github.com/CuyZ/Valinor) - 用于映射到强类型值对象的库。
* [Volan](https://github.com/serkin/Volan) - 另一个简化的验证库。

### <a id="api"></a>API

*用于开发 API 的库和 Web 工具。*

* [API Platform](https://api-platform.com) - 几分钟内即可构建支持 JSON-LD 和 Hydra 格式的超媒体 REST API。
* [Laminas API Tool Skeleton](https://github.com/laminas-api-tools/api-tools-skeleton) - 基于 Laminas Framework 构建的 API 构建工具。
* [HAL](https://github.com/blongden/hal) - 用于构建超文本应用语言（HAL）的库。
* [Hateoas](https://github.com/willdurand/Hateoas) - 一个支持 HATEOAS 的 REST Web 服务库。
* [Jane](https://github.com/janephp/janephp/) - 支持验证功能的 OpenAPI 客户端生成器。
* [Negotiation](https://github.com/willdurand/Negotiation) - 一个内容协商库。
* [Restler](https://github.com/Luracast/Restler) - 一个轻量级框架，可将 PHP 方法公开为 RESTful Web API。
* [PackageGenerator](https://github.com/WsdlToPhp/PackageGenerator) - Package Generator 可根据任意 WSDL 生成 PHP SDK。

### <a id="caching-and-locking"></a>缓存与锁

*用于缓存数据和获取锁的库。*

* [APIx Cache](https://github.com/apix/cache) - 一个轻量级 PSR-6 缓存封装，支持多种缓存后端，重点提供缓存标签和索引功能。
* [CacheTool](https://github.com/gordalina/cachetool) - 用于从命令行清除 APC/opcode 缓存的工具。
* [CakePHP Cache](https://github.com/cakephp/cache) - 一个缓存库。
* [Doctrine Cache](https://github.com/doctrine/cache) - 一个缓存库。
* [Metaphore](https://github.com/sobstel/metaphore) - 使用信号量防止缓存击穿，以避免惊群效应。
* [Stash](https://github.com/tedious/Stash) - 另一个缓存库。
* [Laminas Cache](https://github.com/laminas/laminas-cache) - 另一个缓存库。
* [Lock](https://github.com/php-lock/lock) - 用于提供独占执行能力的锁库。

### <a id="data-structure-and-storage"></a>数据结构与存储

*实现数据结构或存储技术的库。*

* [CakePHP Collection](https://github.com/cakephp/collection) - 一个简单的集合库。
* [DeepClone](https://github.com/symfony/php-ext-deepclone) - 一个 PHP 扩展，可将可序列化的值导出为普通数组，并支持从数组重建这些值。
* [Fractal](https://github.com/thephpleague/fractal) - 用于将复杂数据结构转换为 JSON 输出的库。
* [JsonMapper](https://github.com/cweiske/jsonmapper) - 将嵌套的 JSON 结构映射到 PHP 类的库。
* [JSON Machine](https://github.com/halaxa/json-machine) - 通过简单的 `foreach` 遍历超大型 JSON 数据。
* [msgpack.php](https://github.com/rybakit/msgpack.php) - [MessagePack](https://msgpack.org/) 序列化格式的纯 PHP 实现。
* [Serializer](https://github.com/schmittjoh/serializer) - 用于序列化和反序列化数据的库。
* [YaLinqo](https://github.com/Athari/YaLinqo) - 又一个适用于 PHP 的 LINQ to Objects 实现。
* [Laminas Serializer](https://github.com/laminas/laminas-serializer) - 另一个用于序列化和反序列化数据的库。

### <a id="notifications"></a>通知

*用于处理通知软件的库。*

* [JoliNotif](https://github.com/jolicode/JoliNotif) - 跨平台桌面通知库（支持 Growl、notify-send、toaster 等）。

### <a id="deployment"></a>部署

*用于项目部署的库。*

* [Deployer](https://github.com/deployphp/deployer) - 一个部署工具。
* [Envoy](https://github.com/laravel/envoy) - 使用 PHP 执行 SSH 任务的工具。

### <a id="internationalisation-and-localisation"></a>国际化与本地化

*用于国际化（I18n）和本地化（L10n）的库。*

* [Aura.Intl](https://github.com/auraphp/Aura.Intl) - 提供国际化（I18N）工具，主要用于按区域设置进行面向软件包的消息翻译。
* [CakePHP I18n](https://github.com/cakephp/i18n) - 用于消息翻译以及日期和数字本地化的库。

### <a id="serverless"></a>无服务器

*用于帮助构建无服务器 Web 应用程序的库和工具。*

* [Bref](https://bref.sh/) - 在 AWS Lambda 上运行无服务器 PHP。
* [OpenWhisk](https://openwhisk.apache.org/) - 一个开源无服务器云平台。
* [Serverless Framework](https://www.serverless.com/framework) - 用于构建无服务器应用程序的开源框架。
* [Laravel Vapor](https://vapor.laravel.com/) - 基于 AWS 构建的 Laravel 无服务器部署平台。

### <a id="configuration"></a>配置

*用于配置的库和工具。*

* [PHP Dotenv](https://github.com/phpdotenv/phpdotenv) - 从 `.env` 文件解析并加载环境变量。
* [Symfony Dotenv](https://github.com/symfony/dotenv) - 从 `.env` 文件解析并加载环境变量。
* [Toml](https://github.com/php-collective/toml) - 一个 TOML 解析器和编码器，支持访问 AST 和错误恢复。

### <a id="llms"></a>大语言模型（LLM）

*用于处理大语言模型的库。*

* [Anthropic](https://github.com/mozex/anthropic-php) - 用于 Anthropic API 的 PHP 客户端，支持消息、流式传输、工具调用和批处理。
* [Anthropic for Laravel](https://github.com/mozex/anthropic-laravel) - Anthropic PHP 客户端的 Laravel 封装，提供 Facade、配置发布和测试替身。
* [Instructor for PHP](https://github.com/cognesy/instructor-php) - 在 PHP 中使用 LLM 生成结构化数据输出。
* [LLPhant](https://github.com/LLPhant/LLPhant) - 一个功能全面的 PHP 生成式 AI 框架，使用 OpenAI GPT 4 构建，灵感来自 Langchain。
* [OpenAI Client](https://github.com/openai-php/client) - OpenAI PHP 是一个功能强大的社区维护型 PHP API 客户端，可用于与 OpenAI API 交互。
* [OpenAI Client for Laravel](https://github.com/openai-php/laravel) - OpenAI PHP for Laravel 是一个功能强大的 PHP API 客户端，可用于与 OpenAI API 交互。
* [PHP Mistral AI SDK](https://github.com/SoftCreatR/php-mistral-ai-sdk) - 一个功能强大且易于使用的 Mistral AI API PHP SDK，可将先进的 AI 功能无缝集成到 PHP 项目中。

### <a id="third-party-apis"></a>第三方 API

*用于访问第三方 API 的库。*

* [Amazon Web Service SDK](https://github.com/aws/aws-sdk-php) - 官方 PHP AWS SDK 库。
* [AsyncAWS](https://async-aws.com/) - 非官方的异步 PHP AWS SDK。
* [Campaign Monitor](https://campaignmonitor.github.io/createsend-php/) - 官方 Campaign Monitor PHP 库。
* [Github](https://github.com/KnpLabs/php-github-api) - 用于与 Github API 交互的库。
* [Mailgun](https://github.com/mailgun/mailgun-php) - 官方 Mailgun PHP API。
* [Stripe](https://github.com/stripe/stripe-php) - 官方 Stripe PHP 库。
* [Twilio](https://github.com/twilio/twilio-php) - 官方 Twilio PHP REST API。

### <a id="extensions"></a>扩展

*用于帮助开发 PHP 扩展的库。*

* [PHP CPP](https://www.php-cpp.com/) - 用于开发 PHP 扩展的 C++ 库。
* [Zephir](https://github.com/zephir-lang/zephir) - 一种介于 PHP 和 C++ 之间的编译型语言，可用于开发 PHP 扩展。

### <a id="miscellaneous"></a>其他

*不属于上述类别的实用库或工具。*

* [Annotations](https://github.com/doctrine/annotations) - 注解库（Doctrine 的一部分）。
* [BotMan](https://github.com/botman/botman) - 与框架无关的 PHP 库，用于构建跨平台聊天机器人。
* [ClassPreloader](https://github.com/ClassPreloader/ClassPreloader) - 用于优化自动加载的库。
* [Ganesha](https://github.com/ackintosh/ganesha) - PHP 版熔断器模式实现。
* [Hprose-PHP](https://github.com/hprose/hprose-php) - 一种跨语言 RPC 实现。
* [Laravel Serializable Closure](https://github.com/laravel/serializable-closure) - 用于序列化闭包的库。
* [noCAPTCHA](https://github.com/ARCANEDEV/noCAPTCHA) - Google noCAPTCHA（reCAPTCHA）的辅助工具。
* [Pagerfanta](https://github.com/BabDev/Pagerfanta) - 一个分页库。
* [Safe](https://github.com/thecodingmachine/safe) - 将所有 PHP 函数重写为在发生错误时抛出异常，而不是返回 false。

# <a id="software"></a>软件

*用于创建开发环境的软件。*

### <a id="php-installation"></a>PHP 安装

*帮助在计算机上安装和管理 PHP 的工具。*

* [Brew PHP Switcher](https://github.com/philcook/brew-php-switcher) - Brew PHP 版本切换工具。
* [Homebrew](https://brew.sh/) - macOS 的包管理器。
* [PHP Brew](https://github.com/phpbrew/phpbrew) - PHP 版本管理器和安装工具。
* [PHP Build](https://github.com/php-build/php-build) - 另一个 PHP 版本安装工具。
* [Static PHP CLI](https://github.com/crazywhalecc/static-php-cli) - 构建或[下载](https://dl.static-php.dev/static-php-cli/) PHP CLI 和 FPM 的静态版本。

### <a id="development-environment"></a>开发环境

*用于创建和共享开发环境的软件和工具。*

* [Ansible](https://www.redhat.com/en/ansible-collaborative) - 一个极其简单的自动化编排框架。
* [DDEV](https://github.com/ddev/ddev) - 用于 PHP 的本地 Web 开发环境系统。
* [Docker](https://www.docker.com/) - 一个容器化平台。
* [Docker PHP Extension Installer](https://github.com/mlocati/docker-php-extension-installer) - 轻松在 Docker 容器中安装 PHP 扩展。
* [Docksal](https://github.com/docksal/docksal) - 基于 Docker 🐳 构建的统一 Web 开发环境，支持 macOS、Windows 和 Linux。
* [Expose](https://github.com/exposedev/expose) - 一个开源 PHP 隧道服务。
* [Lando](https://www.lando.dev/) - 一键式开发环境工具。
* [Laravel Homestead](https://laravel.com/framework/docs/master/homestead) - Laravel 的本地开发环境。
* [Laravel Herd](https://herd.laravel.com/windows) - 适用于 macOS 和 Windows 的一键式 PHP 开发环境。
* [Laradock](https://laradock.io/) - 基于 Docker 的完整 PHP 开发环境。
* [PHPMon](https://phpmon.app/) - 用于管理 PHP 安装的 macOS 菜单栏应用（兼容 [Laravel Valet](https://laravel.com/framework/docs/master/valet)）。
* [Puppet](https://www.puppet.com) - 服务器自动化框架及应用程序。
* [Solo](https://github.com/soloterm/solo) - 用于管理 Laravel 应用程序进程的终端应用程序。
* [Takeout](https://github.com/tighten/takeout) - 基于 Docker 的开发环境专用依赖管理工具。
* [Vagrant](https://developer.hashicorp.com/vagrant) - 一款便携式开发环境管理工具。

### <a id="virtual-machines"></a>虚拟机

*其他 PHP 虚拟机。*

* [Hack](https://hacklang.org/) - 用于 HHVM 的编程语言。
* [HHVM](https://github.com/meta/hhvm) - Facebook 为 PHP 开发的虚拟机、运行时和 JIT 编译器。
* [PeachPie](https://github.com/peachpiecompiler/peachpie) - 适用于.NET 和.NET Core 的 PHP 编译器和运行时。

### <a id="text-editors-and-ides"></a>文本编辑器与 IDE

*支持 PHP 的文本编辑器和集成开发环境（IDE）。*

* [Eclipse for PHP Developers](https://www.eclipse.org/downloads/) - 基于 Eclipse 平台的 PHP IDE。
* [Apache NetBeans](https://netbeans.apache.org/front/main/index.html) - 支持 PHP 和 HTML5 的 IDE。
* [PhpEd](https://www.nusphere.com/products/phped.htm) - 配备专业级商业调试器的 IDE。
* [PhpStorm](https://www.jetbrains.com/phpstorm/) - 商业 PHP IDE。
* [VS Code](https://code.visualstudio.com/) - 开源代码编辑器。

### <a id="web-applications"></a>Web 应用程序

*基于 Web 的应用程序和工具。*

* [3V4L](https://3v4l.org/) - 在线 PHP 和 HHVM Shell。
* [Adminer](https://www.adminer.org/en/) - 仅需一个 PHP 文件即可实现数据库管理。
* [Cachet](https://github.com/cachethq/cachet) - 开源状态页面系统。
* [Lychee](https://github.com/LycheeOrg/Lychee) - 易于使用且外观精美的照片管理系统。
* [Leantime](https://leantime.io) - 面向非专业项目管理人员的战略项目管理系统。
* [MailCatcher](https://github.com/sj26/mailcatcher) - 用于捕获和查看电子邮件的 Web 工具。
* [Mailpit](https://github.com/axllent/mailpit) - 面向开发者的电子邮件和 SMTP 测试工具。
* [phpMyAdmin](https://github.com/phpmyadmin/phpmyadmin) - 用于管理 MySQL/MariaDB 的 Web 界面。
* [PHP Queue](https://github.com/CoderKungfu/php-queue) - 用于管理队列后端的应用程序。
* [phpRedisAdmin](https://github.com/ErikDubbelboer/phpRedisAdmin) - 用于管理 [Redis](https://redis.io/) 数据库的简单 Web 界面。
* [PHPSandbox](https://phpsandbox.io) - 浏览器中的在线 PHP IDE。

### <a id="infrastructure"></a>基础设施

*用于提供 PHP 应用程序和服务的基础设施。*

* [appserver.io](https://github.com/appserver-io/appserver) - 使用 PHP 编写的多线程 PHP 应用服务器。
* [php-pm](https://github.com/php-pm/php-pm) - 面向 PHP 应用程序的进程管理器、性能增强工具和负载均衡器。
* [RoadRunner](https://github.com/roadrunner-server/roadrunner) - 高性能 PHP 应用服务器、负载均衡器和进程管理器。

# <a id="resources"></a>资源

用于提升 PHP 开发技能和知识水平的各类资源，例如书籍、网站和文章。

### <a id="php-websites"></a>PHP 相关网站

*实用的 PHP 相关网站。*

* [Nomad PHP](https://nomadphp.com/) - 在线 PHP 学习资源。
* [Laravel News](https://laravel-news.com/) - Laravel 官方博客。
* [PHP Annotated Monthly](https://blog.jetbrains.com/phpstorm/tag/php-annotated-monthly/) - 每月一期的 PHP 新闻摘要。
* [PHP FIG](https://www.php-fig.org/) - PHP 框架互操作性组织。
* [PHP Package Development Standards](https://php-pds.com/) - PHP 包开发标准。
* [PHP School](https://www.phpschool.io/) - 面向 PHP 的开源学习资源。
* [PHP The Right Way](https://phptherightway.com/) - PHP 最佳实践速查指南。
* [PHP UG](https://php.ug) - 帮助用户查找最近的 PHP 用户组（UG）的网站。
* [PHP Watch](https://php.watch/) - PHP 相关文章、新闻、即将推出的变更、RFC 等内容。
* [Unit Testing Tips](https://testing-tips.sarvendev.com/) - 通过 PHP 示例介绍单元测试技巧。

### <a id="php-books"></a>PHP 图书

*\*精彩的 PHP 相关图书。\**

* [Domain-Driven Design in PHP](https://leanpub.com/ddd-in-php) - 通过 PHP 编写的真实示例展示 DDD 架构风格。
* [Functional Programming in PHP](https://www.functionalphp.com/) - 一本介绍如何在 PHP 中应用函数式编程原则和技术的书籍。
* [Mastering Object-Orientated PHP](https://masteringobjectorientedphp.com/) - Brandon Savage 撰写的面向对象 PHP 指南。
* [PHP Cookbook](https://www.oreilly.com/library/view/php-cookbook/9781098121310/) - 本书提供各种代码示例，帮助你解决不同的编程问题。
* [Modernizing Legacy Applications in PHP](https://leanpub.com/mlaphp) - Paul M. Jones 撰写的关于如何对遗留 PHP 应用程序进行现代化改造的书籍。
* [Scaling PHP Applications](https://www.scalingphpbook.com) - Steve Corona 撰写的关于扩展 PHP 应用程序的电子书。
* [Securing PHP: Core Concepts](https://leanpub.com/securingphp-coreconcepts) - Chris Cornutt 撰写的关于 PHP 常见安全术语和实践的书籍。
* [Signaling PHP](https://leanpub.com/signalingphp) - Cal Evans 撰写的关于在 CLI 脚本中捕获 PCNTL 信号的书籍。
* [XML Parsing with PHP](https://www.phparch.com/books/xml-parsing-with-php/) - 本书介绍如何解析和验证 XML 文档、使用 XPath 表达式、处理命名空间，以及如何通过编程方式创建和修改 XML 文件。

### <a id="php-videos"></a>PHP 视频

*\*精彩的 PHP 相关视频。\**

* [Laracasts](https://laracasts.com) - 关于 Laravel、Vue JS 等技术的视频教程。
* [Laravel YouTube Channel](https://www.youtube.com/channel/UCfO2GiQwb-cwJTb1CuRSkwg) - Laravel 官方 YouTube 频道。
* [Program With Gio](https://www.youtube.com/playlist?list=PLr3d3QYzkw2xabQRUpcZ_IBk9W50M9pe-) - Gio 制作的 PHP 8 课程。
* [Programming with Anthony](https://www.youtube.com/playlist?list=PLM-218uGSX3DQ3KsB5NJnuOqPqc5CW2kW) - Anthony Ferrara 制作的视频系列。
* [SymfonyCasts](https://symfonycasts.com/) - 关于 PHP 和 Symfony 的视频教程和教学内容。

### <a id="php-conferences"></a>PHP 大会

*\*PHP 相关技术大会。\**

* [Laracon EU](https://www.youtube.com/@LaraconEU) - Laracon EU 是一场为期两天的活动，面向希望学习 Laravel 及相关技术，或希望与他人分享知识的参与者。
* [PHP\[TEK\]](https://phptek.io/) - 美国历史最悠久的 Web 开发者大会，重点关注 PHP 编程语言。
* [PHP UK Conference](https://www.youtube.com/user/phpukconference/videos) - PHP UK Conference 的视频合集。

### <a id="php-podcasts"></a>PHP 播客

*\*专注于 PHP 主题的播客。\**

* [Laravel News Podcast](https://podcast.laravel-news.com/) - Laravel News Podcast 为你带来有关 Laravel PHP 框架的最新新闻和活动资讯。
* [Mostly Technical](https://mostlytechnical.com/) - Mostly Technical 由 Ian Landsman 和 Aaron Francis 主持，围绕 Laravel、商业以及各种相关话题展开轻松而活跃的讨论。
* [No Compromises](https://show.nocompromises.io/) - 两位经验丰富的资深程序员，结合多年与 Laravel SaaS 团队合作的经验，探讨最佳实践。
* [North Meets South Web Podcast](https://www.northmeetssouth.audio/) - Jacob Bennett 和 Michael Dyrynda 克服 14.5 小时的时差，畅谈 Web 开发者的工作与生活。
* [Over Engineered](https://overengineered.fm/) - 一档以迷你系列形式呈现的播客，深入探讨那些无关紧要的编程问题。
* [PHP Internals News](https://phpinternals.news) - 一档介绍 PHP 内部机制的播客。
* [PHP Town Hall](https://phptownhall.com/) - Ben Edmunds 和 Phil Sturgeon 主持的一档轻松随意的 PHP 播客。
* [php\[podcast\] episodes from php\[architect\]](https://www.phparch.com/podcast/) - php\[architect] 的官方播客。php\[architect] 是业内领先的技术杂志和出版机构，专注于 PHP 和 Web 开发。
* [PHPUgly](https://www.phpugly.com/) - 几位工作过度的 PHP 开发者分享的各种闲谈。
* [The Laracasts Snippet](https://laracasts.simplecast.com) - The Laracasts Snippet 的每期节目都会分享一个关于 Web 开发某个方面的观点。
* [The Laravel Podcast](https://laravelpodcast.com/) - 讨论 Laravel 和 PHP 开发相关的新闻与话题。
* [The PHP Roundtable](https://phproundtable.com/) - The PHP Roundtable 是一个轻松的开发者交流节目，参与者会讨论 PHP 爱好者感兴趣的话题。

### <a id="php-newsletters"></a>PHP 新闻简报

*\*直接发送到你收件箱的 PHP 相关新闻。\**

* [PHP Weekly](https://www.phpweekly.com/) - 每周一期的 PHP 新闻简报。

### <a id="php-reading"></a>PHP 阅读资料

*\*PHP 相关的阅读材料。\**

* [php\[architect\]](https://www.phparch.com/magazine/) - 一本专注于 PHP 的月刊杂志。

### <a id="php-internals-reading"></a>PHP 内部机制阅读资料

*\*与 PHP 内部机制或性能相关的阅读材料。\**

* [PHP RFCs](https://wiki.php.net/rfc) - PHP RFC（征求意见稿）的官方发布平台。
* [Externals](https://externals.io/) - PHP 内部开发讨论。
* [PHP RFC Watch](https://github.com/beberlei/php-rfc-watch) - 追踪最新的 PHP [RFC](https://wiki.php.net/rfc)。
* [PHP Internals Book](https://www.phpinternalsbook.com/) - 一本关于 PHP 内部机制的在线书籍，由三位核心开发者撰写。
