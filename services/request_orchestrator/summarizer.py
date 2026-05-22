"""请求编排服务 - 自动摘要降维模块(兜底补救)。

职责:检测输入 token 超过主推理模型上下文窗口阈值(默认 32k)时触发;
采用最简方案:截断保留头尾 + 重要 chunk(RAG 装配的 system prompt 部分)优先。

触发语义:**兜底补救**(非常态优化,详 [[feedback-trigger-condition-before-implementation]])。
降级**对用户静默**(详 [[project-ux-error-vs-degradation]] / SRS §3.6)。

详 SADS §4.2.1 + SADS_INPUT_DRAFT C2。
"""

from typing import Any

CONTEXT_WINDOW_THRESHOLD = 32_000


def estimate_token_count(messages: list[dict[str, Any]]) -> int:
    """估算 messages 数组的总 token 数。

    V1.0 简单估算:按字符数 / 平均 token 长度;V1.x 可换 tiktoken / Qwen tokenizer。
    """
    raise NotImplementedError


def should_summarize(messages: list[dict[str, Any]]) -> bool:
    """判定是否需要触发摘要降维。"""
    return estimate_token_count(messages) > CONTEXT_WINDOW_THRESHOLD


def summarize(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """执行摘要降维,返回压缩后的 messages 数组。

    最简方案:
    - 保留 system 消息全文(RAG 装配上下文优先)
    - 保留最近 N 条 user/assistant 消息
    - 中间消息按段落级摘要或丢弃
    """
    raise NotImplementedError
