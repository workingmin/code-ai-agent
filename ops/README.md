# 运维脚本(ops/)

V1.0 模型层裸机部署 + 应用层早期裸机/云服务器直装(详 [[project-v1-model-deployment-baremetal]] + [[project-v1-app-layer-python-stack]]),开发人员自行编制运维脚本。

| 脚本 | 用途 |
| ---- | ---- |
| [model_pull.sh](model_pull.sh) | 拉取 5 类模型权重 |
| [ollama_start.sh](ollama_start.sh) | 启动 Ollama 并注册 4 个 Modelfile(GPU 共置 chat+fim,CPU 跑 rerank+classify) |
| [tei_start.sh](tei_start.sh) | Docker 启动 TEI 嵌入服务 |
| [health_check.sh](health_check.sh) | 全栈健康检查(滚动升级前后调用) |
| [ingestion_cron.sh](ingestion_cron.sh) | 知识库摄入 cron 入口 |
| [proto_compile.sh](proto_compile.sh) | 从 .proto 生成 Python gRPC stub |
| [log_inspect.sh](log_inspect.sh) | 按 request_id 从 Loki 取日志 |

详 SADS §5.5。
