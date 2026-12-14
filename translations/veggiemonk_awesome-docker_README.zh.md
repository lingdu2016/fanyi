# <a id="awesome-docker-awesome-track-awesome-listlast-commit"></a>Awesome Docker [![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)][sindresorhus] [![Track Awesome List](https://www.trackawesomelist.com/badge.svg)](https://www.trackawesomelist.com/veggiemonk/awesome-docker/)[![Last Commit](https://img.shields.io/github/last-commit/veggiemonk/awesome-docker)](https://github.com/veggiemonk/awesome-docker/commits/main)

> Docker 项目精选列表。

如果你想参与贡献，请先阅读 [CONTRIBUTING.md](https://github.com/veggiemonk/awesome-docker/blob/master/.github/CONTRIBUTING.md)。
如果此列表不够完整，欢迎贡献内容，让它更加完善。
如果你发现此处的某个链接已经不再适合收录，可以提交 \[Pull Request]\[editreadme] 来改进此文件。感谢你的参与！

**该项目必须是为 Docker 开发的，而不仅仅是使用 Docker。**

> 经验法则：如果移除 Docker 集成并不会影响项目的核心价值，那么它就不应该出现在此列表中。

本列表的创建者和维护者不会因接受任何贡献者提交的更改而获得任何形式的报酬。
本页面并非任何形式的官方 Docker 产品。
它只是一个项目链接列表，由志愿者维护。
欢迎所有人参与贡献。
本仓库旨在收录开源项目，而非用于商业宣传。

> Docker 是一个开放平台，供开发人员和系统管理员构建、交付和运行分布式应用程序。Docker 由 Docker Engine（一个便携、轻量级的运行时和打包工具）以及 Docker Hub（一个用于共享应用程序和自动化工作流的云服务）组成。Docker 使应用程序能够通过组件快速组装，并消除开发、QA 和生产环境之间的障碍。因此，IT 团队可以更快地交付应用程序，并在笔记本电脑、数据中心 VM 和任何云平台上运行完全相同、无需修改的应用程序。

*来源：* [什么是 Docker](https://www.docker.com/why-docker/)

# <a id="contents"></a>目录&#x20;

* [项目](#projects)
  * [引擎与运行时](#engine--runtime)
  * [构建镜像](#building-images)
    * [构建工具](#builder)
    * [基础镜像](#base-images)
    * [Dockerfile](#dockerfile)
    * [代码检查工具](#linter)
  * [镜像生命周期](#image-lifecycle)
    * [镜像仓库](#registry)
    * [镜像仓库 CLI](#registry-cli)
    * [镜像扫描与 SBOM](#image-scanning--sbom)
    * [供应链](#supply-chain)
  * [运行容器](#running-containers)
    * [组合](#composition)
    * [编排](#orchestration)
    * [部署与平台](#deployment--platforms)
    * [垃圾回收](#garbage-collection)
  * [网络与代理](#networking--proxies)
    * [网络](#networking)
    * [反向代理](#reverse-proxy)
  * [存储与数据](#storage--data)
  * [可观测性](#observability)
  * [安全](#security)
  * [用户界面](#user-interfaces)
    * [桌面端](#desktop)
    * [终端](#terminal)
    * [Web](#web)
    * [IDE 集成](#ide-integrations)
  * [开发工作流](#developer-workflow)
    * [API 客户端](#api-client)
    * [CI/CD](#cicd)
    * [开发环境](#development-environment)
    * [无服务器](#serverless)
    * [测试](#testing)
    * [封装工具](#wrappers)
  * [容器内工具](#in-container-tooling)
* [学习资源](#learning-resources)
  * [从哪里开始](#where-to-start)
  * [从哪里开始（Windows）](#where-to-start-windows)
  * [书籍与教程](#books--tutorials)
  * [Awesome 列表](#awesome-lists)
  * [演示与示例](#demos-and-examples)
  * [实用技巧](#good-tips)
  * [Raspberry Pi 与 ARM](#raspberry-pi--arm)
  * [安全相关文章](#security-articles)
  * [视频](#videos)
  * [社区和线下聚会](#communities-and-meetups)
    * [巴西语](#brazilian)
    * [英语](#english)
    * [俄语](#russian)
    * [西班牙语](#spanish)
* [Star 数量随时间的变化](#stargazers-over-time)

# <a id="projects"></a>项目

## <a id="official-projects"></a>官方项目

* [Moby](https://github.com/moby/moby)
* [Docker Hub](https://hub.docker.com)
* [Docker Compose](https://github.com/docker/compose/) - 使用 Docker 定义和运行多容器应用程序。
* \[Docker Registry]\[distribution] - 用于打包、传输、存储和分发内容的 Docker 工具集。

## <a id="engine--runtime"></a>引擎与运行时

* [colima](https://github.com/abiosoft/colima) - 只需最少的配置，即可在 macOS（和 Linux）上运行容器运行时。
* [containerd](https://github.com/containerd/containerd) - 一个开放且可靠的容器运行时。
* [cri-o](https://github.com/cri-o/cri-o) - 基于 Open Container Initiative 实现的 Kubernetes 容器运行时接口。
* [gVisor](https://github.com/google/gvisor) - 面向容器的应用程序内核。
* [lxc](https://github.com/lxc/lxc) - LXC - Linux 容器。
* [Mocker](https://github.com/us/mocker) - 基于 Apple 的 Containerization 框架构建的 macOS Docker 兼容容器 CLI。
* [podman](https://github.com/containers/libpod) - Libpod 是一个用于创建容器 Pod 的库，也是 Podman 项目的所在地。
* [runc](https://github.com/opencontainers/runc) - 根据 OCI 规范创建和运行容器的 CLI 工具。
* [runtime-tools](https://github.com/opencontainers/runtime-tools) - Oci-runtime-tool 是一组用于处理 OCI 运行时规范的工具。
* [youki](https://github.com/youki-dev/youki) - 使用 Rust 编写的容器运行时，实现了 OCI 运行时规范。

## <a id="building-images"></a>构建镜像

### <a id="builder"></a>构建工具

旨在帮助或简化**新**镜像构建过程的应用程序。

* [ansible-bender](https://github.com/ansible-community/ansible-bender) - 使用 `ansible` 和 `buildah` 的工具。
* [apko](https://github.com/chainguard-dev/apko) - 根据 apk 软件包声明式构建 OCI 镜像；设计上支持可复现构建。
* [buildah](https://github.com/containers/buildah) - 用于简化 OCI 镜像构建的工具。
* [BuildKit](https://github.com/moby/buildkit) - 支持并发构建、缓存高效且不依赖 Dockerfile 的构建工具集。
* [buildx](https://github.com/docker/buildx) - Docker 官方 CLI 插件，基于 BuildKit 支持多平台构建。
* [cekit](https://github.com/cekit/cekit) - OpenShift 使用的工具，可通过不同的构建引擎构建基础镜像。
* [dlayer](https://github.com/orisano/dlayer) - Docker 镜像层分析工具。
* [docker-companion](https://github.com/mudler/docker-companion) - 使用 Golang 编写的命令行工具，用于合并和解包 Docker 镜像。
* [docker-repack](https://github.com/orf/docker-repack) - 将 Docker 镜像重新打包为更小、更高效的版本，从而显著缩短镜像拉取时间。
* [DockerSlim](https://github.com/docker-slim/docker-slim) 可精简体积庞大的 Docker 镜像，生成尽可能小的镜像。
* [earthly](https://github.com/earthly/earthly) - 采用 Dockerfile 与 Makefile 相结合的语法，实现容器化构建自动化。
* [essex](https://github.com/utensils/essex) - Docker 项目的基础模板：Essex 是一个使用 bash 编写的 CLI 工具，可快速创建整洁、统一的 Docker 项目，并通过 Makefile 驱动工作流。
* [HPC Container Maker](https://github.com/NVIDIA/hpc-container-maker) - 根据高级 Python 配方生成 Dockerfile，其中包含高性能计算组件的构建模块。
* [img](https://github.com/genuinetools/img) - 独立运行、无需守护进程且无需特权的 Dockerfile 和 OCI 兼容容器镜像构建工具。
* [ko](https://github.com/ko-build/ko) - 无需 Dockerfile，即可将 Go 应用程序构建并部署为容器镜像。
* [nix2container](https://github.com/nlewo/nix2container) - 使用 Nix 构建 OCI 镜像，无需通过 `docker load` 进行来回转换。
* [packer](https://developer.hashicorp.com/packer/integrations/hashicorp/docker/latest/components/builder/docker) - HashiCorp 提供的机器镜像构建工具，可构建包括 Docker 镜像在内的各种机器镜像，并集成 Chef、Puppet 和 Ansible 等配置管理工具。
* [Production-Ready Python Containers](https://pythonspeed.com/products/pythoncontainer/) - \:yen: 用于创建可投入生产环境的 Python 应用程序 Docker 镜像的模板。
* [RAUDI](https://github.com/cybersecsi/RAUDI) - 当第三方软件发布新版本、更新或提交时，自动更新相应的 Docker 镜像，并可选择将其推送到 Docker Hub。
* [runlike](https://github.com/lavie/runlike) - 根据正在运行的容器生成 `docker run` 命令及其选项。
* [Whaler](https://github.com/P3GLEG/Whaler) - 将 Docker 镜像反向转换为 Dockerfile 的工具。

### <a id="base-images"></a>基础镜像

精简、经过安全加固或针对特定用途构建的容器基础镜像。

* [Chainguard Images](https://github.com/chainguard-images/images) - 基于 Wolfi 构建的精简容器镜像，经过签名并附带 SBOM 证明。
* [distroless](https://github.com/GoogleContainerTools/distroless) - 专注于特定编程语言的 Docker 镜像，不包含操作系统。
* [melange](https://github.com/chainguard-dev/melange) - 根据声明式 YAML 构建 apk 软件包，供 apko 使用。
* [nginx-lua](https://github.com/fabiocicerchia/nginx-lua) - 在六种基础发行版（Alma、Alpine、Amazon、Debian、Fedora、Ubuntu）上提供最新版本的 Nginx 和 LuaJIT。
* [pglayers](https://github.com/pglayers/pglayers) - 将预构建的 PostgreSQL 扩展作为可组合的 Docker 镜像层提供。包含 50 多个扩展，以及可直接使用的组合镜像（完整版、兼容 Azure 的版本）。
* [Wolfi](https://github.com/wolfi-dev/os) - 专为容器设计的非发行版 Linux；基于 glibc，提供签名和每日生成的 SBOM。

### <a id="dockerfile"></a>Dockerfile

* [Dockerfile Generator](https://github.com/ozankasikci/dockerfile-generator) `dfg` 既是一个 Go 库，也是一个可执行程序，能够通过多种输入方式生成有效的 Dockerfile。
* [Dockershelf](https://github.com/Dockershelf/dockershelf) - 用于收集通用、高效且精简的 Docker 配方的仓库。镜像每天通过 Travis 定时任务进行更新、测试和发布。
* [Dofigen](https://github.com/lenra-io/dofigen) - 使用简化的 YAML 或 JSON 格式描述来生成 Dockerfile 的工具。
* [Trsuted Builds](https://dockerfile.github.io/) - 可信自动化 Docker 构建。Dockerfile Project 维护一个中央仓库，收录各种可在 Docker 容器中运行的热门开源软件服务的 Dockerfile。

### <a id="linter"></a>代码检查工具

* [Dockadvisor](https://github.com/deckrun/dockadvisor) - 轻量级 Dockerfile 代码检查工具，提供 60 多条规则、质量评分和安全检查。
* [docker-image-size-limit](https://github.com/wemake-services/docker-image-size-limit) - 用于监控 Docker 镜像大小的工具。
* [Hadolint](https://github.com/hadolint/hadolint) - Dockerfile 代码检查工具，可检查最佳实践和常见错误，还能检查 `RUN` 指令中编写的 bash 脚本。

## <a id="image-lifecycle"></a>镜像生命周期

### <a id="registry"></a>镜像仓库

用于安全存储 Docker 镜像的服务。

* [Amazon Elastic Container Registry](https://aws.amazon.com/ecr/) - \:yen: Amazon Elastic Container Registry (ECR) 是一项全托管的 Docker 容器镜像仓库服务，让开发人员能够轻松存储、管理和部署 Docker 容器镜像。
* [Azure Container Registry](https://azure.microsoft.com/en-us/products/container-registry/#overview) - \:yen: 将 Docker 私有镜像仓库作为 Azure 的一等资源进行管理。
* [Cloudsmith](https://cloudsmith.com/product/formats/docker-registry) - \:yen: 全托管的软件包管理 SaaS 服务，原生支持公共和私有 Docker 镜像仓库，以及许多其他格式（包括 Kubernetes 生态系统中的 Helm Charts）。提供丰富的免费套餐，并且对开源项目完全免费。
* [Container Registry Service](https://container-registry.com/) - \:yen: 基于 Harbor 的容器管理即服务解决方案，面向团队和组织。免费套餐为私有仓库提供 1 GB 存储空间。
* [Cycle.io](https://cycle.io/) - \:yen: 裸机容器托管服务。
* [DigitalOcean](https://www.digitalocean.com/products/container-registry) - \:yen: DigitalOcean 容器镜像仓库服务。
* 由 Docker Inc. 提供的 [Docker Hub](https://hub.docker.com/)。
* \[Docker Registry v2]\[distribution] - 用于打包、传输、存储和分发内容的 Docker 工具集。
* [Dragonfly](https://github.com/dragonflyoss/Dragonfly2) - 基于 P2P 技术提供高效、稳定且安全的文件分发和镜像加速服务。
* [GCP Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs) - \:yen: 在 Google Cloud Platform 上快速、安全地存储私有 Docker 镜像。
* [Gitea Container Registry](https://docs.gitea.com/usage/packages/container) - Gitea 内置的 Docker 镜像仓库，适合私有的小规模镜像托管。
* [GitHub Container Registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) - GitHub 提供的 Docker 镜像存储和管理解决方案，与 GitHub Actions 深度集成。
* [GitLab Container Registry](https://docs.gitlab.com/user/packages/container_registry/) - 专注于在 GitLab CI 中使用镜像的镜像仓库服务。
* [Granite Registry](https://granite.so/products/docker-registry) - \:yen: 将私有 Docker 镜像与拉取这些镜像的工作负载一同存储，并提供具有范围限制的只读和读写密钥。
* [Harbor](https://github.com/goharbor/harbor) 一个开源、可信的云原生镜像仓库项目，用于存储、签名和扫描内容。支持复制、用户管理、访问控制和活动审计。
* [JFrog Artifactory](https://jfrog.com/artifactory/) - \:yen: 制品仓库管理器，也可用作私有 Docker 镜像仓库。
* [kontain.me](https://github.com/imjasonh/kontain.me) - 按需构建并提供镜像的容器镜像仓库，在镜像被拉取时自动构建并提供相应镜像。
* [Kraken](https://github.com/uber/kraken) - Uber 提供的高可扩展性 P2P Docker 镜像仓库，能够在数秒内分发 TB 级数据。
* [NORA](https://github.com/getnora-io/nora) - 轻量级多协议制品仓库，通过单个 32 MB 二进制文件支持 Docker、Maven、npm、Cargo 和 PyPI。提供拉取缓存、Web UI、Prometheus 指标和 RBAC 身份验证。
* [nscr](https://github.com/jhstatewide/nscr) - 轻量、独立且易于运行和维护的容器镜像仓库。
* [Quay.io](https://quay.io/) - \:yen: 用于安全托管私有 Docker 仓库的服务。
* [Registryo](https://github.com/inmagik/registryo) - 为本地部署的 Docker 镜像仓库提供基于 UI 和令牌的身份验证服务器。
* [RepoFlow](https://www.repoflow.io) - 简单易用的软件包管理平台，除 Docker 外，还支持 PyPI、Maven、npm 和 Helm 等格式。提供智能搜索、内置 Docker 镜像扫描功能，并为自托管和云端使用提供优质的免费选项。
* [Sonatype Nexus Repository](https://www.sonatype.com/products/sonatype-nexus-repository) - 管理整个软件供应链中的二进制文件和构建制品。

### <a id="registry-cli"></a>镜像仓库 CLI

用于检查、复制和操作 OCI/Docker 镜像仓库中镜像的无守护进程命令行工具。

* [crane](https://github.com/google/go-containerregistry/tree/main/cmd/crane) - 来自 `go-containerregistry` 的轻量级 CLI，用于操作镜像仓库中的镜像。
* [go-containerregistry](https://github.com/google/go-containerregistry) - 用于操作容器镜像仓库的 Go 库和 CLI 工具（`crane`、`gcrane`、`registry`）。
* [oras](https://github.com/oras-project/oras) - 向任意 OCI 镜像仓库推送和拉取各种 OCI 制品。
* [regctl](https://github.com/regclient/regclient) - 无守护进程的镜像仓库客户端；支持复制、检查、修改和签署 OCI 镜像。
* [skopeo](https://github.com/containers/skopeo) - 用于操作远程镜像仓库：获取信息、复制镜像和签署内容。

### <a id="image-scanning--sbom"></a>镜像扫描与 SBOM

镜像漏洞扫描工具、SBOM 生成器和摘要锁定工具。商业条目标记为 `:yen:`。

* [Anchor](https://github.com/SongStitch/anchor/) - 通过在 Dockerfile 中固定依赖项，确保构建可重现的工具。
* [Anchor Enterprise](https://anchore.com/) - \:yen: 分析镜像中的 CVE 漏洞，并根据自定义安全策略进行评估。
* [BomLens](https://github.com/sktelecom/bomlens) - 将容器镜像（以及源代码、二进制文件和固件）扫描并生成 CycloneDX SBOM，同时提供漏洞、许可证和声明报告。以单个 Docker 镜像形式提供，并附带 Web UI。
* [Clair](https://github.com/quay/clair) - Clair 是一个开源项目，用于对 appc 和 Docker 容器进行静态漏洞分析。
* [Docker Scout](https://github.com/docker/scout-cli) - Docker 官方 CLI 工具，用于生成 SBOM、分析漏洞和评估策略。
* [Grype](https://github.com/anchore/grype) - 用于扫描容器镜像、文件系统和 SBOM 的漏洞扫描器。
* [oscap-docker](https://github.com/OpenSCAP/openscap) - OpenSCAP 提供了 oscap-docker 工具，用于扫描 Docker 容器和镜像。
* [pindock](https://github.com/deadnews/pindock) - 在 Dockerfile 和 Compose 文件中固定并更新 Docker 镜像摘要。
* [Syft](https://github.com/anchore/syft) - 用于从容器镜像和文件系统生成软件物料清单（SBOM）的 CLI 工具和库。
* [Trivy](https://github.com/aquasecurity/trivy) - Aqua Security 推出的开源容器漏洞扫描器，简单且功能全面（适用于 CI）。

### <a id="supply-chain"></a>供应链

容器镜像的签名、证明和来源信息。

* [cosign](https://github.com/sigstore/cosign) - 用于 OCI 工件的容器签名、验证和透明日志。
* [in-toto](https://github.com/in-toto/in-toto) - 供应链证明框架，是 SLSA 和 cosign 来源证明机制的基础。
* [policy-controller](https://github.com/sigstore/policy-controller) - Kubernetes 准入控制器，用于强制验证容器镜像上的 cosign 签名。
* [witness](https://github.com/in-toto/witness) - 在整个构建流水线中生成并验证 in-toto 证明。

## <a id="running-containers"></a>运行容器

### <a id="composition"></a>组合

* [Composerize](https://github.com/magicmark/composerize) - 将 docker run 命令转换为 docker-compose 文件。
* [ctk](https://github.com/ctk-hq/ctk) - 用于容器化工作负载的可视化编排工具。
* [kompose](https://github.com/kubernetes/kompose) - 将 Docker Compose 转换为 Kubernetes。
* [plash](https://github.com/ihucos/plash) - 容器运行和构建引擎，可在 Docker 内部运行。
* [podman-compose](https://github.com/containers/podman-compose) - 使用 podman 运行 docker-compose.yml 的脚本。
* [Smalte](https://github.com/roquie/smalte) – 为 Docker 容器中需要静态配置的应用程序提供动态配置功能。

### <a id="orchestration"></a>编排

* [CloudSlang](https://github.com/CloudSlang/cloud-slang) - CloudSlang 是一个工作流引擎，用于创建 Docker 流程自动化任务。
* [docker rollout](https://github.com/Wowu/docker-rollout) - 为 Docker Compose 服务提供零停机时间部署。
* [Kubernetes](https://github.com/kubernetes/kubernetes) - Google 推出的开源 Docker 容器编排系统。
* [Mesos](https://github.com/apache/mesos) - 用于容器、虚拟机和物理主机的资源与作业调度器。
* [Nebula](https://github.com/nebula-orchestrator) - 一款 Docker 编排工具，专为管理大规模分布式集群而设计。
* [Nomad](https://github.com/hashicorp/nomad) - 轻松部署任意规模的应用程序。这是一款分布式、高可用且支持数据中心感知的调度器。
* [Rancher](https://github.com/rancher/rancher) - 一个开源项目，提供完整的平台，用于在生产环境中运行 Docker。
* [Swarm-cronjob](https://github.com/crazy-max/swarm-cronjob) - 在 Swarm 上按时间计划创建作业。

### <a id="deployment--platforms"></a>部署与平台

自托管和托管式云平台（PaaS/CaaS、部署自动化）。商业产品以 `:yen:` 标记。

* [Amazon ECS](https://aws.amazon.com/ecs/) - \:yen: EC2 上支持 Docker 容器的管理服务。
* [Appfleet](https://appfleet.com/) - \:yen: 用于在全球范围内部署和管理容器化服务的边缘平台；将流量路由到最近的位置，以降低延迟。
* [Azure AKS](https://azure.microsoft.com/en-us/products/kubernetes-service/) - \:yen: 完全托管的 Kubernetes 容器编排服务。
* [blackfish](https://gitlab.com/blackfish/blackfish) - 用于构建开发和生产环境 Swarm 集群的 CoreOS 虚拟机。
* [BosnD](https://gitlab.com/n0r1sk/bosnd) - BosnD（船长守护进程）是一款动态配置文件编写器和服务重载工具，适用于动态变化的容器环境。
* [caprover](https://github.com/caprover/caprover) - \[原名 CaptainDuckDuck] 自动化、可扩展的 Web 服务器套件（自动化 Docker + nginx），可视为增强版 Heroku。
* [Cloud 66](https://www.cloud66.com) - \:yen: 全栈托管式容器管理服务。
* [Cloud Run Compose](https://docs.cloud.google.com/run/docs/deploy-run-compose) - \:yen: 直接将 `docker-compose.yaml` 文件部署到 Google Cloud Run，作为托管服务运行。
* [Convox Rack](https://github.com/convox/rack) - Convox Rack 是一个开源 PaaS，基于专业的基础设施自动化技术和 DevOps 最佳实践构建。
* [docker-to-iac](https://github.com/deploystackio/docker-to-iac) - 将 docker run 和 commit 命令转换为适用于 AWS、Render.com 和 DigitalOcean 的基础设施即代码模板。
* [doco-cd](https://github.com/kimdre/doco-cd) - 轻量级 GitOps 和持续部署工具，通过轮询和 Webhook 部署 Docker Compose 项目和 Swarm 堆栈。
* [Dokku](https://github.com/dokku/dokku) - 基于 Docker 的迷你版 Heroku，帮助你构建应用程序并管理其整个生命周期。
* [Exoframe](https://github.com/exoframejs/exoframe) - 一款自托管工具，可通过单条命令轻松使用 Docker 部署应用程序。
* [Giant Swarm](https://www.giantswarm.io/) - \:yen: 简洁的微服务基础设施，可在几秒钟内完成容器部署。
* [Google Container Engine](https://docs.cloud.google.com/kubernetes-engine/docs) - \:yen: 由 \[Kubernetes]\[kubernetes] 提供支持的 Google Cloud Computing Docker 容器服务。
* [Grafeas](https://github.com/grafeas/grafeas) - 用于容器元数据的通用 API，涵盖从镜像和构建详情到安全漏洞等信息。
* [Mesosphere DC/OS Platform](https://d2iq.com/products/dcos) - \:yen: 基于 Apache Mesos 构建的数据与容器集成平台。
* [OpenRun](https://github.com/openrundev/openrun) - 使用 Docker 或 Kubernetes 构建、部署、代理和验证 Web 应用，并支持自动暂停。
* \[OpenShift]\[openshift] - 由 [Red Hat](https://www.redhat.com/en) 构建的开源 PaaS，基于 \[Kubernetes]\[kubernetes]，针对 Docker 化应用的开发和部署进行了优化。
* [Red Hat OpenShift Dedicated](https://www.redhat.com/en/technologies/cloud-computing/openshift/dedicated) - \:yen: 在 Amazon Web Services 和 Google Cloud 上提供的完全托管式 Red Hat® OpenShift® 服务。
* [swarm-ansible](https://github.com/LombardiDaniel/swarm-ansible?tab=readme-ov-file) - Swarm-Ansible 使用 ansible 快速搭建可用于生产环境的 Swarm 集群。附带 CI 自动化工具、监控辅助工具，以及预配置了 SSL 证书和简单身份验证的 traefik。还包含私有镜像仓库等功能。
* [SwarmManagement](https://github.com/hansehe/SwarmManagement) - Swarm Management 是一个通过 pip 安装的 Python 应用程序。它只需配置一个 YAML 文件，即可轻松管理 Docker Swarm，指定要部署的堆栈以及要创建的网络、配置或密钥。
* [Triton](https://www.joyent.com/) - \:yen: 弹性容器原生基础设施。
* [Tsuru](https://github.com/tsuru/tsuru) - Tsuru 是一款可扩展的开源平台即服务（PaaS）软件。
* [werf](https://github.com/werf/werf) - Werf 是一款 CI/CD 工具，可高效构建 Docker 镜像，并通过 GitOps 将其部署到 Kubernetes。

### <a id="garbage-collection"></a>垃圾回收

* [docker-custodian](https://github.com/Yelp/docker-custodian) - 保持 Docker 主机整洁。
* [Docuum](https://github.com/stepchowfun/docuum) - 根据最近最少使用（LRU）策略清理 Docker 镜像。

## <a id="networking--proxies"></a>网络与代理

### <a id="networking"></a>网络

容器网络、覆盖网络、DNS/服务发现桥接工具。

* \[Calico]\[calico] - Calico 是一个纯三层虚拟网络，允许分布在多个 Docker 主机上的容器相互通信。
* [docker-dns](https://github.com/bytesharky/docker-dns) - 轻量级 Docker 容器 DNS 转发器，可在主机上解析带有自定义后缀（例如 `.docker`）的容器名称，从而简化服务发现。
* [Flannel](https://github.com/coreos/flannel/) - Flannel 是一个虚拟网络，为每台主机分配一个子网，供容器运行时使用。
* [netshoot](https://github.com/nicolaka/netshoot) - netshoot 容器提供了一套功能强大的网络工具，可帮助排查 Docker 网络问题。
* [Pipework](https://github.com/jpetazzo/pipework) - 面向 Linux 容器的软件定义网络（SDN）工具。Pipework 既支持普通的 LXC 容器，也支持强大的 Docker。
* [registrator](https://github.com/gliderlabs/registrator) - Docker 服务注册桥接工具。

### <a id="reverse-proxy"></a>反向代理

支持容器感知的反向代理、Ingress，以及具备自动发现功能的 TLS 终止前端。

* [BunkerWeb](https://github.com/bunkerity/bunkerweb) - 开源的新一代 Web 应用防火墙（WAF）。
* [caddy-docker-proxy](https://github.com/lucaslorentz/caddy-docker-proxy) - 基于 Caddy 的反向代理，通过服务或容器标签进行配置。
* [caddy-docker-upstreams](https://github.com/invzhi/caddy-docker-upstreams) - Caddy 的 Docker 上游模块，通过容器标签进行配置。
* [Docker Dnsmasq Updater](https://github.com/moonbuggy/docker-dnsmasq-updater) - 使用 Docker 容器主机名更新远程 dnsmasq 服务器。
* [docker-flow-proxy](https://github.com/docker-flow/docker-flow-proxy) - 每当部署新服务或调整服务规模时，都会自动重新配置代理。
* [Let's Encrypt Nginx-proxy Companion](https://github.com/nginx-proxy/docker-letsencrypt-nginx-proxy-companion) - nginx-proxy 的轻量级配套容器，可自动创建和续期 Let's Encrypt 证书。
* [mesh-router](https://github.com/Yundera/mesh-router) - 为 Docker 容器提供免费的域名（nsl.sh）和自动 HTTPS 路由。使用 Wireguard VPN 在不同网络之间安全地路由子域名请求。非常适合自托管 NAS 和云部署场景。
* [Nginx Proxy Manager](https://github.com/jc21/nginx-proxy-manager) - 提供美观的 Web 界面，用于通过 SSL 代理基于 Web 的服务。
* \[nginx-proxy]\[nginxproxy] - 使用 docker-gen 为 Docker 容器自动配置 nginx 代理。
* [OpenResty Manager](https://github.com/Safe3/openresty-manager) - 一款易于使用、功能强大且界面美观的 OpenResty Manager（Nginx 增强版），是 OpenResty Edge 的开源替代方案。
* [Swarm Router](https://github.com/flavioaiello/swarm-router) - 一款适用于 Docker Swarm 模式、基于服务名称进行路由的零配置路由器，采用了全新且更安全的设计方案。
* [Træfɪk](https://github.com/containous/traefik) - 适用于 Docker、Mesos、Consul 和 Etcd 的自动化反向代理和负载均衡器。

## <a id="storage--data"></a>存储与数据

* [Docker Volume Backup](https://github.com/offen/docker-volume-backup) 在本地或任何兼容 S3 的存储中备份 Docker 卷。
* [Label Backup](https://github.com/resulgg/label-backup) - 轻量级的 Docker 感知型备份代理，可根据 Docker 标签自动发现并备份容器化数据库（PostgreSQL、MySQL、MongoDB、Redis）。支持本地存储和兼容 S3 的目标存储，并可通过 cron 表达式灵活设置备份计划。
* [Netshare](https://github.com/ContainX/docker-volume-netshare) Docker NFS、AWS EFS、Ceph 和 Samba/CIFS 卷插件。
* [portworx](https://portworx.com) - \:yen: 用于持久化、共享和复制卷的去中心化存储解决方案。
* [quobyte](https://www.quobyte.com/) - \:yen: 配备 Docker 卷驱动程序的完全容错分布式文件系统。
* [resq](https://github.com/mashb1t/resq) - 基于 Restic 的 Docker 备份工具，可备份卷、数据库和.env 文件，无论是否停止容器均可使用。支持本地存储、SSH 和任何兼容 S3 的存储。
* [REX-Ray](https://github.com/rexray/rexray) 提供与供应商无关的存储编排引擎。其主要设计目标是为 Docker、Kubernetes 和 Mesos 提供持久化存储。

## <a id="observability"></a>可观测性

监控 Docker 主机、容器及其内部运行的服务。涵盖自托管和 SaaS 解决方案；商业产品以 `:yen:` 标记。

* [ADRG](https://github.com/jaldertech/adrg) - 使用 cgroups v2 管理系统负载的动态 Docker 资源调节器。
* [AppDynamics](https://github.com/Appdynamics/docker-monitoring-extension) - \:yen: Docker 监控扩展，可通过 Unix Socket 或 TCP 从 Docker Remote API 收集指标。
* [Autoheal](https://github.com/willfarrell/docker-autoheal) - 自动监控并重启运行状态异常的 Docker 容器。
* [Better Stack](https://betterstack.com/community/guides/scaling-docker/) - \:yen: 兼容 Docker 的可观测性技术栈，为容器化应用提供日志聚合和运行时间监控。
* [cAdvisor](https://github.com/google/cadvisor) - 分析运行中容器的资源使用情况和性能特征。
* [Datadog](https://www.datadoghq.com/) - \:yen: 全栈监控服务，原生支持 Docker、Kubernetes 和 Mesos。
* [DLIA](https://github.com/zorak1103/dlia) - DLIA 是一款由 AI 驱动的 Docker 日志监控代理，利用大语言模型（LLM）智能分析容器日志、检测异常，并持续提供上下文洞察。
* [docker-exporter](https://github.com/dlepaux/docker-exporter) - 使用 Rust 编写的轻量级 Prometheus 导出器，用于收集 Docker 容器指标。在 ARM64（Raspberry Pi 5）上可正确计算 cgroup v2 内存工作集，以非 root 用户身份运行，并使用只读套接字，空闲时内存占用约为 7 MiB。
* [Docker-Sentinel](https://github.com/Will-Luck/Docker-Sentinel) - 自动更新容器，支持针对每个容器设置策略、安全回滚和实时 Web 控制面板。
* [DockProbe](https://github.com/deep-on/dockprobe) - 运行于单个容器中的轻量级 Docker 监控仪表板。提供实时指标、6 条异常检测规则、Telegram 告警和 16 项自动化安全扫描。无需配置，内存占用约为 50 MB。
* [DockProc](https://gitlab.com/n0r1sk/dockproc) - 在进程级别监控容器的 I/O。
* [dockprom](https://github.com/stefanprodan/dockprom) - 使用 Prometheus、Grafana、cAdvisor、NodeExporter 和 AlertManager 监控 Docker 主机和容器。
* [Doku](https://github.com/amerkurev/doku) - Doku 是一款简单的 Web 应用程序，可用于监控 Docker 磁盘使用情况。
* [Dozzle](https://github.com/veggiemonk/awesome-docker/blob/master/dozzle) - 通过浏览器或移动设备实时监控容器日志。
* [Drydock](https://github.com/CodesWhat/drydock) - 容器更新监控工具，提供 Web 仪表板、23 个镜像仓库提供商、20 种通知触发条件，以及分布式代理架构。
* [Dynatrace](https://docs.dynatrace.com/docs/observe/infrastructure-observability/container-platform-monitoring) - \:yen: 无需安装代理或修改 Run 命令，即可监控容器化应用程序。
* [Grafana Docker Dashboard Template](https://grafana.com/grafana/dashboards/179-docker-prometheus-monitoring/) - 适用于 Docker、Grafana 和 Prometheus 技术栈的仪表板模板。
* [groundcover](https://www.groundcover.com/) - \:yen: 通过 eBPF 主机传感器监控 Docker 容器，提供日志、指标、链路追踪和 APM，并部署在用户自己的云环境中（BYOC）。
* [InfraCanvas](https://github.com/bytestrix/InfraCanvas) - 实时可视化展示任意 Linux 服务器上的容器、Pod、卷和网络拓扑。采用单一二进制文件，并通过 WebSocket 提供实时更新。
* [Maintenant](https://github.com/kolapsis/maintenant) - 面向 Docker 和 Kubernetes 的自动发现式基础设施监控工具。通过标签自动检测容器，并提供端点监控、心跳检测、TLS 证书监控、资源指标、更新情报和内置状态页面。采用内嵌 SPA 的单一二进制文件。
* [metriclens](https://github.com/tyshkovskii/metriclens) - 自动发现 Docker Compose 服务中的 Prometheus 指标端点，并通过本地 Web UI 将其可视化。
* [Middleware](https://middleware.io/) - \:yen: 通过统一的可观测性平台监控 Docker 主机、容器、日志和应用程序性能。
* [Site24x7](https://www.site24x7.com/docker-monitoring.html) - \:yen: 面向 DevOps 和 IT 的 Docker 监控服务，采用 SaaS 按主机付费模式。
* [Sysdig Monitor](https://www.sysdig.com/products/monitor) - \:yen: 基于软件或 SaaS 的服务，通过系统调用监控容器、发送告警并排查问题；提供针对 Docker 和 Kubernetes 的容器专属功能。
* [Wiremap](https://github.com/codeofmario/wiremap) - 一款自托管的 Docker 网络拓扑可视化工具，提供实时日志流、实时统计信息、内嵌终端和容器检查功能。

## <a id="security"></a>安全

容器加固、运行时安全、策略、合规性和取证工具。涵盖自托管和商业产品；商业产品以 `:yen:` 标记。

* [Aqua Security](https://www.aquasec.com) - \:yen: 在任何平台上，为容器化应用提供从开发到生产环境的全生命周期安全防护。
* [buildcage](https://github.com/dash14/buildcage) - 在 Docker 构建期间限制出站网络访问，以防止供应链攻击。可作为 Docker Buildx 的 BuildKit 远程驱动程序直接替换使用，并提供开箱即用的 GitHub Actions。
* [CetusGuard](https://github.com/hectorm/cetusguard) - CetusGuard 是一款通过过滤对 API 端点的调用来保护 Docker 守护进程套接字的工具。
* [Checkov](https://github.com/bridgecrewio/checkov) - 用于基础设施即代码（IaC）清单的静态分析工具，支持 Terraform、Kubernetes、Cloudformation、Helm、Dockerfile 和 Kustomize，可发现并修复安全配置错误。
* [compose-lint](https://github.com/tmatens/compose-lint) - 检查 Docker Compose 文件中的安全配置错误，例如特权容器、未固定版本的镜像、Docker 套接字挂载和明文凭据。其检查规则基于 OWASP 和 CIS Docker 基准。
* [container-explorer](https://github.com/google/container-explorer) - 一款取证工具，可从已挂载的磁盘映像中探索 Docker 和 containerd 容器的详细信息。
* [Deepfence Threat Mapper](https://github.com/deepfence/ThreatMapper) - 功能强大的运行时漏洞扫描工具，适用于 Kubernetes、虚拟机和无服务器环境。
* [Den](https://github.com/us/den) - 面向 AI Agent 的自托管沙箱运行时，基于 Docker 容器构建，支持安全加固、REST API 和 WebSocket。
* [docker-bench-security](https://github.com/docker/docker-bench-security) - 一款脚本工具，用于检查生产环境中部署 Docker 容器时涉及的数十项常见最佳实践。
* [docker-socket-proxy](https://github.com/Tecnativa/docker-socket-proxy) - 基于 HAProxy 的 Docker API 套接字细粒度过滤器；广泛用于向反向代理和家庭实验室服务栈开放受限的套接字访问权限。
* [KICS](https://github.com/checkmarx/kics) - 一款基础设施即代码扫描工具，可在开发周期早期发现安全漏洞、合规性问题和基础设施配置错误，并可扩展以支持其他策略。
* [Prisma Cloud](https://www.paloaltonetworks.com/prisma/cloud) - \:yen:（前身为 Twistlock Security Suite）可检测漏洞、加固容器镜像，并在应用程序的整个生命周期内强制执行安全策略。
* [segspec](https://github.com/dormstern/segspec) - 从 Docker Compose、Kubernetes 清单、Helm Chart 和其他配置文件中提取网络依赖关系，生成带有证据追踪信息的 Kubernetes NetworkPolicies。
* [Sysdig Falco](https://github.com/falcosecurity/falco) - Sysdig Falco 是一款开源容器安全监控工具。它可以监控应用程序、容器、主机和网络活动，并对未经授权的活动发出警报。
* [Sysdig Secure](https://www.sysdig.com/solutions/cloud-detection-and-response-cdr) - \:yen: Sysdig Secure 通过行为监控和防御实现运行时安全，并基于开源项目 Sysdig 提供深入的取证能力，以支持事件响应。
* [Trend Micro DeepSecurity](https://www.trendmicro.com/en_us/business/products/hybrid-cloud/deep-security.html) - \:yen: Trend Micro DeepSecurity 为容器工作负载和主机提供运行时保护，同时支持在运行前扫描镜像，以识别漏洞、恶意软件以及硬编码密钥等敏感内容。

## <a id="user-interfaces"></a>用户界面

### <a id="desktop"></a>桌面端

用于管理和监控 Docker 主机及集群的原生桌面应用程序

* [Docker DB Manager](https://github.com/AbianS/docker-db-manager) - 用于管理 Docker 数据库容器的桌面应用，提供可视化界面和一键操作功能。
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) - 官方原生应用程序，仅支持 Windows 和 macOS。
* [Gantry (Desktop)](https://github.com/getgantry/gantry) - 原生 macOS 应用程序（使用 SwiftUI 构建，不依赖 Electron），用于管理和监控本地及通过 SSH 连接的 Docker 主机。提供集群仪表板、实时日志和统计信息、exec 终端、文件浏览器，以及内置的供 AI Agent 使用的 MCP 服务器。
* [Simple Docker UI](https://github.com/felixgborrego/simple-docker-ui) - 基于 Electron 构建。
* [Stevedore](https://github.com/slonopotamus/stevedore) - 一款优秀的 Windows 平台 Docker Desktop 替代品，同时支持 Linux 和 Windows 容器。[slonopotamus](https://github.com/slonopotamus)。

### <a id="terminal"></a>终端

用于 Docker 的终端用户界面（TUI）、CLI 工具和 Shell 集成。

* [bosun](https://github.com/psychedelicdevx/bosun) - 一款支持键盘驱动操作的 Docker 终端界面，提供 Compose 项目分组、实时日志、统计信息和 Shell 访问功能。
* [d4s](https://github.com/jr-k/d4s) - 一款快速、支持键盘驱动操作的终端界面，用于管理 Docker 容器、Compose 服务栈和 Swarm 服务，提供类似 K9s 的操作体验。
* [dcinja](https://github.com/Falldog/dcinja) - 一款功能强大且二进制文件体积极小的模板引擎，适用于 Docker 命令行环境。
* [dctl](https://github.com/FabienD/docker-stack) - Dctl 是一款 CLI 工具，帮助开发者在终端的任意位置执行所有 Docker Compose 命令，以及其他更多操作。
* [decompose](https://github.com/s0rg/decompose) - 用于对 Docker 环境进行逆向工程的工具。
* [dive](https://github.com/wagoodman/dive) - 一款用于探索 Docker 镜像各个层的工具。
* [docker pushrm](https://github.com/christian-korneck/docker-pushrm) - 一款 Docker CLI 插件，可将当前目录中的 README.md 文件推送到 Docker Hub。还支持 Quay 和 Harbor。
* [docker-captain](https://github.com/lucabello/docker-captain) - 一款易于使用的 CLI 工具，可优雅地管理多个 Docker Compose 部署，基于 Typer、Rich、questionary 和 sh 构建。
* [dockerfile-mode](https://github.com/spotify/dockerfile-mode) - 用于处理 Dockerfile 的 Emacs 模式。
* [dockerfilegraph](https://github.com/patrickhoefler/dockerfilegraph) - 将多阶段 Dockerfile 可视化。
* [dockly](https://github.com/lirantal/dockly) - 用于管理 Docker 容器的交互式 Shell 界面。
* [DockMate](https://github.com/shubh-io/dockmate) - 一款轻量级的终端 Docker 和 Podman 管理工具，提供文本用户界面。
* [DockSTARTer](https://github.com/GhostWriters/DockSTARTer) - DockSTARTer 帮助你快速上手在 Docker 中运行的家庭服务器应用。
* [DockTUI](https://github.com/strmax195-hue/docktui) - 一款快速、零依赖的 Docker 和 Compose 终端仪表板。
* [dockup](https://github.com/paulo-amaral/dockup) - 一款 TUI 工具，用于安装、加固和维护容器运行时，包括 Docker Engine + Compose v2、NVIDIA Container Toolkit、Podman 和 Apple container，并提供受 CIS 启发的安全审计功能。
* [dprs](https://github.com/durableprogramming/dprs) - 一款面向开发者的 TUI 工具，用于管理 Docker 容器，支持实时日志流和容器管理。
* [dry](https://github.com/moncho/dry) - 一款用于管理 Docker 容器的交互式 CLI 工具。
* [easydocker](https://github.com/joao-zanutto/easydocker) - 一款深受 K9s 启发的终端用户界面，采用精美的 BubbleTea 图形界面。
* [goManageDocker](https://github.com/ajayd-san/gomanagedocker) - 一款 TUI 工具，可通过合理的快捷键极快地查看和管理 Docker 对象，并且开箱即用地支持 VIM 导航。
* [layerx](https://github.com/deveshctl/layerx) - 通过 TUI 检查容器镜像层：浏览文件系统差异、内联查看文件内容、按大小排序、提取单个文件，以及根据效率阈值设置 CI 门禁。支持 Docker、Podman 和 OCI 归档文件。
* [lazydocker](https://github.com/jesseduffield/lazydocker) - 以更轻松的方式管理所有 Docker 资源。一款简单的终端界面，同时支持 Docker 和 docker-compose，使用 Go 和 gocui 库编写。
* [lazyjournal](https://github.com/Lifailon/lazyjournal) - 一款用于读取和筛选 Docker 与 Podman 容器日志输出的界面，类似于 [Dozzle](https://github.com/veggiemonk/awesome-docker/blob/master/dozzle)，但运行在终端中，支持模糊搜索、正则表达式和输出着色。
* [oxker](https://github.com/mrjackwills/oxker) - 一款简单的 TUI 工具，用于查看和控制 Docker 容器。
* [proco](https://github.com/shiwaforce/poco) - Proco 可帮助你使用简单的 YAML 配置文件组织和管理任意复杂度的 Docker、Docker-Compose 和 Kubernetes 项目，缩短从找到项目到在本地环境中初始化项目的过程。
* [scuba](https://github.com/JonathonReinhart/scuba) - 透明地使用 Docker 容器封装软件构建环境。
* [supdock](https://github.com/segersniels/supdock) - 通过交互式提示界面，让 Docker 的使用更加直观。
* [swarmcli](https://github.com/Eldara-Tech/swarmcli) - 以思维般的速度管理 Swarm：支持实时日志流、即时访问容器 Shell、无缝端口转发，以及按需查看密钥，让你能够全面掌控 Docker Swarm，同时保持工作流程顺畅。
* [tdocker](https://github.com/pivovarit/tdocker) - 一款用于日常容器操作的 `docker ps` 替代工具。
* [wharf](https://github.com/idesyatov/wharf) - 一款受 K9s 启发的 Docker Compose TUI，支持 Vim 风格导航、通过 Braille 图表实时监控 CPU/MEM、容器文件浏览器、SSH 远程主机访问和命令模式。

### <a id="web"></a>Web

* [Arcane](https://github.com/getarcaneapp/arcane) - 一款简单、现代且面向所有用户设计的 Docker 管理平台。
* [CASA](https://github.com/knrdl/casa) - 将少量容器的管理工作委托给同事。
* [Container Web TTY](https://github.com/wrfly/container-web-tty) - 通过 Web TTY 连接容器。
* [Docker Commander](https://github.com/koduj-dev/docker-commander) - 一款自托管的 Docker 管理和监控 UI，支持多主机管理、Compose 管理、日志聚合、告警、RBAC、漏洞扫描和 MCP 集成。
* [Docker Registry Browser](https://github.com/klausmeyer/docker-registry-browser) - Docker Registry HTTP API v2 的 Web 界面。
* [docker-swarm-visualizer](https://github.com/dockersamples/docker-swarm-visualizer) - 将 Docker Swarm 上的 Docker 服务可视化（适用于运行演示）。
* [dockge](https://github.com/louislam/dockge) - 一款易于使用、响应迅速的自托管管理工具，以 docker compose.yaml 服务栈为核心。
* [DockScope](https://github.com/ManuelR-T/dockscope) - 通过 3D 依赖关系图可视化 Docker 容器，并提供实时指标、日志和浏览器内终端。
* [Komodo](https://github.com/mbecker20/komodo) - 一款用于在多台服务器上构建和部署软件的工具。
* [Portainer](https://github.com/portainer/portainer) - 一款轻量级管理 UI，用于管理 Docker 主机或 Docker Swarm 集群。
* [Swarmpit](https://github.com/swarmpit/swarmpit) - Swarmpit 为 Docker Swarm 集群提供简单易用的界面。你可以管理服务栈、服务、密钥、卷、网络等资源。
* [usulnet](https://github.com/fr4nsys/usulnet) - 一款完整、现代的 Docker 管理平台，专为系统管理员和 DevOps 人员设计，提供企业级工具、CVE 扫描器、Web SSH、RDP 等丰富功能。

### <a id="ide-integrations"></a>IDE 集成

* JetBrains IDE（IntelliJ IDEA、GoLand、WebStorm、CLion 等）内置了 [Docker 插件](https://www.jetbrains.com/help/idea/docker.html#managing-images)
* Eclipse [Docker Tooling 插件](https://www.eclipse.org/community/eclipse_newsletter/2016/july/article2.php)
* [docker.el](https://github.com/Silex/docker.el) 在 Emacs 中管理 Docker。

## <a id="developer-workflow"></a>开发工作流

### <a id="api-client"></a>API 客户端

* [contajners](https://github.com/lispyclouds/contajners) - 一款符合 Clojure 惯用风格、数据驱动且适合 REPL 使用的 OCI 容器引擎客户端。
* [Docker Client for JVM](https://github.com/gesellix/docker-client) - 一个使用 Groovy 编写的 JVM 平台 Docker 远程 API 客户端库。
* [Docker Client TypeScript](https://gitlab.com/masaeedu/docker-client) - 用于 JavaScript 的 Docker API 客户端，根据 moby 仓库中的 Swagger API 定义自动生成。
* [docker-controller-bot](https://github.com/dgongut/docker-controller-bot) - 用于控制 Docker 容器的 Telegram 机器人。
* [docker-maven-plugin](https://github.com/fabric8io/docker-maven-plugin) - 用于运行和创建 Docker 镜像的 Maven 插件。
* [Docker.DotNet](https://github.com/Microsoft/Docker.DotNet) - 用于 Docker 远程 API 的 C#/.NET HTTP 客户端。
* [Docker.Registry.DotNet](https://github.com/ChangemakerStudios/Docker.Registry.DotNet) - 用于与 Docker Registry API (v2) 交互的.NET (C#) 客户端库。
* [dockerode](https://github.com/apocas/dockerode) - Docker 远程 API 的 Node.js 模块。
* [go-dockerclient](https://github.com/fsouza/go-dockerclient/) - 用于 Docker 远程 API 的 Go HTTP 客户端。
* [Gradle Docker plugin](https://github.com/gesellix/gradle-docker-plugin) - 用于 Gradle 的 Docker 远程 API 插件。
* [Portainer stack utils](https://github.com/greenled/portainer-stack-utils) - 一个 Bash 脚本，可根据 docker-compose YAML 文件在 Portainer 实例中部署、更新和移除 Docker 服务栈。
* [sbt-docker](https://github.com/marcuslonnberg/sbt-docker) - 直接通过 sbt 创建 Docker 镜像。

### <a id="cicd"></a>CI/CD

面向 Docker 工作流的自托管 CI 引擎、构建加速工具和托管服务。商业产品以 `:yen:` 标记。

* [Buddy](https://buddy.works) - \:yen: 将 Git、构建和部署工具的优势集于一身，通过一个强大的工具显著提升开发效率。
* [Captain](https://github.com/harbur/captain) - 将 Git 工作流转换为适用于持续交付的 Docker 容器。
* [CircleCI](https://circleci.com/) - \:yen: 从构建环境推送或拉取 Docker 镜像，也可以直接在 CircleCI 上构建和运行容器。
* [CodeFresh](https://octopus.com/codefresh) - \:yen: 为 Docker 应用提供端到端的构建、测试和共享功能，并支持自动化测试。
* [ConcourseCI](https://concourse-ci.org) - \:yen: 面向 DevOps 团队、以流水线为核心的 CI SaaS 平台。
* [Defang](https://github.com/DefangLabs/defang) - 只需几分钟，即可将 Docker Compose 部署到你喜欢的云平台。
* [Depot](https://depot.dev) - \:yen: 在云端快速构建 Docker 镜像。提供极快的计算能力、自动智能缓存和零配置体验。
* [Diun](https://github.com/crazy-max/diun) - 当 Docker 镜像仓库中的镜像或仓库更新时接收通知。
* [dockcheck](https://github.com/mag37/dockcheck) - 一款脚本工具，无需拉取镜像即可检查 Docker 镜像更新，并自动更新选定的容器或所有容器。支持通知、清理等更多功能。
* [Docker plugin for Jenkins](https://github.com/jenkinsci/docker-plugin/) - 该 Docker 插件旨在利用 Docker 主机动态创建一个构建从节点，执行单次构建任务，然后销毁该从节点。
* [Drone](https://github.com/drone/drone) - 一款基于 Docker 构建、使用 YAML 文件配置的持续集成服务器。
* [Gantry](https://github.com/shizunge/gantry) - 自动更新选定的 Docker Swarm 服务。
* [GitLab Runner](https://gitlab.com/gitlab-org/gitlab-runner) - GitLab 集成了 CI 功能，可通过 GitLab Runner 测试、构建和部署代码。
* [Jaypore CI](https://github.com/theSage21/jaypore_ci) - 一套简单、灵活且功能强大的 CI/CD 和自动化系统，使用 Python 配置。支持离线运行，并优先采用本地化部署。
* [Kraken CI](https://github.com/Kraken-CI/kraken) - 一套现代化的开源本地部署 CI/CD 系统，具有高度可扩展性，专注于测试。其中一个执行器是 Docker。仍在开发中。
* [Screwdriver](https://screwdriver.cd/) - \:yen: Yahoo 的开源构建平台，专为持续交付而设计。
* [Self Hosted Runner](https://github.com/youssefbrr/self-hosted-runner) - 一种基于 Docker 的解决方案，用于搭建自托管 GitHub Actions Runner，支持 Linux、macOS 和 Windows。
* [Semaphore CI](https://semaphore.io/) - \:yen: 高性能云端 CI 平台，可构建、测试容器并将其发布到生产环境。
* [Skipper](https://github.com/Stratoscale/skipper) - 轻松将 Git 仓库容器化。
* [Tekton CD](https://tekton.dev/) - 一种云原生流水线资源。
* [TravisCI](https://www.travis-ci.com/) - \:yen: 为 GitHub 项目提供支持 Docker 的托管 CI 服务。

### <a id="development-environment"></a>开发环境

* [coder](https://github.com/coder/coder) - 由 Terraform 或 Docker 驱动的远程开发机器。
* [dde](https://github.com/whatwedo/dde) - 基于 Docker 的本地开发环境工具集。
* [DIP](https://github.com/bibendi/dip) - 一个 CLI 工具，可轻松配置并与通过 docker-compose 配置的应用程序交互。
* [EnvCLI](https://github.com/EnvCLI/EnvCLI) - 使用项目专属的 Docker 容器替代本地安装的 Node、Go 等工具。
* [Gebug](https://github.com/moshebe/gebug) - 一款让 Docker 化 Go 应用程序的调试变得极其简单的工具，可无缝启用调试器和热重载功能。
* [HarborPilot](https://github.com/potterwhite/HarborPilot) - 面向嵌入式 Linux 开发的自动化多平台 Docker 镜像构建工具（RK3588、RV1126、RK3568）。支持三层配置继承、基于 PORT\_SLOT 的端口分配，以及跨版本 Ubuntu 支持（20.04/22.04/24.04）。
* [Lando](https://github.com/lando/lando) - Lando 面向希望快速定义并轻松启动项目开发所需服务和工具的开发者。
* [Laradock](https://github.com/laradock/laradock) - 基于 Docker 的完整 PHP 开发环境，通过可灵活替换的 Compose 服务运行 Nginx/Apache、PHP、MySQL、Redis 等组件。
* [uniget](https://github.com/uniget-org/cli) - Uni(versal)get，容器工具及其他工具的安装和更新程序（原名 docker-setup）。
* [Zsh-in-Docker](https://github.com/deluan/zsh-in-docker) - 只需一行命令，即可在 Docker 容器中安装 Zsh、Oh-My-Zsh 和插件！

### <a id="serverless"></a>无服务器

* [Apache OpenWhisk](https://github.com/apache/openwhisk) - 一个开源的无服务器云平台，可根据事件触发执行函数，并支持任意规模的运行。
* [Koyeb](https://www.koyeb.com/) - \:yen: Koyeb 是一个对开发者友好的无服务器平台，可在全球范围内部署应用。支持通过基于 git 的部署、原生自动扩缩容、全球边缘网络以及内置服务网格和服务发现，无缝运行 Docker 容器、Web 应用和 API。
* [OpenFaaS](https://github.com/openfaas/faas) - 适用于 Docker 和 Kubernetes 的完整无服务器函数框架。

### <a id="testing"></a>测试

* [Container Structure Test](https://github.com/GoogleContainerTools/container-structure-test) - 一个用于验证镜像结构的框架，可通过检查命令输出或文件系统内容来完成验证。
* [dgoss](https://github.com/goss-org/goss/tree/master/extras/dgoss) - 一个基于 YAML 的快速 Docker 容器验证工具。
* [Kurtosis](https://github.com/kurtosis-tech/kurtosis) - 一个可组合的构建系统，用于构建多容器测试环境，为开发者提供：用于环境配置的强大类 Python SDK、用于验证环境行为和设置的编译时验证器，以及支持环境执行、监控和调试的运行时。
* [Pumba](https://github.com/alexei-led/pumba) - Docker 混沌测试工具。可部署在 Kubernetes 和 CoreOS 集群中。

### <a id="wrappers"></a>封装工具

* [Hokusai](https://github.com/artsy/hokusai) - 面向应用开发者的 Docker + Kubernetes CLI 工具；用于将应用容器化，并在开发、测试和发布周期中管理其生命周期。来自 [artsy](https://github.com/artsy)。
* [Preevy](https://github.com/livecycle/preevy) - 适用于 Docker 和 Docker Compose 项目的预览环境。作为 CI 流水线的一部分，将 Pull Request 部署到你的云服务提供商，从而测试代码变更并获取开发人员及非开发人员（产品/设计团队）的反馈。
* [subuser](https://github.com/subuser-security/subuser) - 让你能够在 Docker 中安全、便携地运行图形桌面应用程序。
* [udocker](https://github.com/indigo-dc/udocker) - 一个无需 root 权限即可在批处理或交互式系统中运行简单 Docker 容器的工具。
* [Vagrant - Docker provider](https://developer.hashicorp.com/vagrant/docs/providers/docker/basics) - 一个很好的入门示例是 [vagrant-docker-example](https://github.com/bubenkoff/vagrant-docker-example)。

## <a id="in-container-tooling"></a>容器内工具

安装在容器内部或专门设计为 [sidecar](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar) 运行的工具和应用程序。

* [cdebug](https://github.com/iximiuz/cdebug) - 用于通过临时 sidecar 调试运行中容器的瑞士军刀式工具；支持 Docker、containerd 和 Kubernetes。
* [ckron](https://github.com/nicomt/ckron) - 一个适用于 Docker 的 cron 风格任务调度程序。
* \[CoreOS]\[coreos] - 面向大规模服务器部署的 Linux。
* [docker-gen](https://github.com/jwilder/docker-gen) - 根据 Docker 容器的元数据生成文件。
* [dockerize](https://github.com/powerman/dockerize) - 用于简化 Docker 容器中应用程序运行过程的工具。
* [GoSu](https://github.com/tianon/gosu) - 以指定用户身份运行指定应用程序，然后退出执行管道（入口点脚本工具）。
* [is-docker](https://github.com/sindresorhus/is-docker) - 检查进程是否正在 Docker 容器内运行。
* [microcheck](https://github.com/tarampampam/microcheck) - 轻量级 Docker 容器健康检查工具，使用纯 C 实现（httpcheck 仅 75 KB，而 cURL 为 9.3 MB），支持 http(s) 检查、端口检查和并行执行。
* [Ofelia](https://github.com/mcuadros/ofelia/) - Ofelia 是一个使用 Go 构建的现代化、低资源占用的 Docker 环境任务调度程序。旨在替代传统的 cron。支持通过容器标签和/或配置文件进行配置。
* [su-exec](https://github.com/ncopa/su-exec) - 一个简单的工具，可使用不同的权限执行程序。程序会直接执行，而不是像 su 和 sudo 那样作为子进程运行，从而避免 TTY 和信号相关问题。为什么要重新实现 gosu？它的功能与 gosu 基本相同，但体积仅为 10 KB，而 gosu 为 1.8 MB。
* [supercronic](https://github.com/aptible/supercronic) - 兼容 Crontab 的任务运行器，专为在容器中运行而设计。

# <a id="learning-resources"></a>学习资源

## <a id="where-to-start"></a>从哪里开始

* [使用 Docker 的优势](https://semaphore.io/blog/docker-benefits) - 介绍 Docker 在开发和交付方面的优势，并提供实用的采用路线图。
* [Bootstrapping Microservices](https://www.manning.com/books/bootstrapping-microservices-with-docker-kubernetes-and-terraform) - 一本以实践和项目为导向的微服务应用构建指南。从构建单个微服务的 Docker 镜像并将其发布到私有镜像仓库开始，最终完成将整个微服务应用部署到生产环境 Kubernetes 集群的过程。
* [Docker Curriculum](https://github.com/prakhar1989/docker-curriculum)：一份全面的 Docker 入门教程，介绍如何使用 Docker，以及如何通过 Elastic Beanstalk 和 Elastic Container Service 在 AWS 上部署 Docker 化应用。
* [Docker Documentation](https://docs.docker.com/)：Docker 官方文档。
* [Docker for beginners](https://github.com/groda/big_data/blob/master/docker_for_beginners.md)：面向需要学习 Docker 基础知识的初学者的教程，内容从“Hello world!”到容器的基本交互，并通过简单易懂的说明介绍相关底层概念。
* [Docker for novices](https://www.youtube.com/watch?v=xsjSadjKXns) 面向从未使用过 Docker 的开发者和测试人员的入门介绍。（视频时长 1 小时 40 分钟，录制于 2019 年在新西兰基督城举办的 linux.conf.au 大会）
* [Docker katas](https://github.com/eficode-academy/docker-katas) 一系列实验课程，带你从“Hello Docker”入门，一直到将容器化 Web 应用部署到服务器。
* [55 秒了解 Docker](https://www.youtube.com/watch?v=vP_4DlOH1G4)：通过动画对 Docker 进行高层次的入门介绍。可以将其视为一份可视化的内容摘要，帮助你更轻松地深入学习更复杂的资料。
* [Docker Terminal Simulator](https://devops-daily.com/games/docker-terminal-simulator)：在浏览器的模拟终端中学习 Docker，并通过引导课程逐步掌握相关知识。免费、开源，无需注册。
* [Docker Training](https://training.mirantis.com) - \:yen:
* [Dockerlings](https://github.com/furkan/dockerlings)：在终端中学习 Docker，提供现代化的 TUI 和简短易懂的练习。
* [Introduction à Docker](https://blog.stephane-robert.info/docs/conteneurs/moteurs-conteneurs/docker/) 一个法国 DevSecOps 网站上专门介绍 Docker 的学习板块，涵盖基础知识、最佳实践，以及容器优化和安全防护等内容。
* [Learn Docker](https://github.com/dwyl/learn-docker)：循序渐进的教程及更多学习资源（视频、文章、速查表）。
* [Learn Docker (Visually)](https://pagertree.com/learn/docker/overview) - 面向初学者的 Docker 核心组件及其相互关系概览。提供大量高质量图片、示例和学习资源。
* [Play With Docker](https://training.play-with-docker.com/)：PWD 是一个非常适合从初学者到高级用户学习 Docker 的平台。Docker 可直接在浏览器中运行。
* [Docker 命令实用指南（西班牙语）](https://github.com/brunocascio/docker-espanol) 这份西班牙语指南通过实际案例介绍 Docker 基本命令的用法。
* [prepare.sh Docker Course](https://prepare.sh/course/docker-course) - \:yen: 通过九个实践章节学习 Docker。每个章节都在浏览器中的实时 Linux VM 内运行，内容涵盖第一个容器、多阶段构建、镜像仓库、卷、网络以及镜像 CVE 扫描。
* [使用 VScode 和 Docker 搭建 Python 开发环境](https://github.com/RamiKrispin/vscode-python)：循序渐进的教程，介绍如何使用 VScode、Docker 和 Dev Container 扩展搭建 Docker 化的 Python 开发环境。
* [The Docker Handbook](https://docker-handbook.farhan.dev/) 一本开源书籍，介绍 Docker 的基础知识、最佳实践以及一些进阶功能。该书托管在 [fhsinchy/the-docker-handbook](https://github.com/fhsinchy/the-docker-handbook) 仓库中，相关项目则托管在 [fhsinchy/docker-handbook-projects](https://github.com/fhsinchy/docker-handbook-projects) 仓库中。

**速查表**

* [eon01](https://github.com/eon01/DockerCheatSheet)
* [dimonomid](https://github.com/dimonomid/docker-quick-ref) (PDF)
* [JensPiegsa](https://github.com/JensPiegsa/docker-cheat-sheet)
* [wsargent](https://github.com/wsargent/docker-cheat-sheet)（最受欢迎）

## <a id="where-to-start-windows"></a>从哪里开始（Windows）

* [Windows 防火墙环境下使用 Docker](https://toedter.com/2015/05/11/docker-on-windows-behind-a-firewall/)
* [Docker 参考架构：传统.NET Framework 应用程序现代化](https://docs.mirantis.com/containers/v3.0/dockeree-ref-arch/app-dev/modernize-dotnet-apps.html) - 你将学习如何识别适合容器化的.NET Framework 应用程序类型，以及如何采用“直接迁移”（lift-and-shift）方式实现容器化。
* [使用 Docker 运行 Microsoft SQL 2016 + ASP.NET](https://blog.alexellis.io/docker-does-sql2016-aspnet/) 演示如何在 Docker 中运行 ASP.NET 和 SQL Server 工作负载。
* [在 Linux 和 Windows 容器中使用 Docker 探索 ASP.NET Core](https://www.hanselman.com/blog/exploring-aspnet-core-with-docker-in-both-linux-and-windows-containers) 使用 \[Docker for Windows]\[docker-for-windows] 在 Linux 和 Windows 容器中运行 ASP.NET Core 应用。
* [在 Windows 容器中运行传统 ASP.NET 应用](https://blog.sixeyed.com/dockerizing-nerd-dinner-part-1-running-a-legacy-asp-net-app-in-a-windows-container/) 介绍如何将传统 ASP.NET 应用 Docker 化，并作为 Windows 容器运行。
* [Windows 容器与 Docker：入门指南](https://www.youtube.com/watch?v=N7SG2wEyQtM) - 一段 20 分钟的概览视频，介绍如何使用 Docker 运行 PowerShell、ASP.NET Core 和 ASP.NET 应用。
* [Windows 容器快速入门](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/) Windows 容器概览，并进一步提供适用于 Windows 10 和 Windows Server 2016 的快速入门指南。

***

## <a id="books--tutorials"></a>书籍与教程

* [Cloud Native Landscape](https://github.com/cncf/landscape)
* [Docker Blog](https://www.docker.com/blog/) - 定期发布有关 Docker、社区和工具的最新资讯。
* [Docker Certification](https://intellipaat.com/docker-training-course/?US) - \:yen: 通过实践项目和案例研究，帮助你学习 Docker 容器化、运行 Docker 容器、镜像创建、Dockerfile、Docker 编排、安全最佳实践等内容，并帮助你通过 Docker Certified Associate 认证。
* [Docker 开发者书签](https://www.codever.dev/search?q=docker) - 使用 [docker](https://www.codever.dev/bookmarks/t/docker) 标签。
* [Docker 实战（第二版）](https://www.manning.com/books/docker-in-action-second-edition)
* [Docker 实践指南（第二版）](https://www.manning.com/books/docker-in-practice-second-edition)
* [Python Docker 打包指南](https://pythonspeed.com/docker/) - 一系列详细文章，介绍 Python 项目使用 Docker 打包的具体方法。
* [一个月午餐时间学会 Docker](https://www.manning.com/books/learn-docker-in-a-month-of-lunches)
* [Learn Docker](https://coursesity.com/blog/best-docker-tutorials/) - 学习 Docker：精选的优质在线 Docker 教程和课程列表。
* [编程社区精选的 Docker 学习资源](https://hackr.io/tutorials/learn-docker)

## <a id="awesome-lists"></a>Awesome 列表

* [Awesome Compose](https://github.com/docker/awesome-compose) - Docker Compose 示例集合。
* [Awesome Kubernetes](https://github.com/ramitsurana/awesome-kubernetes)
* [Awesome Linux Container](https://github.com/Friz-zy/awesome-linux-containers) 比本仓库更全面地介绍了容器相关内容。
* [Awesome Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) 一个免费软件网络服务和 Web 应用程序列表，这些服务和应用可以通过传统方式（搭建本地 Web 服务器并在其中运行应用）或在 Docker 容器中运行，从而实现本地托管。
* [Awesome Sysadmin](https://github.com/n1trux/awesome-sysadmin)
* [ToolsOfTheTrade](https://github.com/cjbarber/ToolsOfTheTrade) SaaS 和本地部署应用程序列表。

## <a id="demos-and-examples"></a>演示与示例

* [面向前端 Web 开发的 Docker 配置详解](https://nystudio107.com/blog/an-annotated-docker-config-for-frontend-web-development) 使用 Docker 搭建本地开发环境，可以将项目所需的 DevOps 配置打包起来，从而让新成员入职和环境配置过程更加顺畅。
* [Local Docker DB](https://github.com/alexmacarthur/local-docker-db) 包含大量数据库的 docker-compose 示例列表。
* [Webstack-micro](https://github.com/ferbs/webstack-micro) 一个演示 Web 应用，展示如何使用 Docker Compose 将 API 网关、集中式身份验证、后台工作进程和 WebSockets 配置为容器化服务。

## <a id="good-tips"></a>实用技巧

* [Docker 注意事项](https://docker-saigon.github.io/post/Docker-Caveats/) 生产环境中运行 Docker 时需要了解的事项（撰写于 2016 年 4 月 11 日）。
* [桌面环境中的 Docker 容器](https://blog.jessfraz.com/post/docker-containers-on-the-desktop/)
* [Docker 与虚拟机：结合两者，实现理想的云可移植性](https://www.flexera.com/blog/finops/)
* [使用 Docker Compose 文件中的锚点、别名和扩展，避免重复编写配置](https://medium.com/@kinghuang/docker-compose-anchors-aliases-extensions-a1e4105d70bd)
* [使用 Docker 运行 GUI 应用](https://fabiorehm.com/blog/2014/09/11/running-gui-apps-with-docker/)

## <a id="raspberry-pi--arm"></a>Raspberry Pi 与 ARM

* [Docker Pirates ARMed with explosive stuff](https://blog.hypriot.com/) 一个内容丰富的资源库，涵盖集群、Swarm、Docker，以及适用于 Raspberry Pi 的预装 SD 卡镜像。
* [三步在 Raspberry Pi 上安装并运行 Docker](https://github.com/umiddelb/armhf/wiki/Get-Docker-up-and-running-on-the-RaspberryPi-%28ARMv6%29-in-three-steps)
* [将 Docker 容器通过 git push 部署到 Linux 设备](https://www.balena.io) 面向 IoT 的现代 DevOps 方案，利用 git 和 Docker 实现部署。
* [在 armhf（ARMv7）设备上安装、运行和使用 Docker](https://github.com/umiddelb/armhf/wiki/Installing,-running,-using-docker-on-armhf-%28ARMv7%29-devices)

## <a id="security-articles"></a>安全相关文章

* [为 Docker 引入新的安全功能](https://opensource.com/business/14/9/security-for-docker)
* [在 Docker 17.05 中使用多阶段构建扫描 Alpine 镜像中的 CVE](https://github.com/tomwillfixit/alpine-cvecheck)
* [Docker 安全部署指南](https://github.com/AonCyberLabs/Docker-Secure-Deployment-Guidelines)
* [Docker 安全 - 快速参考](https://binarymist.io/publication/docker-security/)
* [Docker 安全：你的容器是否牢固地固定在船上？SlideShare](https://www.slideshare.net/slideshow/docker-security-are-your-containers-tightly-secured-to-the-ship/43834790)
* [官方 Docker 镜像如何处理 CVE](https://github.com/docker-library/official-images/issues/1448)
* [Lynis 是一款开源安全审计工具，也支持 Docker 审计](https://cisofy.com/lynis/)
* [特权容器练习](https://ransomleak.com/exercises/privileged-containers/) - 在浏览器中从特权 Docker 容器逃逸到宿主机，然后通过使用非 root 用户、移除部分 capabilities 并将 rootfs 设置为只读来修复问题。
* [构建 Docker 镜像的安全最佳实践](https://linux-audit.com/tags/docker/)
* [Software Engineering Radio 对 Docker 安全团队负责人（Diogo Mónica）的采访](https://www.se-radio.net/2017/05/se-radio-episode-290-diogo-monica-on-docker-security/)
* [Docker 镜像安全十大最佳实践速查表](https://snyk.io/blog/10-docker-image-security-best-practices/)
* [最受欢迎的十大 Docker 镜像均至少包含 30 个漏洞](https://snyk.io/blog/top-ten-most-popular-docker-images-each-contain-at-least-30-vulnerabilities/)
* [利用最新的安全增强功能优化 Docker](https://opensource.com/business/15/3/docker-security-tuning)
* [使用 Docker 容器化 Node.js Web 应用的 10 项最佳实践](https://snyk.io/blog/10-best-practices-to-containerize-nodejs-web-applications-with-docker/)

## <a id="videos"></a>视频

* [使用 Docker、Swarm 和一点 Python 魔法部署及扩展应用](https://www.youtube.com/watch?v=GpHMTR7P2Ms) (3:11:06)
* [Docker 课程](https://www.youtube.com/watch?v=UZpyvK6UGFo)（西班牙语）
* [面向开发者的 Docker](https://www.youtube.com/watch?v=FdkNAjjO5yQ) (54:26)
* [从零开始学习 Docker](https://www.youtube.com/playlist?list=PLLhEJK7fQIxD-btrjrqdEfQHbkZnQrmqE) (1:22:01)
* [Docker：如何使用自己的私有镜像仓库](https://www.youtube.com/watch?v=CAewZCBT4PI) (15:01)
* [生产环境中的 Docker](https://www.youtube.com/watch?v=Glk5d5WP6MI) (36:05)
* [从 Docker 入门到 Docker Compose](https://www.youtube.com/watch?v=G-s2GXGAjTk) (1:56:45)
* [从零开始构建 Docker 镜像仓库](https://www.youtube.com/playlist?list=PLLhEJK7fQIxAz3d4Fj3edq7UcxEhdTCBm) (44:40)
* [从零开始学习 Docker Swarm](https://www.youtube.com/playlist?list=PLLhEJK7fQIxAY4gZd1Wl-GsLvg-e9Ap1e) (1:41:28)
* [使用插件扩展 Docker](https://vimeo.com/110835013) (15:21)
* [从本地 Docker 开发到生产环境部署](https://www.youtube.com/watch?v=7CZFpHUPqXw)
* [Docker 和容器简介](https://www.youtube.com/watch?v=ZVaRK10HBjo) (3:09:00)
* [Docker 日志记录：你需要了解的内容](https://vimeo.com/123341629) (51:27)
* [Docker 性能分析 - Jeremy Eder](https://www.youtube.com/watch?v=6f2E6PKYb0w) (1:36:58)
* [Kubernetes 可扩展微服务](https://www.udacity.com/course/scalable-microservices-with-kubernetes--ud615) Udacity 免费课程
* [容器现状：CoreOS、VMware 和 Google 的一场辩论](https://www.youtube.com/watch?v=IiITP3yIRd8) (27:38)

## <a id="communities-and-meetups"></a>社区和线下聚会

### <a id="brazilian"></a>巴西语

* [Telegram 上的 Docker BR 社区](https://telegram.me/dockerbr)

### <a id="english"></a>英语

* [Docker 社区](https://www.docker.com/community/)
* [Docker 活动](https://www.docker.com/events/)
* [Docker 在线聚会](https://www.meetup.com/en-AU/Docker-Online-Meetup/)
* [Docker Reddit 社区](https://www.reddit.com/r/docker/)

### <a id="russian"></a>俄语

* [Docker 俄语社区](https://t.me/docker_ru)

### <a id="spanish"></a>西班牙语

* [Docker 技巧](https://dockertips.com/)

## <a id="stargazers-over-time"></a>Star 数量随时间的变化

[![Star 数量随时间的变化](https://starchart.cc/veggiemonk/awesome-docker.svg?variant=adaptive)](https://starchart.cc/veggiemonk/awesome-docker)

[calico]: https://github.com/projectcalico/calico

[coreos]: https://github.com/coreos

[distribution]: https://github.com/docker/distribution

[docker-for-windows]: https://docs.docker.com/desktop/setup/install/windows-install/

[editreadme]: https://github.com/veggiemonk/awesome-docker/edit/master/README.md

[kubernetes]: https://kubernetes.io

[nginxproxy]: https://github.com/nginx-proxy/nginx-proxy

[openshift]: https://okd.io/

[sindresorhus]: https://github.com/sindresorhus/awesome
