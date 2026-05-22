"""知识库 - 离线摄入路径。

V1.0 摄入源:
- wiki_ingester:wiki 治理类文档(DB 旁路全量 + REST 增量)
- git_ingester:公司内部仓库(CLI 拉代码 + API 拉元数据)
- public_ingester:外部公开开源代码(批量克隆 + 信任档位打标)
- chunker:tree-sitter AST 切片器(代码) + Markdown 段落切片器(文本)
- retry_handler:失败重试 + 上次成功点续摄入

调度:cron(详 ops/ingestion_cron.sh)。
信任档位:internal_release +0.15 / public_oss +0.05 / 其他 +0(详 [[project-code-ingestion-strategy]])。
"""
