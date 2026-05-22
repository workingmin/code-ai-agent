"""请求编排服务 - 协议适配模块。

职责:
- OpenAI 协议入参解析(messages / tools / stream / max_tokens 等字段)
- 出参组装(对齐 OpenAI 兼容 chunk 格式)
- 协议字段透传 + 不识别字段忽略(向后兼容策略,详 SADS §6.3 #6)

详 SADS §4.2.1 + §6.3 接口设计前置约束。
"""

from typing import Any


def parse_chat_request(payload: dict[str, Any]) -> dict[str, Any]:
    """解析 /v1/chat/completions 请求,返回内部标准化结构。

    包含 messages / model / stream / tools / max_tokens 等字段。
    """
    raise NotImplementedError


def parse_completions_request(payload: dict[str, Any]) -> dict[str, Any]:
    """解析 /v1/completions 请求(FIM 格式或 legacy 文本补全)。"""
    raise NotImplementedError


def assemble_chunk(token: str, request_id: str) -> dict[str, Any]:
    """组装 OpenAI 兼容 chunk(stream 模式单条 delta)。"""
    raise NotImplementedError


def assemble_done_marker() -> str:
    """组装流式结束标记 `data: [DONE]`。"""
    return "data: [DONE]\n\n"
