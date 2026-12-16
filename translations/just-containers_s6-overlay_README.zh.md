**目录**

* [快速入门](#quickstart)
* [与 v2 的兼容性](#compatibility-with-v2)
* [目标](#goals)
* [功能特性](#features)
* [Docker 之道？](#the-docker-way)
* [初始化阶段](#init-stages)
* [安装](#installation)
* [使用方法](#usage)
  * [使用 `CMD`](#using-cmd)
  * [编写服务脚本](#writing-a-service-script)
  * [将容器的退出代码设置为主服务的退出代码](#setting-the-exit-code-of-the-container-to-the-exit-code-of-your-main-service)
  * [修复所有权和权限](#fixing-ownership-and-permissions)
  * [执行初始化和清理任务](#executing-initialization-and-finalization-tasks)
  * [编写可选的 finish 脚本](#writing-an-optional-finish-script)
  * [日志记录](#logging)
  * [降低权限](#dropping-privileges)
  * [只读根文件系统](#read-only-root-filesystem)
  * [容器环境](#container-environment)
  * [自定义 s6-overlay 的行为](#customizing-s6-overlay-behaviour)
  * [syslog](#syslog)
* [性能](#performance)
* [验证下载文件](#verifying-downloads)
* [备注](#notes)
* [发布版本](#releases)
  * [根据 TARGETARCH 选择对应的架构](#which-architecture-to-use-depending-on-your-targetarch)
* [参与贡献](#contributing)
* [自行构建 overlay](#building-the-overlay-yourself)
* [升级说明](#upgrade-notes)

# <a id="s6-overlay-build-status"></a>s6-overlay

s6-overlay 是一套易于安装的脚本和实用工具（只需解压一个或两个压缩包！），让你能够在现有 Docker 镜像中使用 [s6](https://skarnet.org/software/s6/overview.html) 作为容器的 pid 1，以及作为服务的进程监督器。

## <a id="quickstart"></a>快速入门

构建以下 Dockerfile 并试用：

```
# Use your favorite image
FROM ubuntu
ARG S6_OVERLAY_VERSION=3.2.3.2

RUN apt-get update && apt-get install -y nginx xz-utils
RUN echo "daemon off;" >> /etc/nginx/nginx.conf
CMD ["/usr/sbin/nginx"]

ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-noarch.tar.xz /tmp
RUN tar -C / -Jxpf /tmp/s6-overlay-noarch.tar.xz
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-x86_64.tar.xz /tmp
RUN tar -C / -Jxpf /tmp/s6-overlay-x86_64.tar.xz
ENTRYPOINT ["/init"]
```

```
docker-host $ docker build -t demo .
docker-host $ docker run --name s6demo -d -p 80:80 demo
docker-host $ docker top s6demo acxf
PID                 TTY                 STAT                TIME                COMMAND
11735               ?                   Ss                  0:00                \_ s6-svscan
11772               ?                   S                   0:00                \_ s6-supervise
11773               ?                   Ss                  0:00                | \_ s6-linux-init-s
11771               ?                   Ss                  0:00                \_ rc.init
11812               ?                   S                   0:00                | \_ nginx
11814               ?                   S                   0:00                | \_ nginx
11816               ?                   S                   0:00                | \_ nginx
11813               ?                   S                   0:00                | \_ nginx
11815               ?                   S                   0:00                | \_ nginx
11779               ?                   S                   0:00                \_ s6-supervise
11785               ?                   Ss                  0:00                | \_ s6-ipcserverd
11778               ?                   S                   0:00                \_ s6-supervise
docker-host $ curl --head http://127.0.0.1/
HTTP/1.1 200 OK
Server: nginx/1.18.0 (Ubuntu)
Date: Mon, 17 Jan 2022 13:33:58 GMT
Content-Type: text/html
Content-Length: 612
Last-Modified: Mon, 17 Jan 2022 13:32:11 GMT
Connection: keep-alive
ETag: "61e56fdb-264"
Accept-Ranges: bytes

```

## <a id="compatibility-with-v2"></a>与 v2 的兼容性

如果你要从旧版 s6-overlay（*v2*）迁移到新版（*v3*），可能需要修改服务或 s6-overlay 的使用方式，才能确保一切正常运行。本文档力求准确说明 v3 的工作方式，但我们还提供了一个[单独的页面](https://github.com/just-containers/s6-overlay/blob/master/MOVING-TO-V3.md)，列出了主要差异以及你可能会注意到的变化。如果你正准备进行迁移，请务必阅读！

## <a id="goals"></a>目标

本项目有以下目标：

* 能够在任何 Docker 镜像之上使用
* 让用户能够轻松创建新的镜像，并使其像其他镜像一样运行
* 为用户提供开箱即用的 s6 安装方案，具备稳定的 pid 1、快速且有序的初始化和关闭流程，以及进程监督和自动轮转日志的能力。

## <a id="features"></a>功能特性

* 提供简单的初始化进程，允许最终用户执行初始化任务（`cont-init.d`）、收尾任务（`cont-finish.d`），以及具有相互依赖关系的自定义服务
* s6-overlay 提供完整的 `PID 1` 功能
  * 容器中不会残留僵尸进程，所有此类进程都会得到妥善清理。
* 支持在单个容器中运行多个进程
* 支持按照 "Docker 之道" 的方式运行
* 适用于所有基础镜像，例如 Ubuntu、CentOS、Fedora、Alpine、Busybox 等
* 根据所需的具体功能，以少量.tar.xz 文件的形式分发，从而减少镜像的层数。
* 包含 `s6` 和 `s6-portable-utils` 中的一整套实用工具。这些工具方便实用且可以组合使用，能让我们的工作轻松许多。
* 通过 `logutil-service` 开箱即用地实现日志轮转，其底层使用 [`s6-log`](https://skarnet.org/software/s6/s6-log.html)。
* 对 Docker 的 `USER` 指令提供一定支持，允许以指定用户身份运行整个进程树。此功能与部分特性不兼容，详情请参阅[注意事项](#notes)部分。

## <a id="the-docker-way"></a>Docker 之道？

Docker 有一句经常被反复提及的理念："每个容器只运行一个进程"，但我们并不认同。容器中运行多个进程本身并没有什么问题。我们遵循的是更抽象的理念："每个容器只负责一件事"。容器应该只完成一项任务，例如"运行聊天服务"或"运行 GitLab"。这项任务可能涉及多个进程，这完全没有问题。

镜像作者不愿使用进程监督器的另一个原因，是他们认为进程监督器*必须*重启发生故障的服务，这意味着 Docker 容器将永远不会退出。

这实际上会破坏 Docker 生态系统的正常运行：大多数镜像只运行一个进程，并会在发生错误时退出。进程在出错时退出，可以让系统管理员按照自己偏好的方式处理故障。如果镜像永远不会退出，就需要采用其他方式来恢复错误并通知故障。

我们的原则是：如果"这项任务"失败，容器也应该失败。为此，我们会判断哪些进程可以重启，哪些进程发生故障时应该导致容器退出。例如，如果 `cron` 或 `syslog` 发生故障，通常可以直接重启，而不会产生任何不良影响；但如果 `ejabberd` 发生故障，容器就应该退出，以便系统管理员采取相应措施。

因此，我们对 "Docker 之道" 的理解是：

* 容器应该只负责一件事
* 这件事停止时，容器也应该停止

我们的初始化系统正是为此而设计的。你的镜像将像其他 Docker 镜像一样运行，并融入现有的镜像生态系统。

有关如何停止"这项任务"的详细信息，请参阅[使用方法](#usage)部分中的"编写可选的结束脚本"。

## <a id="init-stages"></a>初始化阶段

我们的 overlay 初始化系统经过专门定制，能够在容器化环境中正常运行。本节将简要介绍各个阶段的工作方式。

1. **阶段 1**：其目的是设置镜像，以便启动负责处理所有辅助服务的监督树，并启动阶段 2。阶段 1 执行了所有复杂的底层操作，包括我们代为处理的各种容器初始化细节，让你无需操心这些事情。
2. **阶段 2**：大多数由最终用户提供的文件都在此阶段执行：
   1. 执行 `/etc/cont-init.d` 中包含的旧版 oneshot 用户脚本。
   2. 按照依赖关系运行 `/etc/s6-overlay/user-bundles.d/user` bundle 中声明的用户 s6-rc 服务。（服务本身声明在 `/etc/s6-overlay/s6-rc.d` 中。）
   3. 将旧版 longrun 用户服务（`/etc/services.d`）复制到临时目录，并由 s6 启动和监督这些服务。
   4. （如果存在）按照依赖关系运行 `/etc/s6-overlay/user-bundles.d/user2` bundle 中声明的用户 s6-rc 服务。
3. **阶段 3**：这是关闭阶段。当容器需要退出时，将执行以下操作：
   1. 向所有旧版 longrun 服务发送 TERM 信号，并在必要时等待它们退出。
   2. 按照有序的方式停止用户 s6-rc 服务。
   3. 运行 `/etc/cont-finish.d` 中包含的所有收尾脚本。
   4. 向所有剩余进程发送 `TERM` 信号。正常情况下，此时不应该还有任何剩余进程。
   5. 短暂等待一段宽限时间，让残留进程有机会正常退出。
   6. 向所有进程发送 `KILL` 信号。随后容器退出。

## <a id="installation"></a>安装

s6-overlay 以一组压缩包的形式提供，你可以将它们解压到镜像中。所需的压缩包取决于你使用的镜像；大多数用户只需要前两个，其余压缩包则可根据需要选用。

1. `s6-overlay-noarch.tar.xz`：此压缩包包含实现 overlay 的脚本。我们将其称为 "noarch"，因为它与系统架构无关，只包含脚本和其他文本文件。所有需要运行 s6-overlay 的用户都必须解压此压缩包。
2. `s6-overlay-x86_64.tar.xz`：将 `x86_64` 替换为你的系统架构。此压缩包包含 s6 生态系统所需的所有二进制文件，这些文件均采用静态链接，不会与镜像中的二进制文件冲突。除非你确定镜像中已经包含了提供 overlay 所需二进制文件的所有软件包，否则必须解压此压缩包。
3. `s6-overlay-symlinks-noarch.tar.xz`：此压缩包包含指向 s6-overlay 脚本的符号链接，使这些脚本可以通过 `/usr/bin` 访问。通常不需要安装它，因为所有脚本都可以通过 PATH 环境变量访问。但如果你有一些旧版用户脚本，其 shebang 中包含 `#!/usr/bin/with-contenv` 之类的内容，那么安装这些符号链接后，这些脚本就能正常运行。
4. `s6-overlay-symlinks-arch.tar.xz`：此压缩包包含指向第二个压缩包所提供的 s6 生态系统二进制文件的符号链接，使这些文件可以通过 `/usr/bin` 访问。通常不需要安装它，但如果你有一些旧版用户脚本，其 shebang 中包含 `#!/usr/bin/execlineb` 之类的内容，那么安装这些符号链接后，这些脚本就能正常运行。
5. `syslogd-overlay-noarch.tar.xz`：此压缩包包含 `syslogd` 服务的定义。如果你运行的守护进程无法将日志输出到 stderr，因而无法利用 s6 的日志基础设施，但又硬编码使用旧版 `syslog()` 机制，则可以解压此压缩包。这样，容器就会运行一个轻量级的 `syslogd` 守护进程模拟实现，从而捕获 syslog 日志并将其保存到磁盘。

要安装这些压缩包，请在 Dockerfile 中添加与你希望安装的功能相对应的指令。例如，大多数用户会使用以下配置：

```
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-noarch.tar.xz /tmp
RUN tar -C / -Jxpf /tmp/s6-overlay-noarch.tar.xz
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-x86_64.tar.xz /tmp
RUN tar -C / -Jxpf /tmp/s6-overlay-x86_64.tar.xz
```

解压时请确保保留文件权限（即使用 `tar` 的 `-p` 选项）。

## <a id="usage"></a>使用方法

本项目以一组标准的.tar.xz 文件形式分发，你需要将这些文件解压到镜像的根目录中。（你需要安装 xz-utils 软件包，才能让 `tar` 识别 `.tar.xz` 文件。该软件包在所有发行版中均可用，但并非所有默认容器镜像都预装了它，因此你可能需要先执行 `apt install xz-utils` 或 `apk add xz` 等效命令，然后才能解压这些归档文件。）

之后，将 `ENTRYPOINT` 设置为 `/init`。

目前，我们建议使用 Docker 的 `ADD` 指令，而不是在 `RUN` 指令中执行 `wget` 或 `curl`。使用 `ADD` 时，Docker 能够直接处理 https URL；而你的基础镜像可能不支持 https，甚至可能根本没有安装 `wget` 或 `curl`。

接下来，你有以下几种选择：

* 如果希望容器在程序退出时也随之退出，请将程序设置为镜像的 `CMD`。
* 如果希望容器持续运行，直到收到退出指令，并由 s6 监督你的程序，请为程序编写服务脚本。

### <a id="using-cmd"></a>使用 `CMD`

使用 `CMD` 是利用 overlay 的一种便捷方式。你可以在构建时通过 Dockerfile 指定 `CMD`，也可以在运行时通过命令行指定，两种方式都可以。它将在 s6 配置好的环境中作为普通进程运行；当程序发生故障或退出时，容器将正常关闭并退出。你也可以通过这种方式运行交互式程序：只有 CMD 会接收你的交互式命令，辅助进程不会受到影响。

例如：

```
FROM busybox
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-noarch.tar.xz /tmp
RUN tar -C / -Jxpf /tmp/s6-overlay-noarch.tar.xz
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-x86_64.tar.xz /tmp
RUN tar -C / -Jxpf /tmp/s6-overlay-x86_64.tar.xz
ENTRYPOINT ["/init"]
```

```
docker-host $ docker build -t s6demo .
docker-host $ docker run -ti s6demo /bin/sh
/package/admin/s6-overlay/libexec/preinit: notice: /var/run is not a symlink to /run, fixing it
s6-rc: info: service s6rc-oneshot-runner: starting
s6-rc: info: service s6rc-oneshot-runner successfully started
s6-rc: info: service fix-attrs: starting
s6-rc: info: service fix-attrs successfully started
s6-rc: info: service legacy-cont-init: starting
s6-rc: info: service legacy-cont-init successfully started
s6-rc: info: service legacy-services: starting
s6-rc: info: service legacy-services successfully started
/ # ps
PID   USER     TIME  COMMAND
    1 root      0:00 /package/admin/s6/command/s6-svscan -d4 -- /run/service
   17 root      0:00 {rc.init} /bin/sh -e /run/s6/basedir/scripts/rc.init top /bin/sh
   18 root      0:00 s6-supervise s6-linux-init-shutdownd
   20 root      0:00 /package/admin/s6-linux-init/command/s6-linux-init-shutdownd -c /run/s6/basedir -g 3000 -C -B
   24 root      0:00 s6-supervise s6rc-fdholder
   25 root      0:00 s6-supervise s6rc-oneshot-runner
   31 root      0:00 /package/admin/s6/command/s6-ipcserverd -1 -- /package/admin/s6/command/s6-ipcserver-access -v0 -E -l0 -i data/rules -- /packa
   58 root      0:00 /bin/sh
   66 root      0:00 ps
/ # exit
s6-rc: info: service legacy-services: stopping
s6-rc: info: service legacy-services successfully stopped
s6-rc: info: service legacy-cont-init: stopping
s6-rc: info: service legacy-cont-init successfully stopped
s6-rc: info: service fix-attrs: stopping
s6-rc: info: service fix-attrs successfully stopped
s6-rc: info: service s6rc-oneshot-runner: stopping
s6-rc: info: service s6rc-oneshot-runner successfully stopped
docker-host $
```

### <a id="writing-a-service-script"></a>编写服务脚本

另一种使用 s6-overlay 的方式是让服务受到进程监督。你可以监督任意数量的服务；通常这些服务只是通过 CMD 运行的主守护进程所需的辅助服务。但如果你愿意，也可以将 `CMD` 留空，并将主守护进程本身作为受监督的服务运行。在这种情况下，每当守护进程退出时，s6 都会将其重新启动；只有在你明确要求容器停止时，容器才会停止。你可以通过执行 `docker stop` 命令来停止容器，也可以在容器内部执行 `/run/s6/basedir/bin/halt` 命令。

创建受监督的服务有两种方式。第一种是旧方式，目前仍然受支持，即创建一个"纯 s6"服务目录。在 `/etc/services.d` 中创建一个以服务名称命名的目录，并在其中放入一个可执行的 `run` 文件；该文件用于执行需要长期运行的进程。有关服务目录监督的详细信息，以及如何配置 s6 来管理你的守护进程，请参阅 [servicedir](https://skarnet.org/software/s6/servicedir.html) 文档。一个简单的示例如下：

`/etc/services.d/myapp/run`：

```
#!/command/execlineb -P
nginx -g "daemon off;"
```

第二种新方式是在 `/etc/s6-overlay/s6-rc.d` 目录中创建一个 [s6-rc](https://skarnet.org/software/s6-rc/) *源定义目录*，然后将该目录的名称添加到 `user` bundle 中。具体来说，就是在 `/etc/s6-overlay/user-bundles.d/user/contents.d` 目录中创建一个同名的空文件。*源定义目录*的格式详见[此页面](https://skarnet.org/software/s6-rc/s6-rc-compile.html)。请注意，你既可以定义 *longrun*（即由 s6 监督的守护进程，其行为与通过 `/etc/services.d` 方式定义的服务相同），也可以定义 *oneshot*（即只运行一次便退出的程序）。你的主服务很可能应该是 *longrun*，而不是 *oneshot*：因为你通常需要一个持续运行的守护进程。

这种新格式的优势在于，它允许你定义服务之间的依赖关系：如果 *B* 依赖于 *A*，那么 *A* 会先启动，等 *A* 就绪后，*B* 才会启动；当容器收到退出指令时，则会先停止 *B*，再停止 *A*。如果你的架构比较复杂，包含多个相互依赖的进程，或者需要按照精确的顺序混合使用 *oneshot* 和 *longrun* 服务，那么这种方式可能正适合你。

上面的示例可以改写为以下形式：

`/etc/s6-overlay/s6-rc.d/myapp/type`：

```
longrun
```

`/etc/s6-overlay/s6-rc.d/myapp/run`：

```
#!/command/execlineb -P
nginx -g "daemon off;"
```

`/etc/s6-overlay/user-bundles.d/user/contents.d/myapp`：空文件。
（这会将 `myapp` 添加到 s6-rc 在容器启动时需要启动的服务集合中。）

`/etc/s6-overlay/s6-rc.d/myapp/dependencies.d/base`：空文件。
（这会告知 s6-rc，只有在所有基础服务都准备就绪后才能启动 `myapp`，从而避免竞态条件。）

我们建议你切换到新格式。但如果你不需要它带来的优势，也可以继续使用 `/etc/services.d` 中的常规服务目录，效果同样很好。

### <a id="setting-the-exit-code-of-the-container-to-the-exit-code-of-your-main-service"></a>将容器的退出代码设置为主服务的退出代码

如果你将主服务作为 CMD 运行，则无需进行任何额外操作：当 CMD 退出或执行 `docker stop` 时，容器自然会以与服务相同的退出代码退出。（不过需要注意，在执行 `docker stop` 时，你的服务会收到 SIGTERM 信号，此时退出代码完全取决于服务如何处理该信号：它可以捕获该信号并以 0 退出，也可以捕获该信号并以其他代码退出，还可以不捕获该信号，让 shell 使用该信号对应的退出代码退出——通常为 130。）

但是，如果你将主服务作为受监督的服务运行，情况就有所不同。当你发送 `docker stop` 命令时，需要告知容器应使用哪个退出代码。为此，你需要编写一个 `finish` 脚本：

* 如果你的服务是 `/etc/services.d` 中的传统服务，则需要创建一个可执行的 `/etc/services.d/myapp/finish` 脚本。
* 如果你的服务是 s6-rc 服务，则需要创建 `/etc/s6-overlay/s6-rc.d/myapp/finish` 文件，并在其中编写脚本（该文件可以是可执行文件，也可以不是）。

服务退出时会运行此 `finish` 脚本，并向其传递两个参数：

* 第一个参数是服务的退出代码；如果服务因未捕获的信号而被终止，则该参数为 256。
* 第二个参数仅在服务因未捕获的信号而被终止时才有意义，其值为该信号的编号。

在 `finish` 脚本中，你只需将希望容器使用的退出代码写入 `/run/s6-linux-init-container-results/exitcode` 文件即可。

例如，上面 `myapp` 服务的 `finish` 脚本可以写成这样：

```sh
#!/bin/sh

if test "$1" -eq 256 ; then
  e=$((128 + $2))
else
  e="$1"
fi

echo "$e" > /run/s6-linux-init-container-results/exitcode
```

当你向容器发送 `docker stop` 命令时，`myapp` 服务将被终止，并运行此脚本。脚本会将 `myapp` 的退出代码（如果 `myapp` 捕获了 TERM 信号）或 130（如果 `myapp` 没有捕获 TERM 信号）写入特殊文件 `/run/s6-linux-init-container-results/exitcode`。在容器关闭流程结束时，s6-overlay 会读取该文件，容器随后将以其中的值作为退出代码退出。

### <a id="fixing-ownership-and-permissions"></a>修复所有权和权限

本节介绍的是 s6-overlay v3 之前版本中的一项功能。fix-attrs 在 v3 中仍受支持，但已被弃用，原因有很多：其中之一是，如果可以通过静态方式完成所有权设置，通常就不应该在运行时动态修改所有权。另一个原因是它无法在使用 USER 的容器中正常工作。现在，我们建议不要使用 fix-attrs，而是在运行容器之前，提前处理宿主机挂载目录的所有权和权限。这项工作应在 Dockerfile 中完成，因为此时你已经掌握了所有必要信息。

尽管如此，下面仍然保留了我们为早期版本编写的说明，这些内容目前仍然适用（但请不要再依赖这种方式）：

有时，在继续执行后续操作之前，修复所有权和权限会很有用。例如，你可能已经将宿主机上的某个文件夹挂载或映射到了容器内部。我们的 overlay 提供了一种解决此问题的方法，即使用 `/etc/fix-attrs.d` 中的文件。
fix-attrs 文件采用以下格式：

```
path recurse account fmode dmode
```

* `path`：文件或目录路径。
* `recurse`：（设置为 `true` 或 `false`）如果指定路径是文件夹，是否递归处理其中包含的所有文件和文件夹。
* `account`：目标账户。如果找不到指定账户，可以设置备用的 `uid:gid`。例如，`nobody,32768:32768` 会首先尝试使用 `nobody` 账户，如果找不到，则回退到 `uid 32768`。例如，假设 `daemon` 账户的 `UID=2` 且 `GID=2`，那么 `account` 字段可以使用以下值：
  * `daemon:                UID=2     GID=2`
  * `daemon,3:4:            UID=2     GID=2`
  * `2:2,3:4:               UID=2     GID=2`
  * `daemon:11111,3:4:      UID=2     GID=11111`
  * `11111:daemon,3:4:      UID=11111 GID=2`
  * `daemon:daemon,3:4:     UID=2     GID=2`
  * `daemon:unexisting,3:4: UID=2     GID=4`
  * `unexisting:daemon,3:4: UID=3     GID=2`
  * `11111:11111,3:4:       UID=11111 GID=11111`
* `fmode`：目标文件权限模式。例如，`0644`。
* `dmode`：目标目录权限模式。例如，`0755`。

以下是一些可正常工作的示例：

`/etc/fix-attrs.d/01-mysql-data-dir`：

```
/var/lib/mysql true mysql 0600 0700
```

`/etc/fix-attrs.d/02-mysql-log-dirs`：

```
/var/log/mysql-error-logs true nobody,32768:32768 0644 2700
/var/log/mysql-general-logs true nobody,32768:32768 0644 2700
/var/log/mysql-slow-query-logs true nobody,32768:32768 0644 2700
```

### <a id="executing-initialization-and-finalization-tasks"></a>执行初始化和清理任务

以下是旧的实现方式：

在修复文件属性（通过 `/etc/fix-attrs.d/`）之后，以及启动用户提供的服务（通过 s6-rc 或 `/etc/services.d`）之前，我们的 overlay 会执行 `/etc/cont-init.d` 中找到的所有脚本。例如：

[`/etc/cont-init.d/02-confd-onetime`](https://github.com/just-containers/nginx-loadbalancer/blob/master/rootfs/etc/cont-init.d/02-confd-onetime):

```
#!/command/execlineb -P

with-contenv
s6-envuidgid nginx
multisubstitute
{
  import -u -D0 UID
  import -u -D0 GID
  import -u CONFD_PREFIX
  define CONFD_CHECK_CMD "/usr/sbin/nginx -t -c {{ .src }}"
}
confd --onetime --prefix="${CONFD_PREFIX}" --tmpl-uid="${UID}" --tmpl-gid="${GID}" --tmpl-src="/etc/nginx/nginx.conf.tmpl" --tmpl-dest="/etc/nginx/nginx.conf" --tmpl-check-cmd="${CONFD_CHECK_CMD}" etcd
```

这种方式目前仍然受支持。不过，现在有一种更加通用且高效的实现方式：将一次性初始化和清理任务编写为 s6-rc 服务。在 `/etc/s6-overlay/s6-rc.d` 中添加服务定义目录，将这些服务加入 `user` bundle（这样它们就会在容器启动时实际运行），并让它们依赖 `base` bundle（这样它们就只会在 `base` 启动之后运行）。

有关 s6-rc 的所有信息都可以在[这里](https://skarnet.org/software/s6-rc/)找到。

容器启动时，操作将按以下顺序执行：

* （已弃用）根据 `/etc/fix-attrs.d` 中的文件修复文件属性。
* （传统方式）依次运行 `/etc/cont-init.d` 中的一次性初始化脚本。
* s6-rc 按照依赖关系定义的顺序启动 `user` bundle 中的服务。服务可以是 oneshot（初始化任务），也可以是 longrun（在容器整个生命周期内持续运行的守护进程）。如果服务依赖于 `base`，则可以保证它们在此阶段启动，而不会提前启动；如果没有这种依赖关系，它们可能会更早启动，从而导致竞态条件。因此，建议始终让这些服务依赖于 `base`。
* （传统方式）启动 `/etc/services.d` 中的 longrun 服务。
* 启动具有正确依赖关系的 `user2` bundle 中的服务。
  （如果你没有使用 `/etc/services.d`，或者不确定是否需要使用 `user2`，则完全不必考虑它，只需使用 `user` 即可。）

当容器停止时，无论是管理员发送了停止命令，还是 CMD 已经退出，操作都会按照相反的顺序执行：

* 停止具有正确依赖关系的 `user2` bundle 中的服务。
* （传统方式）停止 `/etc/services.d` 中的 longrun 服务。
* 按照依赖关系定义的顺序停止所有 s6-rc 服务。对于 oneshot 服务，这意味着执行其源定义目录中的 `down` 脚本；s6-rc 正是通过这种方式执行清理任务的。
* （传统方式）依次运行 `/etc/cont-finish.d` 中的一次性清理脚本。

`user2` bundle 的作用是允许其中声明的用户服务在 `/etc/services.d` 中的服务之后启动。为此，`user2` 中的每个服务都需要声明对 `legacy-services` 的依赖。换句话说，如果你希望服务 `foobar` 延后启动，需要执行以下操作：

* 像其他 s6-rc 服务一样，在 `/etc/s6-overlay/s6-rc.d/foobar` 中定义该服务。
* 添加文件 `/etc/s6-overlay/s6-rc.d/foobar/dependencies.d/legacy-services`。
* 添加文件 `/etc/s6-overlay/user-bundles.d/user2/contents.d/foobar`。

这样就能确保 `foobar` 在 `/etc/services.d` 中的所有服务启动之后才启动。

### <a id="writing-an-optional-finish-script"></a>编写可选的 finish 脚本

默认情况下，在 `/etc/services.d` 中创建的服务会自动重启。如果某个服务在退出时应该使容器停止，那么最好将其作为 CMD 运行。不过，如果你更希望将它作为受监督的服务运行，就需要编写一个 `finish` 脚本，该脚本会在服务停止时执行。要停止容器，必须调用 `/run/s6/basedir/bin/halt` 命令。以下是一个 `finish` 脚本示例：

`/etc/services.d/myapp/finish`：

```
#!/command/execlineb -S0

foreground { redirfd -w 1 /run/s6-linux-init-container-results/exitcode echo 0 }
/run/s6/basedir/bin/halt
```

脚本的第一行会将 `0` 写入 `/run/s6-linux-init-container-results/exitcode` 文件。
第二行会停止容器。当你在容器内部通过 `/run/s6/basedir/bin/halt` 命令停止容器时，系统会读取 `/run/s6-linux-init-container-results/exitcode`，并将其中的内容用作启动该容器的 `docker run` 命令的退出代码。
如果该文件不存在，或者容器因执行 `docker stop` 或其他原因而停止，则退出代码默认为 0。

你也可以在 \`finish\` 脚本中执行更复杂的操作。例如，下面的脚本只有在服务以非零代码退出时才会停止容器：

`/etc/services.d/myapp/finish`：

```
#!/command/execlineb -S1
if { eltest ${1} -ne 0 -a ${1} -ne 256 }
/run/s6/basedir/bin/halt
```

请注意，通常情况下，\`finish\` 脚本只应在守护进程退出后用于执行本地清理操作。如果某个服务重要到其退出时必须停止容器，我们强烈建议将其作为 CMD 运行。

### <a id="logging"></a>日志记录

每个服务都可以拥有专属的日志记录器。日志记录器是一种 s6 服务，它会自动读取服务的 *stdout*，并将数据写入你指定位置的文件中，同时自动轮转日志文件。请注意，守护进程通常将日志写入 stderr，而不是 stdout。因此，为了捕获 *stderr*，你应该在服务的 run 脚本开头使用 shell 中的 `exec 2>&1`，或者在 execline 中使用 `fdmove -c 2 1`。

s6-overlay 提供了一个名为 `logutil-service` 的实用工具，它是 [`s6-log`](https://skarnet.org/software/s6/s6-log.html) 程序的封装器。
该辅助工具会执行以下操作：

* 读取 `S6_LOGGING_SCRIPT` 中包含的日志脚本，并据此确定 s6-log 应如何处理日志。
* 将权限降至 `nobody` 用户（如果该用户不存在，则默认使用 `65534:65534`）。
* 清理所有环境变量。
* 执行 s6-log。

随后，s6-log 将持续运行，不断读取服务输出的数据，并将其写入你为 `logutil-service` 指定的目录。

请注意：

* 由于权限会自动降低，因此无需使用 `s6-setuidgid` 切换用户。
* 你需要确保日志目录满足以下任一条件：
  * 目录已经存在，并且 `nobody` 用户具有写入权限。
  * 目录尚不存在，但其父目录具有允许 `nobody` 用户写入的权限。

你可以在 `cont-init.d` 脚本中创建日志目录，也可以通过 s6-rc oneshot 服务创建。
以下是使用旧方式实现的带日志记录功能的 `myapp` 服务示例：

`/etc/cont-init.d/myapp-log-prepare`：

```sh
#!/bin/sh -e
mkdir -p /var/log/myapp
chown nobody:nogroup /var/log/myapp
chmod 02755 /var/log/myapp
```

`/etc/services.d/myapp/run`：

```sh
#!/bin/sh
exec 2>&1
exec mydaemon-in-the-foreground-and-logging-to-stderr
```

`/etc/services.d/myapp/log/run`：

```sh
#!/bin/sh
exec logutil-service /var/log/myapp
```

下面是使用 s6-rc 实现的相同服务 \`myapp\`。

`/etc/s6-overlay/s6-rc.d/myapp-log-prepare/dependencies.d/base`：空文件

`/etc/s6-overlay/s6-rc.d/myapp-log-prepare/type`：

```
oneshot
```

`/etc/s6-overlay/s6-rc.d/myapp-log-prepare/up`：

```
if { mkdir -p /var/log/myapp }
if { chown nobody:nogroup /var/log/myapp }
chmod 02755 /var/log/myapp
```

<details><summary>(Click here for an explanation of the weird syntax
or if you don't understand why your `up` file isn't working.)</summary>
<p>

（详细说明开始。）

`up` 和 `down` 文件比较特殊：它们不是 shell 脚本，而是由 [execlineb](https://skarnet.org/software/execline/execlineb.html) 解释执行的单行命令。你不需要深入了解 execline，只需记住，`up` 文件中只能包含一行命令。如果你需要执行包含多条指令的脚本，可以按照以下步骤操作：

* 使用你选择的编程语言，在你选择的位置编写脚本。
* 将脚本设置为可执行文件。
* 在 `up` 文件中调用该脚本。

通常，你可以按照以下方式为 `myapp-log-prepare` 编写 `up` 文件：

`/etc/s6-overlay/s6-rc.d/myapp-log-prepare/up`：

```
/etc/s6-overlay/scripts/myapp-log-prepare
```

`/etc/s6-overlay/scripts/myapp-log-prepare`：（需要设置为可执行文件）

```sh
#!/bin/sh -e
mkdir -p /var/log/myapp
chown nobody:nogroup /var/log/myapp
chmod 02755 /var/log/myapp
```

实际脚本的位置可以任意指定，只需确保它与你在 `up` 文件中填写的路径一致即可。

不过，在这个示例中，脚本足够简单，可以直接完整地写入 `up` 文件，而不会让内容变得过于复杂或难以理解。因此，我们选择将其作为示例，以说明 `up` 文件还可以完成更多操作，只要你愿意尝试即可。你可以在[这里](https://skarnet.org/software/execline/)阅读 execline 语言的完整文档。

（详细说明结束。再次点击上方的三角形即可折叠此部分。）

</p>
</details>

`/etc/s6-overlay/s6-rc.d/myapp/dependencies.d/base`：空文件

`/etc/s6-overlay/s6-rc.d/myapp-log/dependencies.d/myapp-log-prepare`：空文件

`/etc/s6-overlay/s6-rc.d/myapp/type`：

```
longrun
```

`/etc/s6-overlay/s6-rc.d/myapp/run`：

```sh
#!/bin/sh
exec 2>&1
exec mydaemon-in-the-foreground-and-logging-to-stderr
```

`/etc/s6-overlay/s6-rc.d/myapp/producer-for`：

```
myapp-log
```

`/etc/s6-overlay/s6-rc.d/myapp-log/type`：

```
longrun
```

`/etc/s6-overlay/s6-rc.d/myapp-log/run`：

```sh
#!/bin/sh
exec logutil-service /var/log/myapp
```

`/etc/s6-overlay/s6-rc.d/myapp-log/consumer-for`：

```
myapp
```

`/etc/s6-overlay/s6-rc.d/myapp-log/pipeline-name`：

```
myapp-pipeline
```

`/etc/s6-overlay/user-bundles.d/user/contents.d/myapp-pipeline`：空文件

文件可真不少！下面总结一下这些配置的含义：

* myapp-log-prepare 是一个 oneshot 服务，用于准备日志目录。
  它是 myapp-log 的依赖项，因此会在 myapp-log 启动*之前*启动。
* myapp 是 myapp-log 的生产者，而 myapp-log 是 myapp 的消费者，因此 myapp 写入其 stdout 的内容会传递到 myapp-log 的 stdin。两者都是 longrun 服务，也就是说，它们是由 s6 监督的守护进程。
* `myapp | myapp-log` 管道被命名为 `myapp-pipeline`，并且该名称已声明为 `user` bundle 的一部分，因此容器启动时就会启动此管道。
* `myapp-log-prepare`、`myapp-log` 和 `myapp` 都依赖于 `base` bundle，这意味着只有在系统真正准备就绪、可以启动它们时，这些服务才会启动。

这种方式实现的功能与 `/etc/cont-init.d` 加 `/etc/services.d` 的方式基本相同，但底层结构更加简洁，并且能够处理复杂得多的依赖关系图。因此，只要有机会，我们就建议你熟悉使用 [s6-rc](https://skarnet.org/software/s6-rc/) 声明服务和日志记录器的方式。服务定义目录的完整语法，包括声明服务属于 longrun 还是 oneshot、声明管道，以及根据需要添加服务专属的超时时间等，都可以在[这里](https://skarnet.org/software/s6-rc/s6-rc-compile.html#source)找到。

### <a id="dropping-privileges"></a>降低权限

在执行服务时，无论是普通服务还是日志记录器，一个良好的实践都是在执行之前降低其权限。
`s6` 已经包含了专门用于执行此类操作的实用工具：

在 `execline` 中：

```
#!/command/execlineb -P
s6-setuidgid daemon
myservice
```

在 `sh` 中：

```sh
#!/bin/sh
exec s6-setuidgid daemon myservice
```

如果你想进一步了解这些工具，请参阅：
[`s6-setuidgid`](http://skarnet.org/software/s6/s6-setuidgid.html)、
[`s6-envuidgid`](http://skarnet.org/software/s6/s6-envuidgid.html) 和
[`s6-applyuidgid`](http://skarnet.org/software/s6/s6-applyuidgid.html)。

### <a id="container-environment"></a>容器环境

如果你希望自定义脚本能够访问容器环境变量，可以使用 `with-contenv` 辅助工具。它会将所有这些环境变量注入脚本的执行环境中，例如：

`/etc/cont-init.d/01-contenv-example`：

```sh
#!/command/with-contenv sh
env
```

此脚本将输出容器环境变量的内容。

### <a id="read-only-root-filesystem"></a>只读根文件系统

较新版本的 Docker 允许在根文件系统为只读的情况下运行容器。如果你的容器属于这种情况，应设置 `S6_READ_ONLY_ROOT=1`，以告知 s6-overlay 不要尝试写入某些目录，而是将相关内容复制到挂载在 `/run` 上的 tmpfs 中。

请注意，s6-overlay 假定：

* `/run` 已存在且可写。如果不满足这一条件，它会尝试在此处挂载 tmpfs。
* `/var/run` 是指向 `/run` 的符号链接，以兼容旧版本。如果不是，s6-overlay 会自动将其设置为符号链接。

通常情况下，Docker 的默认设置已经会在 `/run` 中提供合适的 tmpfs。

### <a id="customizing-s6-overlay-behaviour"></a>自定义 s6-overlay 的行为

可以通过向执行上下文提供一组预先定义的环境变量，以某种方式调整 s6-overlay 的行为：

* `PATH`（默认值 = `/command:/usr/bin:/bin`）：
  这是容器中所有服务（包括 CMD）使用的默认 PATH。如果有许多服务依赖存储在其他目录中的二进制文件（例如 `/usr/sbin`），可以设置此变量。请注意，如果你提供的路径中尚未包含 `/command`、`/usr/bin` 和 `/bin`，这些目录始终会被添加进去。
* `S6_KEEP_ENV`（默认值 = 0）：如果设置此变量，则不会重置环境变量，整个监督树都会看到原始环境变量集合。此设置会使 `with-contenv` 变成空操作。
* `S6_LOGGING`（默认值 = 0）：
  * **`0`**：所有内容都输出到 stdout/stderr。
  * **`1`**：使用内部的 `catch-all` 日志记录器，并将所有内容持久化保存到该记录器中，其位置为 `/var/log/s6-uncaught-logs`。以 CMD 运行的任何程序仍会将输出发送到 stdout/stderr。
  * **`2`**：使用内部的 `catch-all` 日志记录器，并将所有内容持久化保存到该记录器中，包括 CMD 的输出。不会向 stdout/stderr 写入任何内容。
* `S6_CATCHALL_USER`（默认值 = root）：如果设置了此变量，且 `S6_LOGGING` 为 1 或 2，则 catch-all 日志记录器将以该用户身份运行。该用户必须在镜像的 `/etc/passwd` 中定义。任何程度的权限隔离都有助于提升安全性。
* `S6_BEHAVIOUR_IF_STAGE2_FAILS`（默认值 = 0）：用于决定某个服务脚本执行失败时容器应采取什么操作。以下情况均包括在内：
  * 早期 stage2 钩子以非零状态码退出（默认情况下没有钩子）
  * `fix-attrs` 中的任何操作失败
  * 任何旧式 `/etc/cont-init.d` 或新式 [s6-rc](https://skarnet.org/software/s6-rc/) oneshot 服务执行失败
  * 任何旧式 `/etc/services.d` 或新式 [s6-rc](https://skarnet.org/software/s6-rc/) longrun 服务被标记为需要就绪通知，但未能在规定时间内变为 *ready* 状态（参见下文的 `S6_CMD_WAIT_FOR_SERVICES_MAXTIME`）。`S6_BEHAVIOUR_IF_STAGE2_FAILS` 的有效值如下：
  * **`0`**：即使脚本执行失败，也静默继续。
  * **`1`**：继续运行，但显示一条令人不悦的错误警告。
  * **`2`**：停止容器。
* `S6_KILL_FINISH_MAXTIME`（默认值 = 5000）：在关闭期间，系统等待 `/etc/cont-finish.d` 中的脚本自然结束的最长时间（单位：毫秒）。超过此时间后，系统将向脚本发送 SIGKILL。请注意，`/etc/cont.finish.d` 中的脚本会按顺序执行，因此关闭流程可能需要为每个脚本分别等待 `S6_KILL_FINISH_MAXTIME` 毫秒。
* `S6_SERVICES_READYTIME`（默认值 = 50）：对于在 `/etc/services.d` 中声明的服务，服务启动与服务可被检测为就绪之间不可避免地存在竞争条件。为避免这种情况，系统会在检测服务是否就绪之前短暂休眠，默认时间为 50 毫秒。如果机器速度较慢或负载较高，你可能会遇到类似 `s6-svwait: fatal: unable to s6_svstatus_read: No such file or directory` 的错误。遇到这种情况时，可以通过 `S6_SERVICES_READYTIME` 变量设置更长的休眠时间（单位：毫秒）。请注意，此设置仅适用于 `/etc/services.d`；s6-rc 不受此竞争条件影响。
* `S6_SERVICES_GRACETIME`（默认值 = 3000）：在关闭期间，`s6` 等待 `/etc/services.d` 中声明的服务退出的最长时间（单位：毫秒）。等待结束后，才会继续执行其余关闭流程。
* `S6_KILL_GRACETIME`（默认值 = 3000）：在关闭流程的最后阶段，当所有进程都已收到 TERM 信号后，`s6` 等待这些进程退出的最长时间（单位：毫秒）。超过此时间后，将发送 `KILL` 信号，以确保所有进程都已终止。
* `S6_LOGGING_SCRIPT`（默认值 = "n20 s1000000 T"）：此环境变量决定日志的记录内容和方式。默认情况下，每行日志前都会添加 ISO8601 时间戳；当前日志文件达到 1mb 时会进行轮转，最多保留 20 个归档文件。
* `S6_CMD_ARG0`（默认值 = 未设置）：此环境变量的值会添加到 Docker 传递的所有 `CMD` 参数之前。如果你正在将现有镜像迁移到 s6-overlay，并希望它能够直接替换原有配置，可以使用此变量：将其设置为之前使用的 ENTRYPOINT 的值，有助于完成迁移。
* `S6_CMD_USE_TERMINAL`（默认值 = 0）：如果你的 CMD 需要终端来输出内容（通常是在使用 `docker run -it` 运行容器时），并且你已将 `S6_LOGGING` 设置为非零值，则将此变量设置为 **1**。此设置会使 CMD 的输出直接显示在终端中，但代价是这些输出不会被记录到日志中。默认情况下（此变量为 **0** 或未设置时），只要 `S6_LOGGING` 为非零值，CMD 的 stdout 和 stderr 就会被记录到日志中。这意味着即使你在交互式终端中运行容器，这些输出也会被重定向到管道。
* `S6_FIX_ATTRS_HIDDEN`（默认值 = 0）：控制 `fix-attrs.d` 脚本如何处理文件和目录。
  * **`0`**：排除隐藏文件和目录。
  * **`1`**：处理所有文件和目录。
* `S6_CMD_WAIT_FOR_SERVICES`（默认值 = 0）：默认情况下，容器启动时会启动 `/etc/services.d` 中的服务，然后继续启动 `user2` bundle 和 CMD（如果已定义）。但是，如果 `S6_CMD_WAIT_FOR_SERVICES` 为非零值，容器启动流程就会等待 `/etc/services.d` 中的服务全部达到 *ready* 状态，然后才继续执行后续启动流程。请注意，只有当 `/etc/services.d` 中的服务向 s6 [发送就绪通知](https://skarnet.org/software/s6/notifywhenup.html)时，此设置才有意义。
* `S6_CMD_WAIT_FOR_SERVICES_MAXTIME`（默认值 = 0，即无限制）：服务启动所允许的最长时间（单位：毫秒），超过此时间后才会继续执行 CMD。如果某些服务可能无限期阻塞，而你希望在规定时间后仍未全部启动时让容器启动失败，可以将此变量设置为正数。请注意，此值还包括设置旧式容器初始化脚本（`/etc/cont-init.d`）和服务（`/etc/services.d`）所花费的时间，因此在计算合适的值时应将这些时间考虑在内。在 s6-overlay 3.1.6.2 及更早版本中，默认值为 5000（5 秒），但这一设置导致的不必要容器启动失败多于其解决的问题。因此，现在默认不再设置超时时间：s6-overlay 会根据需要持续等待，直到所有服务都启动完成。
* `S6_READ_ONLY_ROOT`（默认值 = 0）：在根文件系统为只读的容器中运行时，将此环境变量设置为 **1**，以告知 init stage 2 在尝试更改权限等操作之前，应先将用户提供的初始化脚本从 `/etc` 复制到 `/run/s6/etc`。更多信息请参阅[只读根文件系统](#read-only-root-filesystem)。
* `S6_SYNC_DISKS`（默认值 = 0）：将此环境变量设置为 **1**，以告知 init stage 3 在停止容器之前尝试同步文件系统。注意：此操作可能会同步主机上的所有文件系统。
* `S6_STAGE2_HOOK`（默认值 = none）：如果设置了此变量，其内容将被解释为一段 shell 代码，并在 stage 2 早期阶段、服务启动之前执行。例如，可以使用它在运行时动态修改服务数据库，然后立即对其进行编译并运行。如果钩子程序以非零状态码退出，且 `S6_BEHAVIOUR_IF_STAGE2_FAILS` 大于或等于 2，容器将立即停止。请注意，运行错误的钩子程序可能导致容器无法正常启动，甚至危及安全。因此，只有在完全清楚自己在做什么时才应使用此变量。如有疑问，请勿设置此变量。
* `S6_VERBOSITY`（默认值 = 2）：控制容器启动和停止时 s6-rc 以及其他可能相关工具的输出详细程度。默认值 2 通常会输出较详细的信息，包括服务的启动和停止操作。降低此数值可以减少容器输出的信息：1 只输出警告和错误，0 只输出错误。你也可以将此数值提高到 5，以获得更详细的输出，例如跟踪和调试信息。不过，输出很快就会变得*非常*冗长，大多数用户都不需要如此详细的信息。
* `S6_CMD_RECEIVE_SIGNALS`（默认值 = 0）：决定发送到容器的信号应传递给容器的 pid 1 进程还是 CMD。默认情况下，例如执行 `docker stop` 时，TERM 信号会发送给容器的 pid 1 进程，从而触发完整的容器关闭流程。如果存在 CMD，它将是最后一批被终止的进程之一，只有在其他所有进程都停止且容器即将退出时才会被终止。如果此变量的值为 1 或更大，信号就会从 pid 1 转发给 CMD。这意味着 `docker stop` 会向 CMD 发送 SIGTERM，而容器只有在 CMD 终止后才会触发关闭流程。请注意，只有 SIGTERM、SIGQUIT、SIGINT、SIGUSR1、SIGUSR2、SIGPWR 和 SIGWINCH 会被转发；其他信号要么会被忽略，要么无法转发，必须由 pid 1 处理。请注意，使用此选项可能导致交互式 CMD 完全无法正常工作。换句话说，如果你正在终端中运行交互式 CMD，请勿设置此变量。不过，这通常不会造成问题，因为在这种情况下，你已经可以通过交互方式停止 CMD。
* `S6_YES_I_WANT_A_WORLD_WRITABLE_RUN_BECAUSE_KUBERNETES`（默认值 = 0）：是的，这个变量名确实很长，而且我们对此是认真的。如果将此变量设置为 1（或任何非零值），即使在以下情况下，s6-overlay 也会允许启动：`/run` 属于 uid 0 且对所有用户可写（权限为 0777），但容器却以非 root 用户身份运行。某些 Kubernetes 环境会强制采用这种配置。这种配置完全不安全，唯一的例外是 Kubernetes 会通过自身的安全机制确保隔离。因此，如果你确实处于这种环境中，可以设置此变量。s6-overlay 仍会输出一条（字面意义上的）鲜红色警告，但随后会继续启动。否则，默认情况下，当 s6-overlay 检测到这种不安全配置，且自身没有足够权限进行修复时，它会拒绝运行。
* `S6_WAIT_FOR_CLOSING_FD`（默认值 = 0）：如果将此变量设置为 3 或更大的值，该数值就代表一个文件描述符。你的容器管理器必须在启动容器时保持此文件描述符处于打开状态，并将其用作同步机制。具体来说，当读取此文件描述符时返回 EOF，就表示容器管理器已准备就绪，容器可以继续启动。某些 Docker 配置使用 fd 3 实现此功能；某些 systemd 配置则使用 fd 4。请查阅容器管理器的文档，确认是否需要这种同步机制。设置此变量后，s6-overlay 就会遵循相应协议。如果未设置此变量，或将其设置为 0（也可以是 1 或 2，但不建议这样做），s6-overlay 就不会尝试与容器管理器同步，而是尽可能快速地启动容器。
* `S6_RUNTIME_BUNDLEDIR`（默认值=`/etc/s6-overlay/user-bundles.d`）：如果设置了此变量，其值必须是一个目录路径，该目录包含 `user` 和 `user2` 两个子目录。这两个子目录必须是有效的 bundle 定义，其格式类似于 `/etc/s6-overlay/user-bundles.d/user`。在容器初始化时，`user` 和 `user2` bundle 的定义将分别从 `$S6_RUNTIME_BUNDLEDIR/user` 和 `$S6_RUNTIME_BUNDLEDIR/user2` 读取。
* `S6_RUNTIME_PROFILE`：如果设置了此变量，其值必须是 `/etc/cont-profile.d` 下某个子目录的名称。该子目录中必须包含一套完整的 `/etc/s6-overlay` 替代配置。换句话说，如果 `S6_RUNTIME_PROFILE` 的值为 `foobar`，那么 `/etc/cont-profile.d/foobar/s6-overlay` 必须存在，并且其中必须包含 `s6-rc.d` 和 `user-bundles.d` 目录，用于定义 `/etc/s6-overlay` 中所有服务的完整替代配置。与 `S6_RUNTIME_BUNDLEDIR` 相比，这是一个更早出现、功能更强大但也更复杂的自定义开关。你很可能不需要它，`S6_RUNTIME_BUNDLEDIR` 应该就能满足你的需求。

### <a id="syslog"></a>syslog

如果容器中运行的软件需要使用 syslog，请解压 `syslogd-overlay-noarch.tar.xz` 压缩包：解压后即可获得一个轻量级的 syslogd 模拟实现。日志会存储在 `/var/log/syslogd` 下的各个子目录中。例如，消息日志会存储在 `/var/log/syslogd/messages/` 目录中，最新的日志可以在 `/var/log/syslogd/messages/current` 文件中查看。这里使用日志目录而不是普通文件，是为了避免竞争条件，从而实现自动日志轮转。这是 [s6-log](https://skarnet.org/software/s6/s6-log.html) 提供的一项功能。

建议在镜像中添加 `syslog` 和 `sysllog` 用户，以实现权限隔离。如果这些用户存在，syslogd 模拟进程就会以相应用户的身份运行。否则，它们将默认使用 `32760:32760` 和 `32761:32761` 这两个数值型 uid/gid，而这些 ID 可能已经在你的系统中被占用。

## <a id="performance"></a>性能

* noarch 和 symlinks 压缩包都非常小。最大的压缩包是包含二进制文件的那个，大小约为 650 kB。
* 解压到 tmpfs 后，overlay 脚本约占用 120 kB，而 x86\\\_64 架构的二进制文件约占用 5.7 MB。
* 我们尚未测量执行 `docker run` 后容器启动并进入运行状态所需的时间，但你会发现它启动得很快。与之前版本的 s6-overlay 相比，新版本速度更快，延迟也更少。此外，如果你将 `/etc/cont-init.d` 中的脚本转换为 s6-rc 格式，它们就可以并行运行，从而进一步提升性能。如果你有性能基准测试数据，请发送给我们！

## <a id="verifying-downloads"></a>验证下载文件

s6-overlay 的发布版本提供了校验和文件，你可以使用 SHA256 来验证下载文件：

```sh
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-noarch.tar.xz /tmp
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-noarch.tar.xz.sha256 /tmp
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-x86_64.tar.xz /tmp
ADD https://github.com/just-containers/s6-overlay/releases/download/v${S6_OVERLAY_VERSION}/s6-overlay-x86_64.tar.xz.sha256 /tmp
RUN cd /tmp && sha256sum -c *.sha256
```

## <a id="notes"></a>备注

### <a id="user-directive"></a>`USER` 指令

从 3.2.3.2 版本开始，s6-overlay 对以非 `root` 用户身份运行提供了有限支持：

* `fix-attrs` 和 `logutil-service` 等工具可能无法正常工作（它们依赖于更改 UID 的能力）。
* syslogd 模拟实现将无法工作。

一般来说，如果你运行的是一个包含主应用程序和一两个辅助服务的简单容器，并且你习惯使用 `USER` 指令运行容器，那么使用该指令可能会带来好处。但是，如果你运行的服务不止几个，或者使用的守护进程需要具备完整 Unix 基础设施的真实系统环境，那么使用 USER 可能并不是一个好选择。此时，在容器中的各个服务之间实施权限隔离会更有利。

### <a id="terminal-support"></a>终端支持

一般来说，你*不应该*使用 `docker run -it` 运行容器。允许通过控制台访问容器是一种不好的实践。不过，如果你的 CMD 具有交互性并且需要终端，s6-overlay 会尽可能提供支持。但由于终端本身的特性，很难保证所有情况下都能完美运行。

尤其是当你使用多层虚拟化环境，并且其他层已经通过各自的方式处理终端问题时，例如在 qemu 下运行 s6-overlay，那么 `docker run -it` 几乎肯定无法正常工作。不过，容器启动后，你应该始终可以通过 `docker exec -it containername /bin/sh` 访问容器内部的交互式 shell。

使用 ^C 停止容器时，也存在同样的限制。通常情况下，容器通过 `docker stop` 停止，或者在 CMD 退出时停止；^C 并不是官方支持的容器停止方式。无论容器是否使用 `-it` 运行，s6-overlay 都会*尝试*在收到 ^C 时正常退出，但遗憾的是，某些情况下确实无法做到这一点。

## <a id="releases"></a>发布版本

在 Releases 选项卡中，我们提供了多个压缩包：

* `s6-overlay-noarch.tar.xz`：s6-overlay 脚本。
* `s6-overlay-${arch}.tar.xz`：适用于平台 *\${arch}* 的二进制文件。
  这些文件采用静态编译，可在任何 Linux 发行版上运行。
* `s6-overlay-symlinks-noarch.tar.xz`：指向 s6-overlay 脚本的 `/usr/bin` 符号链接。完全可选。
* `s6-overlay-symlinks-arch.tar.xz`：指向 skaware 二进制文件的 `/usr/bin` 符号链接。完全可选。
* `syslogd-overlay-noarch.tar.xz`：syslogd 仿真实现。完全可选。
* `s6-overlay-${version}.tar.xz`：s6-overlay 源代码。如果想自行构建 s6-overlay，请下载此文件。

我们至少提供以下架构的二进制文件：x86\_64、aarch64、arm32、i486、i686、riscv64 和 s390x。
完整的受支持架构列表请参阅 [conf/toolchains](https://github.com/just-containers/s6-overlay/blob/master/conf/toolchains)。

### <a id="which-architecture-to-use-depending-on-your-targetarch"></a>根据 TARGETARCH 选择对应的架构

`s6-overlay-${arch}.tar.xz` 压缩包中的 `${arch}` 部分采用的是 gcc 的命名约定，而不是 Docker 使用的命名约定。（在这个领域，每个人都会根据自己的需求采用不同的方案，没有哪种方案绝对优于其他方案，但 Docker 的命名方式比其他方案*更差*，因为其命名不一致。对我们来说，gcc 的命名约定更合适，因为它大大简化了构建过程，也让构建配置更易于维护。）

如果你使用的是 Docker 提供的 TARGETARCH 值，下表可以帮助你找到对应的压缩包：

| \\\${TARGETARCH} | \\\${arch} | 备注               |
| :--------------- | :--------- | :--------------- |
| amd64            | x86\\\_64  |                  |
| arm64            | aarch64    |                  |
| arm/v7           | arm        | armv7（软浮点）       |
| arm/v6           | armhf      | Raspberry Pi 1   |
| 386              | i686       | 适用于非常老旧的硬件的 i486 |
| riscv64          | riscv64    |                  |
| s390x            | s390x      |                  |

如果你需要其他架构，请告诉我们，我们会尽力为其创建工具链。特别是，我们知道 armv7 的情况比较复杂，需要根据具体的目标平台配置一系列选项。（这也是 Docker 的命名系统不够理想的原因之一，不过严格来说，gcc 的命名系统在这方面也好不到哪里去。）

## <a id="contributing"></a>参与贡献

无论采用哪种方式都欢迎！欢迎提交 issue 和 Pull Request，我们欢迎所有贡献者！

## <a id="building-the-overlay-yourself"></a>自行构建 overlay

* 下载 \\\[s6-overlay 源代码]。
* 查看 [conf/defaults.mk](https://github.com/just-containers/s6-overlay/blob/master/conf/defaults.mk) 文件，了解可以修改的变量。请勿直接修改该文件。
* 运行 `make`，并在其后指定要设置的变量。例如，运行 `make ARCH=riscv64-linux-musl`，即可为 RISCV64 构建 overlay。
* 生成的压缩包将存放在 `output` 子目录中，除非你修改了 `OUTPUT` 变量。

## <a id="upgrade-notes"></a>升级说明

请参阅 [CHANGELOG](https://github.com/just-containers/s6-overlay/blob/master/CHANGELOG.md)。
