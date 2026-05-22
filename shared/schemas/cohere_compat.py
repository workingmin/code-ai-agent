"""Cohere 兼容协议数据结构(/v1/rerank)。

V1.0 对外暴露(详 SADS §6.2):
- POST /v1/rerank → RerankRequest / RerankResponse
"""

from typing import Literal

from pydantic import BaseModel


class RerankRequest(BaseModel):
    model: str  # `code-rerank-v1`
    query: str
    documents: list[str]
    top_n: int | None = None
    return_documents: bool = False


class RerankResult(BaseModel):
    index: int
    relevance_score: float
    document: dict[str, str] | None = None


class RerankResponse(BaseModel):
    id: str
    results: list[RerankResult]
    meta: dict[str, str | int] = {}
