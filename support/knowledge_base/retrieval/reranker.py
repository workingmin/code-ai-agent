"""知识库检索 - 重排模块。

业务主链路 ③ 节段后半:
对 vector_recall 召回的 Top-K 候选用 bge-reranker-v2-m3 cross-encoder 精排,
取 Top-5 输出给 request_orchestrator.rag_assembler。

调用协议:对外暴露 Cohere /v1/rerank 兼容(详 SADS §6.2),
内部通过 Ollama HTTP 调用 code-rerank-v1。

失败语义:软降级,失败时返回原 vector 召回顺序(详 [[project-v1-failure-handling]])。
"""

from typing import Any

DEFAULT_TOP_N = 5


async def rerank(
    query: str,
    documents: list[dict[str, Any]],
    top_n: int = DEFAULT_TOP_N,
) -> list[dict[str, Any]]:
    """对召回候选做 cross-encoder 精排。

    Args:
        query: 用户查询文本。
        documents: vector_recall.recall 输出的候选列表。
        top_n: 精排后保留数量(默认 5)。

    Returns:
        精排后的文档列表,每个元素包含原 metadata + 新增 `rerank_score` 字段。
        失败时回退原顺序前 `top_n` 个,不抛异常。
    """
    raise NotImplementedError
