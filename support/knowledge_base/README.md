# 知识库子系统(Knowledge Base)

支撑子系统之一,**本项目自建子模块**(非外部依赖,详 [[project-knowledge-base-submodule]])。

## 目录

```
knowledge_base/
├── retrieval/                  # 在线 RAG(业务主链路 ③)
│   ├── vector_recall.py        # Milvus HNSW 召回
│   └── reranker.py             # bge-reranker-v2-m3 精排
└── ingestion/                  # 离线摄入(cron 调度)
    ├── wiki_ingester.py        # Wiki 治理类知识源
    ├── git_ingester.py         # 公司内部 Git 仓库
    ├── public_ingester.py      # 外部公开开源代码
    ├── chunker.py              # tree-sitter / Markdown 切片
    └── retry_handler.py        # 失败重试 + 续摄入
```

## 在线 RAG 路径

业务主链路 ③ 节段:`query → encode (TEI) → Milvus 召回 Top-20 → bge-reranker 精排 Top-5 → 上下文拼装(详 [services/request_orchestrator/rag_assembler.py](../../services/request_orchestrator/rag_assembler.py))`。

软降级:任一环节失败返回空召回,不阻断主链路(详 [[project-v1-failure-handling]])。

## 离线摄入路径

cron 调度(详 [ops/ingestion_cron.sh](../../ops/ingestion_cron.sh)),三类源并行:

| 源 | 入口 | 信任档位 |
| ---- | ---- | ---- |
| Wiki 治理类 | DB 旁路全量 + REST 增量 | `wiki` |
| 公司内部 Git | CLI 克隆 + 平台 API 元数据 | `internal_release`(发布主干) / `internal` |
| 外部公开开源 | 白名单 clone | `public_oss` |

详 [[project-rag-ingestion-strategy]] + [[project-code-ingestion-strategy]]。

## 信任档位与重排加权

| 档位 | rerank 加权 |
| ---- | ---- |
| `internal_release` | +0.15 |
| `public_oss` | +0.05 |
| 其他 | 0 |

加权在 [services/request_orchestrator/rag_assembler.py](../../services/request_orchestrator/rag_assembler.py) 的 `apply_trust_weighting` 实施,本子系统只负责打标。
