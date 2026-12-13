# <a id="awesome-dockerawesome"></a>Awesome Docker[![Awesome](https://camo.githubusercontent.com/3418ba3754faddfb88c5cbdc94c31ad670fc693c8caa59bc2806c9836acc04e4/68747470733a2f2f617765736f6d652e72652f62616467652e737667)](https://awesome.re/)

[中文](https://github.com/arch3rPro/Awesome-Docker/blob/main/README_ZH.md) | [English](https://github.com/arch3rPro/Awesome-Docker/blob/main/README.md)

这是一个 Docker 资源合集，旨在帮助开发者、运维人员和技术团队更好地使用 Docker 技术。本项目涵盖了从入门教程到高级实践的各类资源，包括官方文档、管理工具、安全指南、最佳实践等。无论你是 Docker 初学者还是经验丰富的专家，都可以在这里找到有价值的工具和参考资料，从而提高容器化开发与部署的效率。

![横幅](https://raw.githubusercontent.com/arch3rPro/Awesome-Docker/main/Banner.png)

## <a id="table-of-contents"></a>目录

* [官方资源](https://github.com/arch3rPro/Awesome-Docker#官方资源)
* [工具](https://github.com/arch3rPro/Awesome-Docker#工具)
* [教程](https://github.com/arch3rPro/Awesome-Docker#教程)
* [最佳实践](https://github.com/arch3rPro/Awesome-Docker#最佳实践)
* [安全](https://github.com/arch3rPro/Awesome-Docker#安全性)
* [监控](https://github.com/arch3rPro/Awesome-Docker#监控)
* [编排与集群](https://github.com/arch3rPro/Awesome-Docker#编排和集群)
* [镜像构建](https://github.com/arch3rPro/Awesome-Docker#镜像构建)
* [开发工具](https://github.com/arch3rPro/Awesome-Docker#开发工具)
* [应用推荐](https://github.com/arch3rPro/Awesome-Docker#应用推荐)
* [贡献指南](https://github.com/arch3rPro/Awesome-Docker#贡献指南)

## <a id="official-resources"></a>官方资源

* [Docker 官方网站](https://www.docker.com/) - Docker 官方网站
* [Docker Hub](https://hub.docker.com/) - Docker 官方镜像仓库
* [Docker Docs](https://docs.docker.com/) - Docker 官方文档
* [Docker GitHub](https://github.com/docker) - Docker 的 GitHub 组织
* [Docker Blog](https://www.docker.com/blog/) - Docker 官方博客

## <a id="management-tools"></a>管理工具

* [Portainer](https://www.portainer.io/) - 功能强大的容器管理 UI 界面
* [Docker Compose](https://docs.docker.com/compose/) - 定义并运行多容器 Docker 应用程序
* [Dive](https://github.com/wagoodman/dive) - 用于探索 Docker 镜像层的工具。
* [Lazydocker](https://github.com/jesseduffield/lazydocker) - Docker 终端 UI 工具
* [ctop](https://github.com/bcicen/ctop) - 类似 top 的容器监控工具

## <a id="tutorial"></a>教程

* [Docker - 从入门到实践](https://yeasy.gitbook.io/docker_practice/) - 中文 Docker 实践指南
* [Docker Curriculum](https://docker-curriculum.com/) - 从零开始学习 Docker
* [Play with Docker](https://labs.play-with-docker.com/) - 在线 Docker 实验环境

## <a id="best-practices"></a>最佳实践

* [Docker 最佳实践](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/) - Dockerfile 官方最佳实践指南
* [容器](http://docs.projectatomic.io/container-best-practices/) 最佳实践
* [Docker 安全最佳实践](https://snyk.io/blog/10-docker-image-security-best-practices/) - Docker 镜像安全最佳实践

## <a id="security"></a>安全

* [Docker Bench Security](https://github.com/docker/docker-bench-security) - Docker 主机安全检查脚本
* [Clair](https://github.com/quay/clair) - 容器漏洞静态分析工具
* [Trivy](https://github.com/aquasecurity/trivy) - 简单而全面的容器漏洞扫描工具

## <a id="container-monitoring"></a>容器监控

* [cAdvisor](https://github.com/google/cadvisor) - 容器资源使用情况与性能分析
* [Prometheus](https://prometheus.io/) - 开源监控解决方案
* [Grafana](https://grafana.com/) - 监控数据可视化工具

## <a id="orchestration-and-clustering"></a>编排与集群

* [Kubernetes](https://kubernetes.io/) - 容器编排平台
* [Docker Swarm](https://docs.docker.com/engine/swarm/) - Docker 原生集群工具
* [Rancher](https://rancher.com/) - 企业级容器管理平台

## <a id="image-building"></a>镜像构建

* [BuildKit](https://github.com/moby/buildkit) - 新一代 Docker 镜像构建工具
* [Kaniko](https://github.com/GoogleContainerTools/kaniko) - 在 Kubernetes 中构建容器镜像
* [多阶段](https://docs.docker.com/develop/develop-images/multistage-build/) 构建

## <a id="development-tools"></a>开发工具

* [Docker VS Code 扩展](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-docker) - VS Code 的 Docker 扩展
* [Docker Desktop](https://www.docker.com/products/docker-desktop) - 桌面端 Docker 开发环境
* [Telepresence](https://www.telepresence.io/) - 用于本地开发 Kubernetes 服务的工具

## <a id="application-recommendation"></a>应用推荐

### <a id="-ai-applications"></a>🧠 AI 应用

#### <a id="-llm-client"></a>💬 LLM 客户端

| 名称                 | 类型    | 应用简介                                  | 开源地址                                                                                  | GitHub Stars | Docker 下载量 |
| ------------------ | ----- | ------------------------------------- | ------------------------------------------------------------------------------------- | ------------ | ---------- |
| Lobe Chat          | 私有化部署 | 一个现代化的开源 AI 聊天框架，支持多个 AI 服务提供商        | [lobehub/lobe-chat](https://github.com/lobehub/lobe-chat)                             | 57.4k        | 1M+        |
| Ollama             | 模型运行  | 一个用于在本地运行 Llama 2 等大型语言模型的框架          | [ollama/ollama](https://github.com/ollama/ollama)                                     | 42.3k        | 10M+       |
| Open WebUI         | 交互式界面 | 一个可扩展、功能丰富且易于使用的自托管 AI 平台，专为完全离线运行而设计 | [open-webui/open-webui](https://github.com/open-webui/open-webui)                     | 82k          | 10M+       |
| LocalAI            | 本地推理  | 一个在本地运行的 AI 服务器，兼容 OpenAI API，支持多种模型  | [go-skynet/LocalAI](https://github.com/go-skynet/LocalAI)                             | 15.2k        | 20M+       |
| LM Studio          | 模型管理  | 一款本地大型语言模型探索与推理工具，支持多种开源模型            | [lmstudio-ai/lmstudio](https://github.com/lmstudio-ai/lmstudio)                       | 8.5k         | 5M+        |
| Text Generation UI | 交互式界面 | 大型语言模型的 Web UI，支持多种模型和参数调整            | [oobabooga/text-generation-webui](https://github.com/oobabooga/text-generation-webui) | 28.7k        | 15M+       |
| LangChain          | 开发框架  | LLM 应用开发框架，支持链式调用和工具集成                | [langchain-ai/langchain](https://github.com/langchain-ai/langchain)                   | 72.5k        | 25M+       |
| Flowise            | 工作流工具 | 通过拖放方式构建 LangChain 应用的工具，无需编写代码       | [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise)                             | 18.9k        | 10M+       |
| LlamaIndex         | 数据框架  | 将自定义数据连接到大型语言模型的数据框架                  | [jerryjliu/llama\\\_index](https://github.com/jerryjliu/llama_index)                  | 25.6k        | 8M+        |
| Jan                | 本地助手  | 一款在本地运行的 AI 助手，支持多种开源模型               | [janhq/jan](https://github.com/janhq/jan)                                             | 12.8k        | 5M+        |
| PrivateGPT         | 私有化部署 | 一个利用私有文档与 LLM 交互的框架，可保护数据隐私           | [imartinez/privateGPT](https://github.com/imartinez/privateGPT)                       | 45.2k        | 12M+       |

#### <a id="-machine-learning"></a>🤖 机器学习

| 名称                 | 类型     | 应用简介                               | 开源地址                                                            | GitHub Stars | Docker 下载量 |
| ------------------ | ------ | ---------------------------------- | --------------------------------------------------------------- | ------------ | ---------- |
| MLflow             | 模型管理   | 一个开源的机器学习生命周期平台，支持实验跟踪和模型部署        | [mlflow/mlflow](https://github.com/mlflow/mlflow)               | 15.8k        | 100M+      |
| Kubeflow           | 机器学习平台 | 一个基于 Kubernetes 的机器学习工具包，用于模型开发与部署 | [kubeflow/kubeflow](https://github.com/kubeflow/kubeflow)       | 13.2k        | 50M+       |
| TensorFlow Serving | 模型服务   | TensorFlow 官方模型部署系统，支持模型版本管理       | [tensorflow/serving](https://github.com/tensorflow/serving)     | 5.8k         | 500M+      |
| Seldon Core        | 推理引擎   | 面向生产环境的机器学习模型部署平台，支持多种框架           | [SeldonIO/seldon-core](https://github.com/SeldonIO/seldon-core) | 3.8k         | 20M+       |
| BentoML            | 模型部署   | 用于构建和部署机器学习服务的框架                   | [bentoml/BentoML](https://github.com/bentoml/BentoML)           | 5.2k         | 10M+       |
| Polyaxon           | 机器学习平台 | 机器学习实验管理与模型部署平台                    | [polyaxon/polyaxon](https://github.com/polyaxon/polyaxon)       | 3.5k         | 5M+        |
| DVC                | 版本控制   | 数据版本控制与机器学习实验管理工具                  | [iterative/dvc](https://github.com/iterative/dvc)               | 12.2k        | 15M+       |
| Ray                | 分布式框架  | 用于构建分布式机器学习应用的框架                   | [ray-project/ray](https://github.com/ray-project/ray)           | 28.5k        | 50M+       |
| Feast              | 特征存储   | 机器学习特征存储工具，支持在线和离线特征管理             | [feast-dev/feast](https://github.com/feast-dev/feast)           | 4.2k         | 5M+        |

#### <a id="️-natural-language-processing"></a>🗣️ 自然语言处理

| 名称           | 类型      | 应用简介                                      | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| ------------ | ------- | ----------------------------------------- | ------------------------------------------------------------------------- | ------------ | ---------- |
| Hugging Face | NLP 平台  | 最受欢迎的自然语言处理模型库和平台，提供数千种预训练模型              | [huggingface/transformers](https://github.com/huggingface/transformers)   | 115k         | 200M+      |
| spaCy        | NLP 框架  | 工业级自然语言处理库，支持多种语言和任务                      | [explosion/spaCy](https://github.com/explosion/spaCy)                     | 27.5k        | 100M+      |
| NLTK         | NLP 工具包 | 经典的 Python 自然语言处理库，提供多种文本处理功能             | [nltk/nltk](https://github.com/nltk/nltk)                                 | 12.8k        | 50M+       |
| Rasa         | 对话系统    | 一个开源的对话式 AI 框架，用于构建聊天机器人和语音助手             | [RasaHQ/rasa](https://github.com/RasaHQ/rasa)                             | 16.5k        | 100M+      |
| Gensim       | 文本分析    | 适用于大规模文本处理的主题建模与文档相似度分析库                  | [RaRe-Technologies/gensim](https://github.com/RaRe-Technologies/gensim)   | 14.2k        | 20M+       |
| FastText     | 文本分类    | 由 Facebook 开发的高效文本分类与词嵌入库                 | [facebookresearch/fastText](https://github.com/facebookresearch/fastText) | 24.8k        | 10M+       |
| StanfordNLP  | NLP 工具包 | 由 Stanford University 开发的自然语言处理工具包，支持多种语言 | [stanfordnlp/stanza](https://github.com/stanfordnlp/stanza)               | 6.8k         | 5M+        |
| AllenNLP     | NLP 平台  | 一个基于 PyTorch 的自然语言处理研究库                   | [allenai/allennlp](https://github.com/allenai/allennlp)                   | 11.5k        | 10M+       |
| Flair        | NLP 框架  | 一个简单易用的 NLP 框架，专注于序列标注和文本分类               | [flairNLP/flair](https://github.com/flairNLP/flair)                       | 13.2k        | 5M+        |

#### <a id="️-computer-vision"></a>👁️ 计算机视觉

| 名称            | 类型    | 应用简介                               | 开源地址                                                                          | GitHub Stars | Docker 下载量 |
| ------------- | ----- | ---------------------------------- | ----------------------------------------------------------------------------- | ------------ | ---------- |
| OpenCV        | 视觉库   | 最受欢迎的计算机视觉库，支持多种图像处理和视觉算法          | [opencv/opencv](https://github.com/opencv/opencv)                             | 72.5k        | 500M+      |
| Detectron2    | 目标检测  | Facebook 基于 PyTorch 开发的目标检测与图像分割框架 | [facebookresearch/detectron2](https://github.com/facebookresearch/detectron2) | 27.8k        | 50M+       |
| YOLO          | 目标检测  | 实时目标检测系统，具有速度快、准确率高的特点             | [ultralytics/yolov5](https://github.com/ultralytics/yolov5)                   | 45.2k        | 100M+      |
| MMDetection   | 视觉工具箱 | 由 OpenMMLab 开发的目标检测工具箱，支持多种检测算法    | [open-mmlab/mmdetection](https://github.com/open-mmlab/mmdetection)           | 25.8k        | 20M+       |
| DeepLabCut    | 姿态估计  | 用于动物姿态估计的深度学习工具箱                   | [DeepLabCut/DeepLabCut](https://github.com/DeepLabCut/DeepLabCut)             | 3.8k         | 5M+        |
| EasyOCR       | 文本识别  | 支持 80 多种语言的 OCR 系统，使用简单            | [JaidedAI/EasyOCR](https://github.com/JaidedAI/EasyOCR)                       | 19.5k        | 30M+       |
| Tesseract OCR | 文本识别  | 由 Google 开发的 OCR 引擎，支持多种语言和格式      | [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract)         | 52.8k        | 200M+      |
| Deepface      | 人脸分析  | 一个轻量级的人脸识别与分析库，支持多种深度学习模型          | [Serengil/deepface](https://github.com/serengil/deepface)                     | 8.5k         | 10M+       |
| ImageAI       | 视觉 AI | 一个易于使用的计算机视觉 Python 库，支持图像预测与检测    | [Olafenwa Moses/ImageAI](https://github.com/OlafenwaMoses/ImageAI)            | 7.8k         | 5M+        |

#### <a id="-ai-development-tools"></a>🔧 AI 开发工具

| 名称               | 类型     | 应用简介                        | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| ---------------- | ------ | --------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| TensorFlow       | 深度学习框架 | Google 推出的端到端开源机器学习平台       | [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) | 178k         | 1B+        |
| PyTorch          | 深度学习框架 | Facebook 开发的灵活深度学习框架，适合科研应用 | [pytorch/pytorch](https://github.com/pytorch/pytorch)             | 72.5k        | 500M+      |
| Jupyter          | 交互式开发  | 支持多种编程语言的交互式计算环境            | [jupyter/docker-stacks](https://github.com/jupyter/docker-stacks) | 7.8k         | 1B+        |
| Streamlit        | 应用开发   | 用于快速构建和分享数据科学及机器学习应用的框架     | [streamlit/streamlit](https://github.com/streamlit/streamlit)     | 28.5k        | 100M+      |
| Gradio           | 界面构建   | 用于快速创建机器学习模型用户界面的 Python 库  | [gradio-app/gradio](https://github.com/gradio-app/gradio)         | 21.2k        | 50M+       |
| ONNX             | 模型交换   | 开放神经网络交换格式，支持不同框架之间的模型转换    | [onnx/onnx](https://github.com/onnx/onnx)                         | 16.8k        | 100M+      |
| TensorRT         | 推理优化   | NVIDIA 开发的高性能深度学习推理优化器      | [NVIDIA/TensorRT](https://github.com/NVIDIA/TensorRT)             | 8.5k         | 200M+      |
| Weights & Biases | 实验跟踪   | 机器学习实验跟踪与可视化工具              | [wandb/wandb](https://github.com/wandb/wandb)                     | 6.2k         | 50M+       |
| DVC              | 数据版本控制 | 用于机器学习项目的数据和模型版本控制系统        | [iterative/dvc](https://github.com/iterative/dvc)                 | 12.2k        | 15M+       |

### <a id="️-media-management"></a>📽️ 媒体管理

#### <a id="-video-server"></a>🎬 视频服务器

| 名称        | 类型     | 应用简介                                  | 开源地址                                                          | GitHub Stars | Docker 下载量 |
| --------- | ------ | ------------------------------------- | ------------------------------------------------------------- | ------------ | ---------- |
| Plex      | 集成式服务器 | 功能强大的流媒体服务器，支持电影、电视剧和音乐等多媒体内容的管理与在线播放 | [plexinc/pms-docker](https://github.com/plexinc/pms-docker)   | 8.5k         | 6B+        |
| Jellyfin  | 集成式服务器 | 开源媒体系统，是 Emby 的一个分支，完全免费，支持实时转码和多用户管理 | [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin)     | 31.2k        | 800M+      |
| Emby      | 集成式服务器 | 专业媒体服务器，支持直播电视和 DVR 功能，并提供出色的元数据抓取功能  | [emby/embyserver](https://github.com/MediaBrowser/Emby)       | 4.8k         | 150M+      |
| Navidrome | 音乐服务器  | 支持音乐流媒体播放和音乐库管理的现代化音乐服务器              | [navidrome/navidrome](https://github.com/navidrome/navidrome) | 9.2k         | 25M+       |

#### <a id="-music-playback"></a>🎵 音乐播放

| 名称        | 类型    | 应用简介                                    | 开源地址                                                                                  | GitHub Stars | Docker 下载量 |
| --------- | ----- | --------------------------------------- | ------------------------------------------------------------------------------------- | ------------ | ---------- |
| Mopidy    | 音乐服务器 | 可扩展的音乐服务器，支持多种音乐源和播放协议                  | [mopidy/mopidy](https://github.com/mopidy/mopidy)                                     | 8.8k         | 7M+        |
| Funkwhale | 音乐服务器 | 现代化音乐流媒体服务器，支持音乐共享和社交功能                 | [funkwhale/funkwhale](https://github.com/funkwhale/funkwhale)                         | 3.8k         | 1.5M+      |
| Airsonic  | 音乐服务器 | 基于 Java 的音乐流媒体服务器，支持多用户和跨平台使用           | [airsonic/airsonic](https://github.com/airsonic/airsonic)                             | 3.4k         | 12M+       |
| Volumio   | 音频系统  | 专为高品质音乐播放打造的系统，支持多种音频格式                 | [volumio/volumio3](https://github.com/volumio/volumio3)                               | 2.1k         | 800K+      |
| DeaDBeeF  | 音频播放器 | 高品质音频播放器，支持多种音频格式和插件扩展                  | [Deadbeef-Player/deadbeef-docker](https://github.com/DeaDBeeF-Player/deadbeef-docker) | 2.8k         | 150K+      |
| MPD       | 音乐服务器 | 轻量级音乐播放器守护进程，支持多个客户端连接                  | [jcorporation/myMPD](https://github.com/jcorporation/myMPD)                           | 1.5k         | 1.2M+      |
| Beets     | 音乐管理  | 功能强大的音乐库管理工具，支持自动标签和元数据管理               | [beetbox/beets](https://github.com/beetbox/beets)                                     | 12.1k        | 700K+      |
| LMS       | 音乐服务器 | Logitech Media Server，可实现多房间音频播放和智能家居集成 | [Logitech/slimserver](https://github.com/Logitech/slimserver)                         | 1.8k         | 250K+      |
| Gonic     | 音乐服务器 | 轻量级 Subsonic 兼容服务器，支持音乐流媒体播放和播放列表       | [sentriz/gonic](https://github.com/sentriz/gonic)                                     | 1.5k         | 120K+      |

#### <a id="-e-book-management"></a>📚 电子书管理

| 名称          | 类型      | 应用简介                                    | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| ----------- | ------- | --------------------------------------- | ------------------------------------------------------------------------- | ------------ | ---------- |
| Calibre-Web | 综合管理    | 基于 Calibre 的在线电子书管理系统，支持在线阅读、元数据编辑和格式转换 | [janeczku/calibre-web](https://github.com/janeczku/calibre-web)           | 9.5k         | 50M+       |
| Kavita      | 漫画管理    | 现代化电子书和漫画服务器，支持多用户和移动设备访问               | [Kareadita/Kavita](https://github.com/Kareadita/Kavita)                   | 3.8k         | 5M+        |
| Komga       | 漫画管理    | 专注于漫画和绘本的媒体服务器，支持系列管理和阅读进度同步            | [gotson/komga](https://github.com/gotson/komga)                           | 2.9k         | 10M+       |
| COPS        | OPDS 服务 | 轻量级 Calibre OPDS 服务器，支持在线浏览和下载电子书       | [seblucas/cops](https://github.com/seblucas/cops)                         | 1.5k         | 1M+        |
| Ubooquity   | 综合管理    | 面向电子书和漫画的多用户媒体服务器，提供强大的元数据管理功能          | [vaemendis/ubooquity](https://github.com/vaemendis/ubooquity)             | 2.2k         | 5M+        |
| Readarr     | 电子书自动化  | 电子书自动下载和管理工具，支持多个下载源                    | [Readarr/Readarr](https://github.com/Readarr/Readarr)                     | 2.8k         | 10M+       |
| LANraragi   | 漫画管理    | 支持多种格式和标签管理的开源漫画管理工具                    | [Difegue/LANraragi](https://github.com/Difegue/LANraragi)                 | 2.1k         | 3M+        |
| Calibre-RPC | 格式转换    | Calibre 的 RPC 服务器，提供用于转换电子书格式的 API      | [calibre-rest/calibre-rest](https://github.com/calibre-rest/calibre-rest) | 1.2k         | 500K+      |
| Stump       | 漫画管理    | 现代化漫画和绘本服务器，支持多用户和阅读进度同步                | [aaronleopold/stump](https://github.com/aaronleopold/stump)               | 1.1k         | 200K+      |
| Tanoshi     | 漫画阅读    | 自托管漫画阅读服务器，支持多个漫画源和在线阅读                 | [faldez/tanoshi](https://github.com/faldez/tanoshi)                       | 1.3k         | 100K+      |

#### <a id="-photo-management"></a>📸 照片管理

| 名称          | 类型    | 应用简介                                 | 开源地址                                                                  | GitHub Stars | Docker 下载量 |
| ----------- | ----- | ------------------------------------ | --------------------------------------------------------------------- | ------------ | ---------- |
| PhotoPrism  | 照片库管理 | 基于 AI 的照片管理工具，支持人脸识别、地理位置标记和自动分类     | [photoprism/photoprism](https://github.com/photoprism/photoprism)     | 28.5k        | 100M+      |
| Immich      | 照片备份  | 高性能照片和视频备份工具，支持移动设备实时备份              | [immich-app/immich](https://github.com/immich-app/immich)             | 21.2k        | 10M+       |
| Lychee      | 相册共享  | 简洁美观的照片管理系统，支持在线共享和多用户管理             | [LycheeOrg/Lychee](https://github.com/LycheeOrg/Lychee)               | 5.2k         | 10M+       |
| Pigallery2  | 相册管理  | 快速的照片和视频浏览器，支持目录扫描和元数据管理             | [bpatrik/pigallery2](https://github.com/bpatrik/pigallery2)           | 2.1k         | 1M+        |
| LibrePhotos | 照片库管理 | 开源的 Google Photos 替代方案，支持人脸识别和自动添加标签 | [LibrePhotos/librephotos](https://github.com/LibrePhotos/librephotos) | 5.8k         | 5M+        |
| Piwigo      | 相册共享  | 功能丰富的照片图库系统，支持插件扩展和多语言               | [Piwigo/Piwigo](https://github.com/Piwigo/Piwigo)                     | 3.2k         | 10M+       |
| Chevereto   | 图床    | 专业的图片托管和共享平台，支持多种存储后端                | [chevereto/chevereto](https://github.com/chevereto/chevereto)         | 4.5k         | 5M+        |
| Photoview   | 照片浏览  | 简洁快速的照片图库，支持 RAW 格式和地理信息显示           | [photoview/photoview](https://github.com/photoview/photoview)         | 3.8k         | 1M+        |

#### <a id="-video-transcoding"></a>🎥 视频转码

| 名称        | 类型    | 应用简介                              | 开源地址                                                          | GitHub Stars | Docker 下载量 |
| --------- | ----- | --------------------------------- | ------------------------------------------------------------- | ------------ | ---------- |
| Jellyfin  | 转码服务器 | 支持实时转码和硬件加速的开源媒体系统，也可作为独立的转码服务器使用 | [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin)     | 28.3k        | 500M+      |
| HandBrake | 视频转码  | 功能强大的视频转码工具，支持批量处理和自定义预设          | [HandBrake/HandBrake](https://github.com/HandBrake/HandBrake) | 16.8k        | 50M+       |
| FFmpeg    | 编解码工具 | 最流行的音视频处理框架，支持几乎所有格式的转码和处理        | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg)             | 39.2k        | 2B+        |
| Tdarr     | 自动转码  | 分布式视频转码系统，支持自动化处理和健康检查            | [HaveAGitGat/Tdarr](https://github.com/HaveAGitGat/Tdarr)     | 2.8k         | 10M+       |
| Unmanic   | 自动转码  | 灵活的文件夹监控和自动转码工具，支持插件扩展            | \\\[Unmanic/unmanic]\\( <https://github.com/>                 |              |            |

### <a id="-automation-tools"></a>🤖 自动化工具

#### <a id="️-download-the-tool"></a>⬇️ 下载工具

| 名称                    | 类型            | 应用简介                            | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| --------------------- | ------------- | ------------------------------- | ------------------------------------------------------------------------- | ------------ | ---------- |
| qBittorrent           | BitTorrent 下载 | 功能强大的 BT 下载客户端，支持 RSS 订阅和 WebUI | [linuxserver/qbittorrent](https://github.com/qbittorrent/qBittorrent)     | 21.5k        | 500M+      |
| Transmission          | BitTorrent 下载 | 轻量级 BT 客户端，支持 Web 界面和远程控制       | [transmission/transmission](https://github.com/transmission/transmission) | 10.2k        | 300M+      |
| Aria2                 | 多协议下载         | 轻量级下载工具，支持 BT、HTTP 和 FTP 等多种协议  | [aria2/aria2](https://github.com/aria2/aria2)                             | 31.2k        | 200M+      |
| JDownloader           | 网盘下载          | 支持从多个网盘和视频网站下载内容的下载管理器          | [jlesage/jdownloader-2](https://github.com/jlesage/docker-jdownloader-2)  | 3.8k         | 100M+      |
| youtube-dl            | 视频下载          | 支持多个视频网站的命令行下载工具                | [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp)                         | 62.5k        | 50M+       |
| Syncthing             | 文件同步          | P2P 文件同步工具，支持多台设备实时同步           | [syncthing/syncthing](https://github.com/syncthing/syncthing)             | 55.8k        | 150M+      |
| Deluge                | BitTorrent 下载 | 功能丰富的 BT 客户端，支持插件扩展             | [deluge/deluge](https://github.com/deluge/deluge)                         | 4.5k         | 100M+      |
| pyLoad                | 下载管理          | 支持多个下载网站的下载管理器                  | [pyload/pyload](https://github.com/pyload/pyload)                         | 3.2k         | 20M+       |
| Motrix                | 多协议下载         | 简洁易用的全能下载工具，支持多种协议              | [agalwood/Motrix](https://github.com/agalwood/Motrix)                     | 41.2k        | 10M+       |
| Free Download Manager | 多功能下载         | 功能全面的下载管理器，支持多线程下载和浏览器集成        | [freedownloadmanager/fdm](https://github.com/freedownloadmanager/fdm)     | 2.8k         | 5M+        |

#### <a id="-rss-aggregation"></a>📰 RSS 聚合

| 名称            | 类型      | 应用简介                            | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| ------------- | ------- | ------------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| FreshRSS      | RSS 阅读器 | 轻量级自托管 RSS 聚合器，支持多用户和移动设备访问     | [FreshRSS/FreshRSS](https://github.com/FreshRSS/FreshRSS)         | 7.2k         | 50M+       |
| Miniflux      | RSS 阅读器 | 极简风格的订阅源阅读器，注重性能和安全性            | [miniflux/v2](https://github.com/miniflux/v2)                     | 5.8k         | 20M+       |
| RSS-Bridge    | RSS 生成器 | 为不提供 RSS 的网站生成订阅源，支持多个主流网站      | [RSS-Bridge/rss-bridge](https://github.com/RSS-Bridge/rss-bridge) | 6.2k         | 10M+       |
| RSSHub        | RSS 生成器 | 通用 RSS 订阅源生成器，支持数百个网站           | [DIYgod/RSHub](https://github.com/DIYgod/RSSHub)                  | 27.5k        | 100M+      |
| Tiny Tiny RSS | RSS 阅读器 | 功能丰富的新闻阅读器，支持插件扩展和主题自定义         | [tt-rss/tt-rss](https://github.com/tt-rss/tt-rss)                 | 11.2k        | 30M+       |
| NewsBlur      | 新闻聚合    | 智能新闻阅读器，支持通过训练生成个性化推荐           | [samuelclay/NewsBlur](https://github.com/samuelclay/NewsBlur)     | 6.5k         | 5M+        |
| CommaFeed     | RSS 阅读器 | 简洁现代的 RSS 阅读器，类似于 Google Reader | [Athou/commafeed](https://github.com/Athou/commafeed)             | 2.8k         | 3M+        |
| Selfoss       | 新闻聚合    | 功能多样的新闻聚合器，支持多种数据源和过滤器          | [fossar/selfoss](https://github.com/fossar/selfoss)               | 2.5k         | 2M+        |
| Stringer      | RSS 阅读器 | 易于使用的自托管 RSS 阅读器，支持 Fever API   | [stringer-rss/stringer](https://github.com/stringer-rss/stringer) | 3.8k         | 1M+        |
| Yarr          | RSS 阅读器 | 快速轻量的订阅源阅读器，支持离线阅读和全文搜索         | [nkanaev/yarr](https://github.com/nkanaev/yarr)                   | 2.1k         | 500K+      |

#### <a id="-smart-home"></a>🏠 智能家居

| 名称             | 类型         | 应用简介                           | 开源地址                                                              | GitHub Stars | Docker 下载量   |
| -------------- | ---------- | ------------------------------ | ----------------------------------------------------------------- | ------------ | ------------ |
| Home Assistant | 家庭自动化      | 开源智能家居平台，支持数千种设备集成和自动化场景       | [home-assistant/core](https://github.com/home-assistant/core)     | 63k          | 100 million+ |
| Node-RED       | 自动化流程      | 基于流程的 IoT 编程工具，支持设备之间的可视化联动    | [node-red/node-red](https://github.com/node-red/node-red)         | 17.8k        | 100 million+ |
| OpenHAB        | 智能中枢       | 多协议智能家居集成平台，支持 2000 多种设备类型     | [openhab/openhab-core](https://github.com/openhab/openhab-core)   | 3.5k         | 50 million+  |
| Mosquitto      | MQTT 代理    | 轻量级消息代理服务器，支持 IoT 设备通信         | [eclipse/mosquitto](https://github.com/eclipse/mosquitto)         | 7.2k         | 200 million+ |
| Zigbee2MQTT    | 协议转换       | 将 Zigbee 设备接入 MQTT 生态系统的桥接工具   | [Koenkk/zigbee2mqtt](https://github.com/Koenkk/zigbee2mqtt)       | 10.2k        | 30 million+  |
| ESPHome        | 设备管理       | 通过 YAML 配置快速创建 IoT 设备固件        | [esphome/esphome](https://github.com/esphome/esphome)             | 7.3k         | 20 million+  |
| Glances        | 资源监控       | 支持容器化部署的跨平台系统监控工具              | [nicolargo/glances](https://github.com/nicolargo/glances)         | 25k          | 50 million+  |
| InfluxDB       | 时序数据库      | 专为 IoT 数据设计的时序数据库              | [influxdata/influxdb](https://github.com/influxdata/influxdb)     | 27k          | 100 million+ |
| Grafana        | 数据可视化      | 智能家居数据仪表盘创建工具                  | [grafana/grafana](https://github.com/grafana/grafana)             | 58k          | 300 million+ |
| Jeedom         | 智能中枢       | 法国开源智能家居管理系统                   | [jeedom/core](https://github.com/jeedom/core)                     | 1.2k         | 10 million+  |
| Domoticz       | 家庭自动化      | 轻量级家庭自动化系统，支持多种协议              | [domoticz/domoticz](https://github.com/domoticz/domoticz)         | 3.5k         | 20 million+  |
| Homebridge     | Apple 生态系统 | 将非 HomeKit 设备接入 Apple 智能家居生态系统 | [homebridge/homebridge](https://github.com/homebridge/homebridge) | 23k          | 80 million+  |

#### <a id="️-web-crawler"></a>🕷️ 网络爬虫

| 名称         | 类型     | 应用简介                               | 开源地址                                                            | GitHub Stars | Docker 下载量 |
| ---------- | ------ | ---------------------------------- | --------------------------------------------------------------- | ------------ | ---------- |
| Scrapy     | 爬虫框架   | 功能强大的 Python 爬虫框架，支持分布式部署和数据处理管道   | [scrapy/scrapy](https://github.com/scrapy/scrapy)               | 48.5k        | 50M+       |
| Crawlab    | 爬虫管理   | 分布式爬虫管理平台，支持多种编程语言和定时任务            | [crawlab-team/crawlab](https://github.com/crawlab-team/crawlab) | 10.2k        | 5M+        |
| Colly      | 爬虫框架   | 使用 Go 编写的快速、优雅的爬虫框架                | [gocolly/colly](https://github.com/gocolly/colly)               | 20.5k        | 2M+        |
| Puppeteer  | 浏览器自动化 | 基于 Chrome 的自动化工具，支持页面渲染和交互         | [puppeteer/puppeteer](https://github.com/puppeteer/puppeteer)   | 85.6k        | 100M+      |
| Selenium   | 浏览器自动化 | 跨平台 Web 自动化测试工具，支持多种浏览器            | [SeleniumHQ/selenium](https://github.com/SeleniumHQ/selenium)   | 27.8k        | 200M+      |
| PhantomJS  | 无头浏览器  | 适用于自动化数据采集的无头 WebKit 浏览器           | [ariya/phantomjs](https://github.com/ariya/phantomjs)           | 29.2k        | 50M+       |
| Pyspider   | 爬虫平台   | 带有 Web 界面的 Python 爬虫系统，支持脚本编辑和任务监控 | [binux/pyspider](https://github.com/binux/pyspider)             | 15.8k        | 3M+        |
| Playwright | 浏览器自动化 | 现代化 Web 测试与自动化框架，支持多种浏览器内核         | [microsoft/playwright](https://github.com/microsoft/playwright) | 58.2k        | 20M+       |

### <a id="️-devops"></a>🛠️ DevOps

#### <a id="-container-management"></a>🐳 容器管理

| 名称           | 类型   | 应用简介                                     | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| ------------ | ---- | ---------------------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| Kubernetes   | 容器编排 | 行业标准的容器编排平台，提供自动化部署、扩展和管理功能              | [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | 102k         | -          |
| Docker Swarm | 容器编排 | Docker 原生集群管理工具，配置简单，适合小规模部署             | [moby/swarmkit](https://github.com/moby/swarmkit)                 | 6.2k         | -          |
| Portainer    | 容器管理 | 直观易用的 Web UI 管理界面，支持 Docker 和 Kubernetes | [portainer/portainer](https://github.com/portainer/portainer)     | 26.5k        | 1B+        |
| Harbor       | 镜像仓库 | 企业级容器镜像仓库，支持安全扫描和访问控制                    | [goharbor/harbor](https://github.com/goharbor/harbor)             | 20.8k        | 10M+       |
| Prometheus   | 监控系统 | 功能强大的监控与告警系统，提供丰富的容器监控指标                 | [prometheus/prometheus](https://github.com/prometheus/prometheus) | 50.2k        | 1B+        |
| Consul       | 服务发现 | 分布式服务发现与配置管理系统                           | [hashicorp/consul](https://github.com/hashicorp/consul)           | 27.3k        | 100M+      |
| Rancher      | 容器平台 | 功能完善的容器管理平台，支持多集群管理和应用部署                 | [rancher/rancher](https://github.com/rancher/rancher)             | 21.4k        | 500M+      |
| cAdvisor     | 资源监控 | 容器资源使用情况与性能分析工具                          | [google/cadvisor](https://github.com/google/cadvisor)             | 15.2k        | 1B+        |

#### <a id="-monitoring-alarm"></a>📊 监控与告警

| 名称            | 类型    | 应用简介                                | 开源地址                                                                            | GitHub Stars | Docker 下载量 |
| ------------- | ----- | ----------------------------------- | ------------------------------------------------------------------------------- | ------------ | ---------- |
| Prometheus    | 监控系统  | 云原生监控系统的事实标准，提供强大的数据采集、存储和查询能力      | [prometheus/prometheus](https://github.com/prometheus/prometheus)               | 50.2k        | 1B+        |
| Grafana       | 可视化平台 | 功能丰富的指标分析与可视化平台，支持多种数据源             | [grafana/grafana](https://github.com/grafana/grafana)                           | 58k          | 3B+        |
| Zabbix        | 企业级监控 | 企业级分布式监控系统，支持多种监控方式和告警通知            | [zabbix/zabbix](https://github.com/zabbix/zabbix)                               | 10k          | 500M+      |
| Nagios        | 系统监控  | 历史悠久的 IT 基础设施监控系统，提供全面的主机和服务监控功能    | [NagiosEnterprises/nagioscore](https://github.com/NagiosEnterprises/nagioscore) | 3.5k         | 50M+       |
| Alertmanager  | 告警管理  | Prometheus 生态系统中的告警管理器，支持灵活的告警路由和通知 | [prometheus/alertmanager](https://github.com/prometheus/alertmanager)           | 5.8k         | 500M+      |
| Netdata       | 实时监控  | 高性能分布式实时监控系统，拥有出色的可视化界面             | [netdata/netdata](https://github.com/netdata/netdata)                           | 65k          | 2B+        |
| Elastic Stack | 日志监控  | 功能强大的日志采集与分析平台，支持复杂的数据分析和可视化        | [elastic/elasticsearch](https://github.com/elastic/elasticsearch)               | 65k          | 1B+        |
| Sensu         | 监控框架  | 灵活的监控与告警框架，支持自动化运维和故障排查             | [sensu/sensu-go](https://github.com/sensu/sensu-go)                             | 4.2k         | 100M+      |

#### <a id="-log-analysis"></a>📝 日志分析

| 名称            | 类型     | 应用简介                                          | 开源地址                                                                    | GitHub Stars | Docker 下载量 |
| ------------- | ------ | --------------------------------------------- | ----------------------------------------------------------------------- | ------------ | ---------- |
| Elasticsearch | 日志存储   | 分布式搜索与分析引擎，是 ELK Stack 的核心组件                  | [elastic/elasticsearch](https://github.com/elastic/elasticsearch)       | 65k          | 1B+        |
| Logstash      | 日志采集   | 服务端数据处理管道，可同时从多个数据源采集数据                       | [elastic/logstash](https://github.com/elastic/logstash)                 | 13.5k        | 500M+      |
| Kibana        | 日志可视化  | 数据可视化与探索工具，为 Elasticsearch 提供美观的数据分析界面        | [elastic/kibana](https://github.com/elastic/kibana)                     | 18.7k        | 500M+      |
| Fluentd       | 日志采集   | 统一日志层，支持多种输入和输出格式的开源数据采集器                     | [fluent/fluentd](https://github.com/fluent/fluentd)                     | 12.3k        | 100M+      |
| Graylog       | 日志平台   | 集中式日志管理平台，提供强大的搜索功能和告警机制                      | [Graylog2/graylog2-server](https://github.com/Graylog2/graylog2-server) | 7.2k         | 50M+       |
| Loki          | 日志聚合   | Grafana 开发的轻量级日志聚合系统，类似于 Prometheus，但专门用于日志处理 | [grafana/loki](https://github.com/grafana/loki)                         | 20.5k        | 200M+      |
| Vector        | 数据管道   | 高性能可观测性数据管道，支持日志数据的采集、转换和路由                   | [vectordotdev/vector](https://github.com/vectordotdev/vector)           | 15.3k        | 20M+       |
| Graylog       | 日志平台   | 集中式日志管理平台，提供强大的搜索与告警功能                        | [Graylog2/graylog2-server](https://github.com/Graylog2/graylog2-server) | 7.2k         | 50M+       |
| Filebeat      | 日志采集   | 轻量级日志文件采集器，属于 Elastic Beat 产品系列               | [elastic/beats](https://github.com/elastic/beats)                       | 11.8k        | 300M+      |
| SigNoz        | 可观测性平台 | 开源的应用性能监控与可观测性平台，是 Datadog 的开源替代方案            | [SigNoz/signoz](https://github.com/SigNoz/signoz)                       | 15.2k        | 5M+        |
| GoAccess      | 日志分析   | 实时 Web 日志分析器和交互式查看器，支持终端与浏览器界面                | [allinurl/goaccess](https://github.com/allinurl/goaccess)               | 16.4k        | 10M+       |

#### <a id="-interface-testing"></a>🔍 接口测试

| 名称         | 类型      | 应用简介                                         | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| ---------- | ------- | -------------------------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| Postman    | 接口测试    | 功能强大的 API 开发和测试工具，支持自动化测试与团队协作               | [postmanlabs/newman](https://github.com/postmanlabs/newman)       | 7.5k         | 50M+       |
| SoapUI     | 接口测试    | 专业的 API 测试工具，支持 SOAP 和 REST 接口测试             | [SmartBear/soapui](https://github.com/SmartBear/soapui)           | 2.8k         | 5M+        |
| JMeter     | 性能测试    | 功能强大的负载测试和性能测试工具，支持多种协议                      | [apache/jmeter](https://github.com/apache/jmeter)                 | 7.2k         | 100M+      |
| Gatling    | 性能测试    | 基于 Scala 开发的高性能负载测试工具，支持 HTTP 协议             | [gatling/gatling](https://github.com/gatling/gatling)             | 6.1k         | 20M+       |
| Locust     | 性能测试    | 分布式用户负载测试工具，使用 Python 编写测试脚本                 | [locustio/locust](https://github.com/locustio/locust)             | 22.8k        | 30M+       |
| Hoppscotch | API 平台  | 轻量级开源 API 开发生态系统，支持 REST、GraphQL 和 WebSocket | [hoppscotch/hoppscotch](https://github.com/hoppscotch/hoppscotch) | 55.2k        | 10M+       |
| Karate     | 自动化测试   | 集 API 测试、模拟和性能测试于一体的开源工具                     | [karatelabs/karate](https://github.com/karatelabs/karate)         | 7.3k         | 5M+        |
| Insomnia   | API 客户端 | 跨平台 REST 和 GraphQL 客户端，支持环境变量和请求管理           | [Kong/insomnia](https://github.com/Kong/insomnia)                 | 30.5k        | 15M+       |
| Taurus     | 测试框架    | 可集成 JMeter、Gatling 等工具的自动化测试框架               | [Blazemeter/taurus](https://github.com/Blazemeter/taurus)         | 1.8k         | 2M+        |

### <a id="-cybersecurity"></a>🔒 网络安全

#### <a id="️-firewall-waf"></a>🛡️ 防火墙与 WAF

| 名称          | 类型   | 应用简介                                  | 开源地址                                                                | GitHub Stars | Docker 下载量 |
| ----------- | ---- | ------------------------------------- | ------------------------------------------------------------------- | ------------ | ---------- |
| ModSecurity | WAF  | 开源 Web 应用防火墙，提供实时监控和防护功能              | [SpiderLabs/ModSecurity](https://github.com/SpiderLabs/ModSecurity) | 6.2k         | 50M+       |
| NGINX WAF   | WAF  | 基于 NGINX 的 Web 应用防火墙，提供高性能 HTTP 过滤功能  | [nginx/nginx](https://github.com/nginx/nginx)                       | 19.5k        | 1B+        |
| OpenWAF     | WAF  | 基于 OpenResty 的 Web 应用防火墙，支持复杂规则和高性能处理 | [titansec/OpenWAF](https://github.com/titansec/OpenWAF)             | 1.2k         | 5M+        |
| Naxos       | WAF  | NGINX 的防 XSS 和 SQL 注入模块，轻量且高效         | [nbs-system/naxsi](https://github.com/nbs-system/naxsi)             | 4.8k         | 10M+       |
| Crowdsec    | 安全引擎 | 开源安全引擎，可检测并响应恶意活动                     | [Crowdsecurity/crowdsec](https://github.com/crowdsecurity/crowdsec) | 7.5k         | 15M+       |
| Wazuh       | 安全平台 | 开源安全监控平台，提供入侵检测和安全分析功能                | [wazuh/wazuh](https://github.com/wazuh/wazuh)                       | 8.2k         | 100M+      |
| pfSense     | 防火墙  | 基于 FreeBSD 的开源防火墙和路由器平台               | [pfsense/pfsense](https://github.com/pfsense/pfsense)               | 4.5k         | 50M+       |
| OPNsense    | 防火墙  | 基于 HardenedBSD 的开源防火墙和路由平台            | [opnsense/core](https://github.com/opnsense/core)                   | 3.2k         | 20M+       |
| Fail2Ban    | 入侵防御 | 扫描日志文件，并封禁表现出恶意活动迹象的 IP 地址            | [fail2ban/fail2ban](https://github.com/fail2ban/fail2ban)           | 9.1k         | 100M+      |

#### <a id="-security-audit"></a>🔒 安全审计

| 名称        | 类型    | 应用简介                              | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| --------- | ----- | --------------------------------- | ------------------------------------------------------------------------- | ------------ | ---------- |
| OpenVAS   | 漏洞扫描  | 全面的漏洞扫描和管理解决方案，支持多种扫描方式           | [greenbone/openvas-scanner](https://github.com/greenbone/openvas-scanner) | 3.8k         | 50M+       |
| OWASP ZAP | 安全测试  | 全球最受欢迎的免费安全测试工具，用于发现 Web 应用程序中的漏洞 | [zaproxy/zaproxy](https://github.com/zaproxy/zaproxy)                     | 11.5k        | 100M+      |
| Lynis     | 安全审计  | 系统安全审计工具，用于评估 Linux/Unix 系统的安全状况  | [CISOfy/lynis](https://github.com/CISOfy/lynis)                           | 11.2k        | 20M+       |
| OpenSCAP  | 合规性检查 | 支持多种安全标准的开源安全合规解决方案               | [OpenSCAP/openscap](https://github.com/OpenSCAP/openscap)                 | 1.5k         | 10M+       |
| Falco     | 运行时安全 | 云原生运行时安全项目，提供容器、主机和云环境的安全监控       | [falcosecurity/falco](https://github.com/falcosecurity/falco)             | 6.2k         | 100M+      |
| Osquery   | 安全分析  | 操作系统检测框架，将操作系统作为高性能关系型数据库使用       | [osquery/osquery](https://github.com/osquery/osquery)                     | 20.5k        | 50M+       |
| Clair     | 容器扫描  | 用于静态分析容器漏洞的开源项目                   | [quay/clair](https://github.com/quay/clair)                               | 9.5k         | 100M+      |
| Trivy     | 漏洞扫描  | 简单易用且功能全面的容器漏洞扫描工具                | [aquasecurity/trivy](https://github.com/aquasecurity/trivy)               | 18.2k        | 500M+      |
| Anchore   | 容器分析  | 深度容器镜像分析和策略引擎                     | [anchore/anchore-engine](https://github.com/anchore/anchore-engine)       | 4.2k         | 50M+       |

#### <a id="-traffic-analysis"></a>📈 流量分析

| 名称           | 类型    | 应用简介                            | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| ------------ | ----- | ------------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| Wireshark    | 流量监控  | 全球应用最广泛的网络协议分析工具，提供深度数据包检测功能    | [wireshark/wireshark](https://github.com/wireshark/wireshark)     | 9.8k         | 50M+       |
| Ntopng       | 流量监控  | 高性能网络流量监控与分析工具，支持实时监控和历史数据分析    | [ntop/ntopng](https://github.com/ntop/ntopng)                     | 5.2k         | 20M+       |
| Zeek         | 协议分析  | 功能强大的网络安全监控工具，专注于网络流量分析和异常检测    | [zeek/zeek](https://github.com/zeek/zeek)                         | 5.8k         | 10M+       |
| Suricata     | 入侵检测  | 高性能网络威胁检测引擎，支持 IDS、IPS 和 NSM 功能 | [OISF/suricata](https://github.com/OISF/suricata)                 | 7.2k         | 30M+       |
| Moloch       | 数据包捕获 | 用于大规模网络监控的全数据包捕获和索引系统           | [arkime/arkime](https://github.com/arkime/arkime)                 | 5.5k         | 5M+        |
| NetworkMiner | 取证分析  | 网络取证分析工具，专注于从数据包中提取文件和信息        | [netresec/networkminer](https://github.com/netresec/networkminer) | 2.1k         | 1M+        |
| Snort        | 入侵防御  | 广泛使用的开源入侵检测与防御系统                | [snort3/snort3](https://github.com/snort3/snort3)                 | 3.8k         | 15M+       |
| Tshark       | 命令行分析 | Wireshark 的命令行版本，适用于自动化分析和脚本集成  | [wireshark/wireshark](https://github.com/wireshark/wireshark)     | 9.8k         | 10M+       |

#### <a id="-vulnerability-scanning"></a>🔍 漏洞扫描

| 名称         | 类型     | 应用简介                       | 开源地址                                                                            | GitHub Stars | Docker 下载量 |
| ---------- | ------ | -------------------------- | ------------------------------------------------------------------------------- | ------------ | ---------- |
| Nmap       | 端口扫描   | 最受欢迎的网络探测和安全扫描工具           | [nmap/nmap](https://github.com/nmap/nmap)                                       | 8.5k         | 100M+      |
| Nuclei     | Web 扫描 | 快速且可自定义的漏洞扫描工具             | [ProjectDiscovery/nuclei](https://github.com/projectdiscovery/nuclei)           | 15.2k        | 50M+       |
| Nikto      | Web 扫描 | 用于检测危险文件和过时软件的 Web 服务器扫描工具 | [sullo/nikto](https://github.com/sullo/nikto)                                   | 7.2k         | 20M+       |
| Masscan    | 端口扫描   | 面向整个互联网的高速端口扫描工具           | [robertdavidgraham/masscan](https://github.com/robertdavidgraham/masscan)       | 21.5k        | 10M+       |
| Hydra      | 弱密码检测  | 登录密码破解工具，支持多种协议            | [vanhauser-thc/thc-hydra](https://github.com/vanhauser-thc/thc-hydra)           | 12.8k        | 30M+       |
| Acunetix   | Web 扫描 | Web 应用程序自动化安全测试工具          | [acunetix/acunetix](https://www.acunetix.com/)                                  | -            | 5M+        |
| DefectDojo | 漏洞管理   | 安全漏洞管理与协作平台                | [DefectDojo/django-DefectDojo](https://github.com/DefectDojo/django-DefectDojo) | 3.2k         | 10M+       |
| X-ray      | Web 扫描 | 安全评估工具，支持漏洞扫描和爬取           | [chaitin/xray](https://github.com/chaitin/xray)                                 | 8.9k         | 15M+       |
| Arachni    | Web 扫描 | 功能丰富的 Web 应用安全扫描框架         | [Arachni/arachni](https://github.com/Arachni/arachni)                           | 4.2k         | 8M+        |
| OpenVAS    | 网络扫描   | 功能全面的漏洞扫描工具，支持多种漏洞检测方式     | [greenbone/openvas-scanner](https://github.com/greenbone/openvas-scanner)       | 3.8k         | 50M+       |

#### <a id="-honeypot-system"></a>🍯 蜜罐系统

| 名称         | 类型     | 应用简介                            | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| ---------- | ------ | ------------------------------- | ------------------------------------------------------------------------- | ------------ | ---------- |
| T-Pot      | 综合蜜罐   | 多蜜罐平台，集成多种蜜罐系统和分析工具             | [telekom-security/tpotce](https://github.com/telekom-security/tpotce)     | 4.8k         | 10M+       |
| HoneyDrive | 蜜罐工具集  | 集成多种蜜罐和分析工具的 Linux 发行版          | [bruteforce-lab/honeydrive](https://github.com/bruteforce-lab/honeydrive) | 1.2k         | 1M+        |
| Cowrie     | SSH 蜜罐 | 中交互式 SSH 和 Telnet 蜜罐，用于记录攻击者的行为 | [cowrie/cowrie](https://github.com/cowrie/cowrie)                         | 4.5k         | 5M+        |
| Dionaea    | 多协议蜜罐  | 用于捕获恶意软件的低交互式蜜罐，支持多种协议          | [DinoTools/dionaea](https://github.com/DinoTools/dionaea)                 | 1.8k         | 2M+        |
| Glastopf   | Web 蜜罐 | 模拟 Web 应用程序漏洞的低交互式蜜罐            | [mushorg/glastopf](https://github.com/mushorg/glastopf)                   | 1.3k         | 1M+        |
| KFSensor   | 入侵检测   | 高级 Windows 蜜罐系统，可模拟各种服务         | [kfsensor/kfsensor](https://github.com/kfsensor/kfsensor)                 | 1k           | 500K+      |
| HoneyTrap  | 多功能蜜罐  | 可扩展的蜜罐框架，支持多种协议和服务              | [honeytrap/honeytrap](https://github.com/honeytrap/honeytrap)             | 1.7k         | 1M+        |
| MHN        | 蜜网管理   | 现代化蜜网管理系统，可简化蜜罐的部署和管理           | [threatstream/mhn](https://github.com/threatstream/mhn)                   | 3.8k         | 2M+        |
| HonSSH     | SSH 代理 | SSH 代理蜜罐，用于记录攻击者的所有 SSH 会话      | [tnich/honssh](https://github.com/tnich/honssh)                           | 1.1k         | 500K+      |

### <a id="-data-analysis"></a>📊 数据分析

#### <a id="-bi-tools"></a>📊 BI 工具

| 名称              | 类型    | 应用简介                           | 开源地址                                                                    | GitHub Stars | Docker 下载量 |
| --------------- | ----- | ------------------------------ | ----------------------------------------------------------------------- | ------------ | ---------- |
| Metabase        | 数据分析  | 简单而强大的数据分析与可视化工具，支持多种数据源       | [metabase/metabase](https://github.com/metabase/metabase)               | 35.2k        | 500M+      |
| Superset        | 数据探索  | Apache 开源的现代化数据探索与可视化平台        | [apache/superset](https://github.com/apache/superset)                   | 55.8k        | 200M+      |
| Redash          | 数据可视化 | 支持多种数据源的查询与可视化工具，适合团队协作        | [getredash/redash](https://github.com/getredash/redash)                 | 24.5k        | 100M+      |
| Grafana         | 监控与分析 | 功能强大的可观测性平台，支持多种数据源和插件         | [grafana/grafana](https://github.com/grafana/grafana)                   | 59.3k        | 3.2B+      |
| Cube.js         | 分析平台  | 开源分析 API 平台，旨在简化复杂的数据分析        | [cube-js/cube.js](https://github.com/cube-js/cube.js)                   | 15.8k        | 50M+       |
| Apache Zeppelin | 数据分析  | 基于 Web 的数据分析与可视化笔记本            | [apache/zeppelin](https://github.com/apache/zeppelin)                   | 6.2k         | 20M+       |
| Tableau         | 商业智能  | 专业的数据可视化与商业智能工具                | [tableau/tableau-server](https://github.com/tableau/tableau-server)     | 2.5k         | 100M+      |
| Looker          | 数据平台  | 现代化数据平台，支持自定义数据模型              | [looker/looker](https://github.com/looker/looker)                       | 1.8k         | 50M+       |
| PowerBI         | 商业分析  | Microsoft 的商业分析工具，支持丰富的数据可视化效果 | [microsoft/powerbi-docker](https://github.com/microsoft/powerbi-docker) | 1.5k         | 20M+       |

#### <a id="-data-visualization"></a>📈 数据可视化

| 名称         | 类型     | 应用简介                          | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| ---------- | ------ | ----------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| ECharts    | 图表库    | Baidu 开源的强大图表库，支持多种可视化类型      | [apache/echarts](https://github.com/apache/echarts)               | 56.8k        | 100M+      |
| D3.js      | 可视化库   | 灵活的 JavaScript 数据可视化库，支持自定义图表 | [d3/d3](https://github.com/d3/d3)                                 | 106k         | 50M+       |
| Chart.js   | 图表库    | 简单易用的 JavaScript 图表库，适合快速实现图表 | [chartjs/Chart.js](https://github.com/chartjs/Chart.js)           | 62.5k        | 200M+      |
| DataV      | 大屏可视化  | Alibaba 开源的数据大屏解决方案，支持多种可视化组件 | [DataV-Team/DataV](https://github.com/DataV-Team/DataV)           | 8.2k         | 10M+       |
| Plotly     | 交互式分析  | 支持多种编程语言的交互式科学可视化库            | [plotly/plotly.js](https://github.com/plotly/plotly.js)           | 15.8k        | 80M+       |
| Highcharts | 商业图表   | 功能强大的 JavaScript 图表库，支持多种图表类型 | [highcharts/highcharts](https://github.com/highcharts/highcharts) | 11.2k        | 150M+      |
| AntV       | 可视化工具集 | Ant Group 开源的数据可视化解决方案        | [antvis/G2](https://github.com/antvis/G2)                         | 11.5k        | 30M+       |
| Three.js   | 3D 可视化 | 广受欢迎的 JavaScript 3D 可视化库      | [mrdoob/three.js](https://github.com/mrdoob/three.js)             | 94.8k        | 40M+       |
| Vega       | 声明式可视化 | 声明式可视化语法，支持复杂的交互设计            | [vega/vega](https://github.com/vega/vega)                         | 10.2k        | 15M+       |

#### <a id="-logging-engine"></a>🔄 日志引擎

| 名称            | 类型     | 应用简介                               | 开源地址                                                                    | GitHub Stars | Docker 下载量 |
| ------------- | ------ | ---------------------------------- | ----------------------------------------------------------------------- | ------------ | ---------- |
| Elasticsearch | 搜索引擎   | 分布式搜索与分析引擎，提供强大的全文检索和数据分析能力        | [elastic/elasticsearch](https://github.com/elastic/elasticsearch)       | 65k          | 1B+        |
| Logstash      | 数据处理   | 动态数据采集管道，支持从多个来源采集和转换数据            | [elastic/logstash](https://github.com/elastic/logstash)                 | 13.5k        | 500M+      |
| Kibana        | 可视化平台  | 数据可视化与管理界面，让数据分析变得简单直观             | [elastic/kibana](https://github.com/elastic/kibana)                     | 18.7k        | 500M+      |
| Fluentd       | 日志采集   | 统一的日志层，支持从多个数据源高效采集日志              | [fluent/fluentd](https://github.com/fluent/fluentd)                     | 12.3k        | 100M+      |
| Loki          | 日志聚合   | 高效的日志聚合系统，专注于日志存储与查询               | [grafana/loki](https://github.com/grafana/loki)                         | 20.5k        | 200M+      |
| Vector        | 数据管道   | 高性能数据管道工具，用于采集、转换和路由可观测性数据         | [vectordotdev/vector](https://github.com/vectordotdev/vector)           | 15.3k        | 20M+       |
| Graylog       | 日志平台   | 集中式日志管理平台，提供强大的搜索与告警功能             | [Graylog2/graylog2-server](https://github.com/Graylog2/graylog2-server) | 7.2k         | 50M+       |
| Filebeat      | 日志采集   | 轻量级日志文件采集器，属于 Elastic Beat 产品系列    | [elastic/beats](https://github.com/elastic/beats)                       | 11.8k        | 300M+      |
| SigNoz        | 可观测性平台 | 开源的应用性能监控与可观测性平台，是 Datadog 的开源替代方案 | [SigNoz/signoz](https://github.com/SigNoz/signoz)                       | 15.2k        | 5M+        |
| GoAccess      | 日志分析   | 实时 Web 日志分析器和交互式查看器，支持终端与浏览器界面     | [allinurl/goaccess](https://github.com/allinurl/goaccess)               | 16.4k        | 10M+       |

### <a id="-document-collaboration"></a>📝 文档协作

#### <a id="-online-documentation"></a>📄 在线文档

| 名称         | 类型          | 应用简介                                        | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| ---------- | ----------- | ------------------------------------------- | ------------------------------------------------------------------------- | ------------ | ---------- |
| Collabora  | 在线办公套件      | 基于 LibreOffice 的在线协作办公套件，支持实时编辑文档、电子表格和演示文稿 | [collabora/code](https://github.com/CollaboraOnline/online)               | 3.2k         | 10M+       |
| OnlyOffice | 在线办公套件      | 功能齐全的开源办公套件，支持文档、电子表格和演示文稿的协作编辑与版本控制        | [onlyoffice/documentserver](https://github.com/ONLYOFFICE/DocumentServer) | 4.5k         | 100M+      |
| Etherpad   | 实时协作文档      | 高度可定制的开源协作文本编辑器，支持实时编辑和插件扩展                 | [etherpad/etherpad-lite](https://github.com/ether/etherpad-lite)          | 14.2k        | 10M+       |
| HedgeDoc   | Markdown 协作 | 实时协作 Markdown 编辑器，支持多种格式导出和权限管理             | [hedgedoc/hedgedoc](https://github.com/hedgedoc/hedgedoc)                 | 4.8k         | 5M+        |
| Cryptpad   | 加密协作        | 零知识加密协作平台，支持对文档、电子表格、演示文稿等多种文件类型进行安全协作      | [cryptpad/cryptpad](https://github.com/cryptpad/cryptpad)                 | 5.2k         | 2M+        |

#### <a id="-knowledge-management"></a>📚 知识管理

| 名称         | 类型   | 应用简介                                  | 开源地址                                                                | GitHub Stars | Docker 下载量 |
| ---------- | ---- | ------------------------------------- | ------------------------------------------------------------------- | ------------ | ---------- |
| Wikijs     | 知识库  | 现代化开源 Wiki 系统，支持 Markdown 编辑、权限管理和多语言 | [requarks/wiki](https://github.com/requarks/wiki)                   | 21.5k        | 50M+       |
| BookStack  | 文档管理 | 简单优雅的文档管理系统，支持章节组织和版本控制               | [bookstackapp/bookstack](https://github.com/BookStackApp/BookStack) | 12.8k        | 30M+       |
| Outline    | 知识库  | 团队知识库与文档管理工具，支持 Markdown 和实时协作        | [outline/outline](https://github.com/outline/outline)               | 20.1k        | 10M+       |
| Documize   | 文档协作 | 智能文档协作平台，支持模板与工作流集成                   | [documize/community](https://github.com/documize/community)         | 1.8k         | 1M+        |
| Docusaurus | 文档网站 | 易于维护的开源文档网站生成器，支持版本控制和多语言             | [facebook/docusaurus](https://github.com/facebook/docusaurus)       | 49.2k        | 5M+        |

#### <a id="-project-management"></a>📋 项目管理

| 名称          | 类型   | 应用简介                          | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| ----------- | ---- | ----------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| Wekan       | 看板工具 | 类似 Trello 的开源看板工具，支持拖放操作和团队协作 | [wekan/wekan](https://github.com/wekan/wekan)                     | 18.7k        | 20M+       |
| Taiga       | 项目管理 | 支持 Scrum 和看板方法的敏捷项目管理平台       | [taigaio/taiga](https://github.com/taigaio/taiga)                 | 6.2k         | 5M+        |
| Planka      | 看板工具 | 支持实时协作和任务跟踪的开源项目管理工具          | [plankanban/planka](https://github.com/plankanban/planka)         | 5.1k         | 2M+        |
| Focalboard  | 项目管理 | Notion 和 Trello 的开源替代方案       | [mattermost/focalboard](https://github.com/mattermost/focalboard) | 16.5k        | 5M+        |
| OpenProject | 项目管理 | 专业的项目管理软件，支持甘特图和敏捷方法          | [opf/openproject](https://github.com/opf/openproject)             | 7.8k         | 10M+       |

#### <a id="️-note-taking-tools"></a>✏️ 笔记工具

| 名称             | 类型   | 应用简介                           | 开源地址                                                         | GitHub Stars | Docker 下载量 |
| -------------- | ---- | ------------------------------ | ------------------------------------------------------------ | ------------ | ---------- |
| Joplin         | 笔记应用 | 开源笔记和待办事项应用，支持 Markdown 和端到端加密 | [joplin/server](https://github.com/laurent22/joplin)         | 38.5k        | 5M+        |
| Trilium        | 知识库  | 分层笔记应用，支持丰富的笔记格式和脚本扩展          | [zadam/trilium](https://github.com/zadam/trilium)            | 22.3k        | 10M+       |
| Standard Notes | 加密笔记 | 采用端到端加密的笔记应用，注重隐私保护和数据长期保存     | [standardnotes/app](https://github.com/standardnotes/app)    | 4.2k         | 2M+        |
| AppFlowy       | 工作空间 | 开源的 Notion 替代方案，支持数据库视图和文档协作   | [appflowy/appflowy](https://github.com/AppFlowy-IO/AppFlowy) | 42.1k        | 1M+        |
| Logseq         | 知识图谱 | 以隐私保护为核心的知识管理与协作平台，支持大纲和双向链接   | [logseq/logseq](https://github.com/logseq/logseq)            | 26.8k        | 1M+        |

### <a id="️-cloud-storage"></a>☁️ 云存储

#### <a id="-file-storage"></a>📁 文件存储

| 名称          | 类型   | 应用简介                      | 开源地址                                                    | GitHub Stars | Docker 下载量 |
| ----------- | ---- | ------------------------- | ------------------------------------------------------- | ------------ | ---------- |
| Nextcloud   | 文件存储 | 功能全面的私有云存储平台，支持文件同步、共享与协作 | [nextcloud/server](https://github.com/nextcloud/server) | 24.5k        | 1B+        |
| Seafile     | 文件存储 | 高性能文件同步与共享平台，注重安全性和可靠性    | [haiwen/seafile](https://github.com/haiwen/seafile)     | 11.2k        | 100M+      |
| Owncloud    | 文件存储 | 开源个人云存储解决方案，提供文件访问与同步功能   | [owncloud/core](https://github.com/owncloud/core)       | 8.5k         | 500M+      |
| FileRun     | 文件管理 | 轻量级文件管理系统，支持在线预览和编辑文件     | [filerun/filerun](https://github.com/filerun/filerun)   | 2.1k         | 10M+       |
| Pydio Cells | 文件平台 | 企业级文件共享平台，具备高级权限管理和协作功能   | [pydio/cells](https://github.com/pydio/cells)           | 1.8k         | 5M+        |

#### <a id="️-object-storage"></a>🗄️ 对象存储

| 名称     | 类型   | 应用简介                             | 开源地址                                                  | GitHub Stars | Docker 下载量 |
| ------ | ---- | -------------------------------- | ----------------------------------------------------- | ------------ | ---------- |
| MinIO  | 对象存储 | 高性能分布式对象存储服务，兼容 Amazon S3 API    | [minio/minio](https://github.com/minio/minio)         | 41.2k        | 1B+        |
| Ceph   | 存储系统 | 分布式存储系统，提供对象、块和文件存储能力            | [ceph/ceph](https://github.com/ceph/ceph)             | 12.5k        | 100M+      |
| Zenko  | 多云存储 | 多云数据控制器，支持跨云存储管理与迁移              | [scality/zenko](https://github.com/scality/zenko)     | 1.2k         | 10M+       |
| Swift  | 对象存储 | OpenStack 的对象存储项目，是一种可扩展的分布式存储系统 | [openstack/swift](https://github.com/openstack/swift) | 2.5k         | 50M+       |
| Garage | 对象存储 | 轻量级 S3 兼容对象存储服务，适用于边缘计算场景        | [garagehq/garage](https://github.com/garagehq/garage) | 3.8k         | 5M+        |

#### <a id="-synchronous-backup"></a>🔄 同步备份

| 名称         | 类型   | 应用简介                   | 开源地址                                                          | GitHub Stars | Docker 下载量 |
| ---------- | ---- | ---------------------- | ------------------------------------------------------------- | ------------ | ---------- |
| Syncthing  | 文件同步 | 去中心化的持续文件同步工具，注重隐私和安全  | [syncthing/syncthing](https://github.com/syncthing/syncthing) | 55.8k        | 100M+      |
| Duplicati  | 备份工具 | 加密在线备份工具，支持多种云存储服务     | [duplicati/duplicati](https://github.com/duplicati/duplicati) | 9.2k         | 50M+       |
| Restic     | 备份工具 | 快速、安全且高效的备份程序，支持多种后端存储 | [restic/restic](https://github.com/restic/restic)             | 21.5k        | 20M+       |
| Kopia      | 备份工具 | 跨平台备份工具，支持加密、重复数据删除和压缩 | [kopia/kopia](https://github.com/kopia/kopia)                 | 5.2k         | 10M+       |
| BorgBackup | 备份工具 | 支持重复数据删除、压缩和加密的备份程序    | [borgbackup/borg](https://github.com/borgbackup/borg)         | 9.8k         | 15M+       |

#### <a id="network-disk-system"></a>💾 网盘系统

| 名称          | 类型    | 应用简介                                 | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| ----------- | ----- | ------------------------------------ | ------------------------------------------------------------------------- | ------------ | ---------- |
| Cloudreve   | 网盘系统  | 支持多种云存储系统，具备在线文件预览和共享功能              | [cloudreve/cloudreve](https://github.com/cloudreve/cloudreve)             | 18.5k        | 20M+       |
| Filebrowser | 文件管理  | 简洁的文件管理界面，支持文件上传、删除、预览和共享            | [filebrowser/filebrowser](https://github.com/filebrowser/filebrowser)     | 22.3k        | 100M+      |
| AriaNg      | 下载工具  | Aria2 的 Web 前端，支持离线下载和 BT 下载功能       | [mayswind/AriaNg](https://github.com/mayswind/AriaNg)                     | 10.8k        | 50M+       |
| Filestash   | 文件管理  | 现代化 Web 文件管理器，支持 FTP、SFTP、WebDAV 等协议 | [mickael-kerjean/filestash](https://github.com/mickael-kerjean/filestash) | 8.2k         | 10M+       |
| Rclone      | 云存储工具 | 用于管理云存储中文件的命令行工具，支持多种云存储服务           | [rclone/rclone](https://github.com/rclone/rclone)                         | 40.5k        | 30M+       |

### <a id="-game-servers"></a>🎮 游戏服务器

#### <a id="-game-management"></a>🎲 游戏管理

| 名称          | 类型            | 应用简介                                  | 开源地址                                                                          | GitHub Stars | Docker 下载量 |
| ----------- | ------------- | ------------------------------------- | ----------------------------------------------------------------------------- | ------------ | ---------- |
| Pterodactyl | 游戏管理面板        | 功能强大的游戏服务器管理面板，支持多种游戏和自动化部署           | [pterodactyl/panel](https://github.com/pterodactyl/panel)                     | 12.5k        | 50M+       |
| LinuxGSM    | 服务器管理         | Linux 游戏服务器管理器，支持安装和管理各种游戏服务器         | [GameServerManagers/LinuxGSM](https://github.com/GameServerManagers/LinuxGSM) | 4.8k         | 10M+       |
| Cuberite    | Minecraft 服务器 | 使用 C++ 编写的高性能 Minecraft 服务器，注重性能和可扩展性 | [cuberite/cuberite](https://github.com/cuberite/cuberite)                     | 3.9k         | 5M+        |
| Velocity    | Minecraft 代理  | 现代化 Minecraft 代理服务器，支持多服务器集群和负载均衡     | [PaperMC/Velocity](https://github.com/PaperMC/Velocity)                       | 2.1k         | 15M+       |
| SteamCMD    | Steam 工具      | 用于安装和更新游戏服务器的 Steam 命令行工具             | [steamcmd/steamcmd](https://github.com/steamcmd/steamcmd)                     | 1.5k         | 100M+      |
| Crafty      | Minecraft 管理器 | 简单易用的 Minecraft 服务器 Web 管理面板          | [CraftyControl/Crafty](https://github.com/CraftyControl/Crafty)               | 1.2k         | 2M+        |

#### <a id="️-gaming-tools"></a>🛠️ 游戏工具

| 名称       | 类型     | 应用简介                             | 开源地址                                                                          | GitHub Stars | Docker 下载量 |
| -------- | ------ | -------------------------------- | ----------------------------------------------------------------------------- | ------------ | ---------- |
| MCRcon   | 远程控制   | Minecraft 服务器的 RCON 客户端，支持远程执行命令 | [Tiiffi/mcrcon](https://github.com/Tiiffi/mcrcon)                             | 1.8k         | 5M+        |
| AMP      | 服务监控   | 游戏服务器应用管理面板，支持性能监控和自动重启          | [CubeCoders/AMP](https://github.com/CubeCoders/AMP)                           | 1.2k         | 3M+        |
| ARRCON   | 远程管理   | 通用游戏服务器 RCON 工具，支持多种游戏协议         | [radj307/ARRCON](https://github.com/radj307/ARRCON)                           | 0.8k         | 1M+        |
| GameDig  | 状态查询   | 游戏服务器状态查询库，支持多种游戏协议              | [gamedig/node-gamedig](https://github.com/gamedig/node-gamedig)               | 2.1k         | 2M+        |
| LGSM-Web | Web 面板 | LinuxGSM 的 Web 管理界面，提供图形化服务器管理功能 | [GameServerManagers/LGSM-Web](https://github.com/GameServerManagers/LGSM-Web) | 0.5k         | 1M+        |

#### <a id="-minecraft-servers"></a>🎯 Minecraft 服务器

| 名称        | 类型             | 应用简介                                   | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| --------- | -------------- | -------------------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| Paper     | Minecraft 服务器  | 基于 Spigot 优化分支构建的高性能 Minecraft 服务器     | [PaperMC/Paper](https://github.com/PaperMC/Paper)                 | 8.2k         | 80M+       |
| Spigot    | Minecraft 服务器  | 广受欢迎的 Minecraft 服务器，支持插件并具有高度可定制性      | [SpigotMC/Spigot](https://github.com/SpigotMC/Spigot)             | 4.5k         | 60M+       |
| Purpur    | Minecraft 服务器  | 基于 Paper 构建的高性能服务器，提供更多自定义选项           | [PurpurMC/Purpur](https://github.com/PurpurMC/Purpur)             | 1.8k         | 20M+       |
| Waterfall | Minecraft 代理   | 高性能 Minecraft 代理服务器，是 BungeeCord 的优化分支 | [PaperMC/Waterfall](https://github.com/PaperMC/Waterfall)         | 1.5k         | 15M+       |
| MineOS    | Minecraft 管理面板 | 基于 Web 的 Minecraft 服务器控制面板             | [hexparrot/mineos-node](https://github.com/hexparrot/mineos-node) | 1.2k         | 5M+        |
| McMyAdmin | Minecraft 管理面板 | 专业的 Minecraft 服务器管理面板，支持插件和模块管理        | [McMyAdmin/MCMA](https://github.com/McMyAdmin/MCMA)               | 0.9k         | 10M+       |

#### <a id="-multiplayer-servers"></a>🎲 多人游戏服务器

| 名称       | 类型   | 应用简介                                                                      | 开源地址                                                                             | GitHub Stars | Docker 下载量 |
| -------- | ---- | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ------------ | ---------- |
| Valheim  | 北欧神话 | Valheim 专用服务器，支持 MOD 和世界存档                                                | [lloesche/valheim-server](https://github.com/lloesche/valheim-server)            | 2.8k         | 30M+       |
| Factorio | 工厂模拟 | Factorio 专用服务器，支持多人游戏和 MOD                                                | [factoriotools/factorio](https://github.com/factoriotools/factorio)              | 1.5k         | 25M+       |
| Terraria | 沙盒冒险 | Terraria 专用服务器，支持多人游戏和地图管理                                                | [beardedio/terraria](https://github.com/beardedio/terraria)                      | 1.2k         | 20M+       |
| CS:GO    | 射击游戏 | Counter-Strike: Global Offensive dedicated servers                        | [Counter-Strike: Global Offensive 专用服务器](https://github.com/CM2Walki/csgo)       | 1.1k         | 40M+       |
| ARK      | 生存游戏 | ARK: Survival Evolved dedicated server, supporting mods and multiple maps | [ARK: Survival Evolved 专用服务器，支持 MOD 和多张地图](https://github.com/thmhoag/arkserver) | 0.9k         | 15M+       |
| Rust     | 生存游戏 | Rust 专用服务器，支持插件和自定义配置                                                     | [Didstopia/rust-server](https://github.com/Didstopia/rust-server)                | 0.8k         | 35M+       |

### <a id="-web-tools"></a>📡 Web 工具

#### <a id="-web-proxy"></a>🌐 Web 代理

| 名称                  | 类型    | 应用简介                                 | 开源地址                                                                                              | GitHub Stars | Docker 下载量 |
| ------------------- | ----- | ------------------------------------ | ------------------------------------------------------------------------------------------------- | ------------ | ---------- |
| Traefik             | 反向代理  | 现代化 HTTP 反向代理和负载均衡器，支持自动服务发现和 SSL 配置 | [traefik/traefik](https://github.com/traefik/traefik)                                             | 45k          | 10B+       |
| HAProxy             | 负载均衡  | 高性能 TCP/HTTP 负载均衡器，支持多种负载均衡算法        | [haproxy/haproxy](https://github.com/haproxy/haproxy)                                             | 4.2k         | 1B+        |
| Nginx Proxy Manager | 反向代理  | 可视化 Nginx 配置工具，支持自动化管理 SSL 证书        | [NginxProxyManager/nginx-proxy-manager](https://github.com/NginxProxyManager/nginx-proxy-manager) | 16k          | 100M+      |
| Squid               | 正向代理  | 功能丰富的 Web 缓存代理服务器，支持访问控制和缓存管理        | [squid-cache/squid](https://github.com/squid-cache/squid)                                         | 1.5k         | 500M+      |
| Caddy               | 反向代理  | 支持自动配置 HTTPS 的 Web 服务器，配置简单且性能出色     | [caddyserver/caddy](https://github.com/caddyserver/caddy)                                         | 50k          | 200M+      |
| 3proxy              | 多协议代理 | 轻量级代理服务器，支持 HTTP、SOCKS、FTP 等多种代理协议   | [3proxy/3proxy](https://github.com/3proxy/3proxy)                                                 | 2.8k         | 50M+       |
| Envoy               | 服务代理  | 云原生高性能边缘代理和服务代理，支持服务网格               | [envoyproxy/envoy](https://github.com/envoyproxy/envoy)                                           | 22k          | 500M+      |
| NGINX               | 反向代理  | 高性能 HTTP 和反向代理服务器，支持负载均衡和缓存          | [nginx/nginx](https://github.com/nginx/nginx)                                                     | 18k          | 10B+       |

#### <a id="-vpn-service"></a>🔐 VPN 服务

| 名称          | 类型     | 应用简介                                | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| ----------- | ------ | ----------------------------------- | ------------------------------------------------------------------------- | ------------ | ---------- |
| OpenVPN     | VPN 服务 | 最受欢迎的开源 VPN 解决方案，支持多种身份验证方式和加密协议    | [OpenVPN/openvpn](https://github.com/OpenVPN/openvpn)                     | 8.2k         | 500M+      |
| WireGuard   | VPN 服务 | 新一代高性能 VPN 协议实现，配置简单，性能出色           | [WireGuard/wireguard-tools](https://github.com/WireGuard/wireguard-tools) | 7.1k         | 200M+      |
| Pritunl     | VPN 管理 | 企业级 OpenVPN 服务器管理平台，支持多服务器部署        | [pritunl/pritunl](https://github.com/pritunl/pritunl)                     | 5.2k         | 50M+       |
| OpenConnect | VPN 服务 | 兼容 Cisco AnyConnect 的开源 VPN 客户端和服务器 | [openconnect/openconnect](https://github.com/openconnect/openconnect)     | 3.1k         | 30M+       |
| SoftEther   | VPN 服务 | 多协议 VPN 服务器，支持 SSL-VPN、L2TP 和 IPsec | [SoftEtherVPN/SoftEtherVPN](https://github.com/SoftEtherVPN/SoftEtherVPN) | 9.8k         | 100M+      |

#### <a id="-dns-service"></a>🌍 DNS 服务

| 名称             | 类型      | 应用简介                                           | 开源地址                                                                            | GitHub Stars | Docker 下载量 |
| -------------- | ------- | ---------------------------------------------- | ------------------------------------------------------------------------------- | ------------ | ---------- |
| Pi-hole        | 广告过滤    | 网络级广告和互联网跟踪器的黑洞，提供 DNS 级广告拦截功能                 | [pi-hole/pi-hole](https://github.com/pi-hole/pi-hole)                           | 42k          | 1B+        |
| CoreDNS        | DNS 服务器 | 灵活且可扩展的 DNS 服务器，支持多种后端存储和插件系统                  | [coredns/coredns](https://github.com/coredns/coredns)                           | 10.5k        | 10B+       |
| AdGuard Home   | 广告过滤    | 提供全网广告和跟踪器拦截功能的 DNS 服务器                        | [AdguardTeam/AdGuardHome](https://github.com/AdguardTeam/AdGuardHome)           | 18k          | 500M+      |
| Technitium DNS | DNS 管理  | 跨平台开源 DNS 服务器，支持 DNS-over-HTTPS 和 DNS-over-TLS | [TechnitiumSoftware/DnsServer](https://github.com/TechnitiumSoftware/DnsServer) | 2.5k         | 50M+       |
| PowerDNS       | DNS 服务器 | 企业级 DNS 服务器，支持多种后端数据库和高可用配置                    | [PowerDNS/pdns](https://github.com/PowerDNS/pdns)                               | 3k           | 100M+      |
| Unbound        | DNS 解析器 | 支持验证、递归查询和缓存的 DNS 解析器，注重安全性和性能                 | [NLnetLabs/unbound](https://github.com/NLnetLabs/unbound)                       | 1.2k         | 200M+      |
| BIND           | DNS 服务器 | 应用最广泛的 DNS 软件，提供完整的 DNS 服务器功能                  | [isc-projects/bind9](https://github.com/isc-projects/bind9)                     | 2.8k         | 300M+      |
| DNSCrypt-proxy | DNS 加密  | 支持现代加密 DNS 协议的 DNS 代理，可提升 DNS 查询的安全性和隐私性       | [DNSCrypt/dnscrypt-proxy](https://github.com/DNSCrypt/dnscrypt-proxy)           | 10k          | 100M+      |

#### <a id="-network-monitoring"></a>📡 网络监控

| 名称         | 类型   | 应用简介                         | 开源地址                                                                            | GitHub Stars | Docker 下载量 |
| ---------- | ---- | ---------------------------- | ------------------------------------------------------------------------------- | ------------ | ---------- |
| Prometheus | 监控系统 | 开源监控和告警系统，支持多维度数据模型和强大的查询语言  | [prometheus/prometheus](https://github.com/prometheus/prometheus)               | 50.2k        | 2B+        |
| Zabbix     | 监控平台 | 企业级分布式监控解决方案，支持自动发现和模板管理     | [zabbix/zabbix](https://github.com/zabbix/zabbix)                               | 4.2k         | 500M+      |
| Grafana    | 可视化  | 功能强大的指标数据和日志可视化平台，支持多种数据源    | [grafana/grafana](https://github.com/grafana/grafana)                           | 58k          | 3B+        |
| Nagios     | 监控系统 | 经典的 IT 基础设施监控系统，支持插件扩展和自定义监控 | [NagiosEnterprises/nagioscore](https://github.com/NagiosEnterprises/nagioscore) | 2.8k         | 50M+       |
| Netdata    | 实时监控 | 资源占用低的分布式实时性能与运行状况监控系统       | [netdata/netdata](https://github.com/netdata/netdata)                           | 65.2k        | 1B+        |

### <a id="-collaborative-office"></a>🤝 协同办公

#### <a id="-team-communication"></a>💬 团队沟通

| 名称          | 类型   | 应用简介                         | 开源地址                                                                | GitHub Stars | Docker 下载量 |
| ----------- | ---- | ---------------------------- | ------------------------------------------------------------------- | ------------ | ---------- |
| Rocket.Chat | 即时通讯 | 功能丰富的团队聊天平台，支持实时消息、文件共享和视频会议 | [RocketChat/Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) | 37.2k        | 500M+      |
| Mattermost  | 团队协作 | 开源企业级团队沟通平台，支持消息收发、文件共享和集成   | [mattermost/mattermost](https://github.com/mattermost/mattermost)   | 27.1k        | 100M+      |
| Element     | 即时通讯 | 基于 Matrix 协议的安全通信工具，支持端到端加密  | [vector-im/element-web](https://github.com/vector-im/element-web)   | 9.2k         | 50M+       |
| Jitsi Meet  | 视频会议 | 高质量开源视频会议平台，支持屏幕共享和聊天        | [jitsi/jitsi-meet](https://github.com/jitsi/jitsi-meet)             | 20.3k        | 200M+      |
| Let's Chat  | 团队聊天 | 轻量级团队聊天应用，支持文件上传和表情符号        | [sdelements/lets-chat](https://github.com/sdelements/lets-chat)     | 9.5k         | 10M+       |

#### <a id="-project-collaboration"></a>👥 项目协作

| 名称          | 类型   | 应用简介                        | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| ----------- | ---- | --------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| Redmine     | 项目管理 | 灵活的项目管理和问题跟踪系统，支持多项目管理和工时跟踪 | [redmine/redmine](https://github.com/redmine/redmine)             | 4.8k         | 100M+      |
| Kanboard    | 看板工具 | 简单而强大的可视化项目管理工具，支持任务管理和工时跟踪 | [kanboard/kanboard](https://github.com/kanboard/kanboard)         | 7.8k         | 50M+       |
| Leantime    | 项目管理 | 面向小型团队和初创企业的精益项目管理系统        | [leantime/leantime](https://github.com/leantime/leantime)         | 3.2k         | 5M+        |
| Phabricator | 开发协作 | 功能完整的软件开发协作平台，支持代码审查和任务管理   | [phacility/phabricator](https://github.com/phacility/phabricator) | 12.1k        | 20M+       |
| Tuleap      | 项目管理 | 企业级开源项目管理平台，支持敏捷开发和文档管理     | [Enalean/tuleap](https://github.com/Enalean/tuleap)               | 1.2k         | 5M+        |

#### <a id="-workflow"></a>⚡ 工作流

| 名称           | 类型     | 应用简介                         | 开源地址                                                                      | GitHub Stars | Docker 下载量 |
| ------------ | ------ | ---------------------------- | ------------------------------------------------------------------------- | ------------ | ---------- |
| n8           | 工作流自动化 | 功能强大的工作流自动化工具，支持多种服务集成和自定义节点 | [n8n-io/n8n](https://github.com/n8n-io/n8n)                               | 39.1k        | 63M+       |
| Camunda      | 流程引擎   | 开源业务流程管理平台，支持 BPMN 工作流建模和执行  | [camunda/camunda-bpm](https://github.com/camunda/camunda-bpm)             | 4.2k         | 28M+       |
| Formio       | 表单平台   | 企业级表单和 API 平台，支持拖放式表单设计和工作流  | [formio/formio](https://github.com/formio/formio)                         | 2.9k         | 10M+       |
| ProcessMaker | 工作流平台  | 企业级业务流程管理系统，支持流程设计和表单管理      | [processmaker/processmaker](https://github.com/processmaker/processmaker) | 2.1k         | 5M+        |
| Activiti     | 工作流引擎  | 轻量级业务流程引擎，支持 BPMN 2.0 标准     | [Activiti/Activiti](https://github.com/Activiti/Activiti)                 | 9.5k         | 15M+       |

#### <a id="-resource-management"></a>📊 资源管理

| 名称        | 类型     | 应用简介                            | 开源地址                                                          | GitHub Stars | Docker 下载量 |
| --------- | ------ | ------------------------------- | ------------------------------------------------------------- | ------------ | ---------- |
| ERPNext   | ERP 系统 | 全面的企业资源规划系统，支持财务、库存和人力资源管理      | [frappe/erpnext](https://github.com/frappe/erpnext)           | 15.8k        | 50M+       |
| Odoo      | 业务管理   | 模块化企业管理软件，涵盖 CRM、财务、库存等领域       | [odoo/odoo](https://github.com/odoo/odoo)                     | 31.2k        | 100M+      |
| Snipe-IT  | 资产管理   | IT 资产管理系统，支持设备跟踪和维护管理           | [snipe/snipe-it](https://github.com/snipe/snipe-it)           | 8.9k         | 20M+       |
| Dolibarr  | 业务管理   | 面向中小企业的 ERP/CRM 系统，支持销售、财务和库存管理 | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr)     | 4.2k         | 10M+       |
| OrangeHRM | 人力资源   | 全面的人力资源管理系统，支持员工信息和考勤管理         | [orangehrm/orangehrm](https://github.com/orangehrm/orangehrm) | 1.8k         | 5M+        |

### <a id="️-personal-knowledge-management"></a>🗂️ 个人知识管理

#### <a id="-note-system"></a>📝 笔记系统

| 名称       | 类型   | 应用简介                           | 开源地址                                                         | GitHub Stars | Docker 下载量 |
| -------- | ---- | ------------------------------ | ------------------------------------------------------------ | ------------ | ---------- |
| Joplin   | 笔记应用 | 开源笔记和待办事项应用，支持 Markdown 和端到端加密 | [joplin/server](https://github.com/laurent22/joplin)         | 38.5k        | 5M+        |
| Trilium  | 知识库  | 分层笔记应用，支持丰富的笔记格式和脚本扩展          | [zadam/trilium](https://github.com/zadam/trilium)            | 22.3k        | 10M+       |
| AppFlowy | 工作空间 | 开源的 Notion 替代方案，支持数据库视图和文档协作   | [appflowy/appflowy](https://github.com/AppFlowy-IO/AppFlowy) | 42.1k        | 1M+        |
| Logseq   | 知识图谱 | 以隐私保护为核心的知识管理与协作平台，支持大纲和双向链接   | [logseq/logseq](https://github.com/logseq/logseq)            | 26.8k        | 1M+        |
| Dendron  | 知识库  | 基于 VSCode 的分层笔记系统，适合开发者使用      | [dendronhq/dendron](https://github.com/dendronhq/dendron)    | 4.2k         | 500k+      |

#### <a id="-task-management"></a>✅ 任务管理

| 名称                 | 类型   | 应用简介                        | 开源地址                                                                              | GitHub Stars | Docker 下载量 |
| ------------------ | ---- | --------------------------- | --------------------------------------------------------------------------------- | ------------ | ---------- |
| Vikunja            | 任务管理 | 现代化的待办事项和项目管理工具，支持看板视图和列表视图 | [vikunja/vikunja](https://github.com/go-vikunja/vikunja)                          | 3.2k         | 2M+        |
| Super Productivity | 时间管理 | 集成番茄钟和任务跟踪功能的个人效率工具         | [johannesjo/super-productivity](https://github.com/johannesjo/super-productivity) | 8.1k         | 500k+      |
| Habitica           | 习惯养成 | 通过游戏化方式帮助用户养成习惯的任务管理工具      | [HabitRPG/habitica](https://github.com/HabitRPG/habitica)                         | 10.2k        | 1M+        |
| TaskBoard          | 任务看板 | 面向个人和小型团队的简易任务管理工具          | [kiswa/taskboard](https://github.com/kiswa/taskboard)                             | 1.2k         | 200k+      |
| Tracks             | 时间管理 | 基于 GTD 理念的任务管理系统            | [TracksApp/tracks](https://github.com/TracksApp/tracks)                           | 1.5k         | 100k+      |

#### <a id="-bookmark-management"></a>🔖 书签管理

| 名称       | 类型      | 应用简介                             | 开源地址                                                              | GitHub Stars | Docker 下载量 |
| -------- | ------- | -------------------------------- | ----------------------------------------------------------------- | ------------ | ---------- |
| Linking  | 书签管理    | 一款简单的个人书签管理工具，支持标签和搜索功能          | [sissbruecker/linkding](https://github.com/sissbruecker/linkding) | 3.8k         | 5M+        |
| Shiori   | 书签管理    | 一款简单的自托管书签管理工具，支持离线阅读和标签功能       | [go-shiori/shiori](https://github.com/go-shiori/shiori)           | 8.5k         | 2M+        |
| Shaarli  | 链接分享    | 一个个人链接分享平台，支持私密分享和公开分享           | [shaarli/shaarli](https://github.com/shaarli/shaarli)             | 4.2k         | 1M+        |
| Wallabag | 稍后阅读    | 一款用于保存网页内容的工具，支持标签和全文搜索          | [wallabag/wallabag](https://github.com/wallabag/wallabag)         | 7.8k         | 10M+       |
| Pinry    | 图片与文本收藏 | 一款图片书签工具，提供类似 Pinterest 的自托管解决方案 | [pinry/pinry](https://github.com/pinry/pinry)                     | 3.1k         | 500k+      |

#### <a id="-profile"></a>👤 个人资料

| 名称            | 类型     | 应用简介                        | 开源地址                                                                          | GitHub Stars | Docker 下载量 |
| ------------- | ------ | --------------------------- | ----------------------------------------------------------------------------- | ------------ | ---------- |
| Bitwarden     | 密码管理   | 一款安全的密码管理器，支持多设备同步和密码共享     | [bitwarden/server](https://github.com/bitwarden/server)                       | 12.8k        | 50M+       |
| Monica        | 个人 CRM | 个人关系管理系统，用于记录联系人信息及互动情况     | [monicahq/monica](https://github.com/monicahq/monica)                         | 19.2k        | 10M+       |
| Paperless-ngx | 文档管理   | 一款文档扫描与归档系统，支持 OCR 和自动标记    | [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | 12.5k        | 5M+        |
| Wagtail       | 个人网站   | 一款灵活的个人网站和博客系统，基于 Django 开发 | [Wagtail/wagtail](https://github.com/wagtail/wagtail)                         | 15.8k        | 2M+        |
| RedNotebook   | 日记工具   | 一款支持标签和模板的个人日记应用            | [jendrikseipp/rednotebook](https://github.com/jendrikseipp/rednotebook)       | 2.1k         | 100k+      |

## <a id="contribution-guidelines"></a>贡献指南

欢迎参与贡献！请阅读[贡献指南](https://github.com/arch3rPro/Awesome-Docker/blob/main/CONTRIBUTING.md)，了解如何开始参与。

### <a id="contribution-standards"></a>贡献规范

* 确保推荐的资源具有较高质量
* 添加新资源时，请提供简短的中文介绍
* 保持分类整洁、合理
* 检查链接是否有效
