# 公司内部编程智能体平台(code-ai-agent)

公司自主可控的编程智能体平台,V1.0 PoC 过渡阶段建设范围:在 2 × RTX 4090 算力底线下,以最小化资源投入承接 10 个高频研发场景,统一对外 OpenAI 兼容协议接口,主流 IDE 插件(Continue / Cline / Cursor)零改造接入。

详细架构与决策依据见 [docs/project-analysis/SYSTEM_ARCHITECTURE_DESIGN_SPECIFICATION.md](docs/project-analysis/SYSTEM_ARCHITECTURE_DESIGN_SPECIFICATION.md)。

## 仓库结构

```
code-ai-agent/
├── services/                          # 业务子系统(业务主链路 4 个部署单元)
│   ├── access_gateway/                #   ① 接入网关 (nginx + FastAPI + gRPC server)
│   ├── request_orchestrator/          #   ② 请求编排服务 (FastAPI + httpx + redis-py)
│   ├── inference_coordinator/         #   ③ 推理协调服务 (redis-py + httpx + gRPC client)
│   └── inference_cluster/             #   ④ 推理服务集群 (Ollama + TEI 部署配置)
├── support/                           # 支撑子系统
│   ├── knowledge_base/                #   - 知识库(检索端 + 摄入端)
│   └── search_proxy/                  #   - 联网搜索替代子模块(SearxNG + 自建垂直搜索)
├── shared/                            # 横切关注点 + 共享工具
│   ├── proto/                         #   - gRPC proto 定义(回灌通道)
│   ├── schemas/                       #   - OpenAI / Cohere 协议 Pydantic 模型
│   ├── model_abstraction/             #   - 模型抽象层(应用层不直接耦合 Ollama/TEI)
│   ├── redis_streams/                 #   - Redis Streams 操作封装
│   ├── observability/                 #   - Prometheus 指标 + Loki 日志封装
│   └── log_sanitizer.py               #   - 密钥形态正则脱敏
├── ops/                               # 运维脚本(开发人员自维,详 SADS §5.5)
├── deploy/                            # 部署清单(nginx 配置 + Dockerfile)
├── config/                            # 环境配置示例(.env.{dev,staging,prod}.example)
├── tests/                             # 单元测试 + 集成测试
└── docs/                              # 项目文档(PIR / SRS / SADS 等)
    └── project-analysis/
```

## V1.0 模型基线

| 角色 | model id | 基线 | 部署 |
| ---- | ---- | ---- | ---- |
| 主推理 | `code-chat-v1` | Qwen3-Coder-14B-Int8 | GPU(Ollama) |
| FIM 补全 | `code-fim-v1` | Qwen2.5-Coder-3B | GPU(Ollama,与主推理共置) |
| 嵌入 | `code-embedding-v1` | bge-large-zh-v1.5 | CPU(TEI) |
| 重排 | `code-rerank-v1` | bge-reranker-v2-m3 | CPU(Ollama) |
| 分类(内部) | `code-classify-v1` | Qwen2.5-0.5B-Instruct | CPU(Ollama) |

## 本地开发起步

```bash
# 1. 启动横切关注点依赖(Redis / MySQL / Milvus / MinIO / Prom / Loki / Grafana)
docker compose up -d

# 2. 安装 Python 依赖(需 Python 3.11+)
pip install -e .

# 3. 启动业务主链路服务(各自 uvicorn 直起)
uvicorn services.access_gateway.app:app --port 8000
uvicorn services.request_orchestrator.app:app --port 8001
python -m services.inference_coordinator.app
```

## 文档索引

- [PIR 立项报告](docs/project-analysis/PROJECT_PROPOSAL.md)
- [SRS 软件需求规格说明书](docs/project-analysis/SOFTWARE_SPEC.md)
- [SADS 系统架构设计说明书](docs/project-analysis/SYSTEM_ARCHITECTURE_DESIGN_SPECIFICATION.md)
- [V1.0 已知挂账 / V2.0 演进路线](docs/project-analysis/V1_OPEN_ISSUES_AND_V2_ROADMAP.md)
