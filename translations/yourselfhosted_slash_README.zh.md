# <a id="slash"></a>Slash

**Slash** 是一个开源、自托管平台，旨在帮助你整理、管理和分享最重要的链接。你可以轻松创建可自定义、易于阅读和记忆的快捷链接，从而简化链接管理。使用标签对链接进行分类，并轻松地与团队成员或公众分享。

![演示](https://raw.githubusercontent.com/yourselfhosted/slash/main/docs/assets/demo.png)

## <a id="background"></a>背景

在当今的工作环境中，重要信息往往以链接的形式散落在云端。我们深知，为了找到一个正确的链接，不断翻阅电子邮件、消息和网站是多么令人烦恼。链接往往冗长、复杂，而且很容易淹没在大量信息中。记住和分享这些链接也并非易事。

因此，我们开发了 Slash，将这些链接转换为易于访问、查找和分享的快捷链接（例如 `s/shortcut`）。告别混乱的链接管理，让 Slash 为你的日常在线工作流程带来井然有序的体验。

![链接混乱](https://raw.githubusercontent.com/yourselfhosted/slash/main/docs/assets/link-chaos.png)

## <a id="features"></a>功能特性

* * 为任意 URL 创建可自定义的 `s/` 短链接。
* 公开分享短链接，或仅与团队成员分享。
* 查看链接流量及来源的分析数据。
* 通过浏览器扩展轻松访问快捷链接。
* 通过 Collection 在任何浏览器中与任何人分享快捷链接。
* 开源、自托管解决方案。

## <a id="deploy-with-docker-in-seconds"></a>几秒钟即可通过 Docker 部署

```bash
docker run -d --name slash -p 5231:5231 -v ~/.slash/:/var/opt/slash yourselfhosted/slash:latest
```

了解更多信息，请参阅 [使用 Docker 自托管 Slash](https://github.com/yourselfhosted/slash/blob/main/docs/install.md)。通过 Slash 的[快捷链接](https://github.com/yourselfhosted/slash/blob/main/docs/getting-started/shortcuts.md)和[集合](https://github.com/yourselfhosted/slash/blob/main/docs/getting-started/collections.md)入门。

## <a id="browser-extension"></a>浏览器扩展

Slash 提供了一个浏览器扩展，让你可以在搜索栏中使用快捷链接，直接跳转到对应的 URL。

了解更多信息，请参阅 [Slash 的浏览器扩展](https://github.com/yourselfhosted/slash/blob/main/docs/install-browser-extension.md)。

### <a id="chromium-based-browsers"></a>基于 Chromium 的浏览器

对于基于 Chromium 的浏览器（Chrome、Edge、Arc 等），你可以从 [Chrome 网上应用店](https://chrome.google.com/webstore/detail/slash/ebaiehmkammnacjadffpicipfckgeobg)安装此扩展。

### <a id="firefox"></a>Firefox

对于 Firefox，你可以从 [Firefox 附加组件](https://addons.mozilla.org/firefox/addon/your-slash/)安装此扩展。
