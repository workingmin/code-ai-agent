"""推理协调服务 - 推理调用与流式透传模块。

业务主链路 ⑤ ⑥ 节段:用 httpx.AsyncClient 调用推理服务(Ollama / TEI)
`stream=true`,按 chunk 透传 token 到下游回灌通道。

超时策略:
- 60 秒 idle timeout(无 chunk 到达即视为推理卡死)
- 触发后向客户端返回 503 + 友好提示(详 SADS §5.4.3 + SADS_INPUT_DRAFT C11)

不做模型级 fallback / 跨实例故障转移 / 请求重试(主链路硬拒绝,避免雪崩链;
详 SADS §7.5 + [[project-v1-failure-handling]])。

详 SADS §4.2.1 + §6.1.1。
"""

from collections.abc import AsyncIterator
from typing import Any

INFERENCE_IDLE_TIMEOUT_S = 60


async def stream_inference(
    model_id: str,
    payload: dict[str, Any],
) -> AsyncIterator[bytes]:
    """调用推理服务,流式 yield token chunk。

    Args:
        model_id: `code-chat-v1` / `code-fim-v1` / `code-embedding-v1` / `code-rerank-v1` / `code-classify-v1`
        payload: 推理服务标准入参(经模型抽象层封装,详 shared/model_abstraction/)

    Yields:
        每个 chunk 的原始字节(透传到下游 gRPC 回灌通道)。

    Raises:
        InferenceTimeoutError: 60 秒 idle 超时。
        InferenceUnavailableError: 推理服务不可用。
    """
    raise NotImplementedError
    yield b""  # pragma: no cover
