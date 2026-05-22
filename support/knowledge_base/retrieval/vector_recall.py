"""知识库检索 - Milvus 向量召回模块。

业务主链路 ③ 节段:
1. 调用 TEI(code-embedding-v1)将 query 编码为 dense vector
2. Milvus HNSW 检索 Top-K 候选 chunk
3. 输出供 reranker 精排

HNSW 索引参数(详 SADS §3.2 + §7.1):
- M = 16
- efConstruction = 200
- efSearch = 64

失败语义:软降级,空召回不抛错(详 [[project-v1-failure-handling]] + SADS §5.4.1)。
"""

from typing import Any

HNSW_M = 16
HNSW_EF_CONSTRUCTION = 200
HNSW_EF_SEARCH = 64
DEFAULT_TOP_K = 20

COLLECTION_NAME = "code_ai_kb_chunks"


async def encode_query(query: str) -> list[float]:
    """调用 TEI 将 query 编码为 dense vector。"""
    raise NotImplementedError


async def recall(
    query: str,
    top_k: int = DEFAULT_TOP_K,
    metadata_filter: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """向量召回 Top-K 候选 chunk。

    Args:
        query: 用户查询文本。
        top_k: 召回数量(默认 20,经 reranker 后取 Top-5)。
        metadata_filter: 元数据过滤表达式(如限定来源 / 信任档位)。

    Returns:
        每个 chunk 包含 `text` / `metadata`(含 `trust_tier` 等) / `score` 字段。
        失败时返回 `[]` 触发软降级,不抛异常。
    """
    raise NotImplementedError
