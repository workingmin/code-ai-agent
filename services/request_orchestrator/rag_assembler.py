"""请求编排服务 - RAG 检索与上下文装配模块。

职责:
- 调用知识库检索端(向量召回 + 重排)获取相关 chunk
- 按信任分层做简单加分加权(SADS_INPUT_DRAFT C4):
    - `internal_release` 加 +0.15
    - `public_oss`       加 +0.05
    - 其他内部分支       加 0(中性参与召回,不加权)
- 装配到 system prompt
- 失败软降级:跳过检索增强,直接将原始 query 发给推理模型;
  降级**对用户静默**(不告知,详 [[project-ux-error-vs-degradation]])

详 SADS §4.2.1 + §6.1.2 + [[project-code-ingestion-strategy]]。
"""

from typing import Any


TRUST_BONUS = {
    "internal_release": 0.15,
    "public_oss": 0.05,
}


async def retrieve_and_rerank(query: str, top_k: int = 10) -> list[dict[str, Any]]:
    """调用检索端向量召回 + 重排,返回 Top-K chunk。

    失败抛 RetrievalUnavailableError(由上层 assemble_context 捕获并软降级)。
    """
    raise NotImplementedError


def apply_trust_weighting(chunks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """对召回 chunk 按 metadata.source 信任分层加分加权;返回重排后的 chunk。"""
    raise NotImplementedError


async def assemble_context(query: str, messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """主入口:检索 + 加权 + 装配到 system prompt 后返回新 messages 数组。

    检索失败时静默降级,返回原 messages 数组不变。
    """
    raise NotImplementedError
