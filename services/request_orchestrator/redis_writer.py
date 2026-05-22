"""请求编排服务 - Redis pending 写入模块。

业务主链路 ③ 节段:XADD 写业务请求体到 Redis Stream,等待推理协调服务消费。

Stream entry 字段:
- `request_id`: UUID v4
- `gateway_id`: `<ip>:<gRPC 端口>`(供回灌时直 dial 接入网关)
- `model_id`: `code-chat-v1` / `code-fim-v1` / `code-embedding-v1` / `code-rerank-v1`
- `payload`: OpenAI 协议请求体(经过 RAG 装配 / 摘要降维)
- `enqueued_at`: 入队时间戳

XADD 成功后编排服务即返回 200,协调服务异步消费。

详 SADS §4.2.1 + §6.1.1 + SADS_INPUT_DRAFT B6。
"""

from typing import Any

STREAM_KEY = "code-ai-agent:requests"
STREAM_MAXLEN = 10_000  # approximate trim,详 SADS §8.2 R3 规避手段


async def xadd_pending(
    request_id: str,
    gateway_id: str,
    model_id: str,
    payload: dict[str, Any],
) -> str:
    """XADD 写业务请求体到 Stream。

    Returns:
        Stream entry id(`<ms>-<seq>` 格式)。
    """
    raise NotImplementedError
