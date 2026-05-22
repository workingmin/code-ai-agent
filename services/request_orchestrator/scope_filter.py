"""请求编排服务 - 请求范围过滤模块。

职责:调用问题分类模型(`code-classify-v1`,Qwen2.5-0.5B-Instruct,CPU 部署)
判定请求是否属于编程范围,非编程请求短路返回固定文本,不进入主推理链路。

固定文案示例(SADS 阶段拍板,SRS §3.5 / SRS_INPUT_DRAFT §2.2 #3):
「本智能体仅服务编程相关问题,如需通用助手能力请使用 XXX」

误判样本被动收集:依据 SOFTWARE_SPEC.md §3.5 决策,
**仅通过服务端被动行为推断**(用户在拒答应答后短时间窗口内对同会话重新提问等行为信号),
排除任何客户端 UI 信号路径([[feedback-passive-server-side-signal-preference]])。

详 SADS §4.2.1 + §6.1.2 + [[project-request-scope-filter]]。
"""

from typing import Any


async def classify_request(messages: list[dict[str, Any]]) -> bool:
    """调用分类模型判定请求是否属于编程范围。

    Args:
        messages: OpenAI 协议 messages 数组。

    Returns:
        True = 编程请求(通过过滤);False = 非编程(短路返回)。

    分类失败兜底:返回 True(保守策略,避免误拒)。
    """
    raise NotImplementedError


def render_non_programming_response(request_id: str) -> dict[str, Any]:
    """组装非编程请求的固定文案应答(OpenAI 兼容格式)。"""
    raise NotImplementedError
