"""接入网关 - OpenAI 协议路由模块。

职责:
- `/v1/chat/completions` / `/v1/completions` / `/v1/embeddings` / `/v1/rerank` / `/v1/models` 5 类 endpoint 路由
- 识别 FIM 提示格式(`<|fim_prefix|>` / `<|fim_middle|>` / `<|fim_suffix|>`)路由到 FIM 模型管道
- 转发到下游请求编排服务(② 节段)

详 SADS §4.2.1 + §6.3 接口设计前置约束 + SRS §5.1。
"""

from typing import Any


def route_chat_completions(payload: dict[str, Any]) -> dict[str, Any]:
    """路由 /v1/chat/completions 请求。

    大场景对话 / Agent 任务执行入口;支持 stream=true + tools(function calling)。
    """
    raise NotImplementedError


def route_completions(payload: dict[str, Any]) -> dict[str, Any]:
    """路由 /v1/completions 请求。

    识别 FIM 提示格式后路由到 FIM 专用小模型管道(`code-fim-v1`)。
    详 SRS §3.2 FIM 补全实现说明。
    """
    raise NotImplementedError


def route_embeddings(payload: dict[str, Any]) -> dict[str, Any]:
    """路由 /v1/embeddings 请求。"""
    raise NotImplementedError


def route_rerank(payload: dict[str, Any]) -> dict[str, Any]:
    """路由 /v1/rerank 请求(Cohere 兼容协议)。"""
    raise NotImplementedError


def list_models() -> dict[str, Any]:
    """返回 /v1/models 列表(5 个对外 model id;分类模型不对外暴露)。

    详 SADS §5.5.2 model id 命名规则。
    """
    raise NotImplementedError


def is_fim_prompt(payload: dict[str, Any]) -> bool:
    """检测 payload 是否含 FIM 提示格式。"""
    raise NotImplementedError
