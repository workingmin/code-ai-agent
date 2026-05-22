"""接入网关 - SSE 出口端模块。

职责:
- 持有客户端 SSE 长连接 fd
- 本地记录 `request_id ↔ SSE fd` 映射(进程级状态,业务无状态)
- 15 秒主动发送 `: keepalive\\n\\n` 注释心跳(详 SADS §5.4.3 / SADS_INPUT_DRAFT C11)
- 接收 gRPC 回灌的 token chunk 后 flush 到对应 SSE fd

详 SADS §4.2.1 + §6.1 业务主链路 ① ⑧ 节段。
"""

from collections.abc import AsyncIterator
from typing import Any


class SSEFdRegistry:
    """`request_id ↔ SSE fd` 映射表(进程级本地状态)。

    OpenAI 协议契约下应用层完全无状态;此处仅是进程内 SSE 连接 fd 管理,
    不构成业务状态(进程重启 = 该网关实例上所有 SSE 连接断开,客户端重连)。
    """

    def register(self, request_id: str, fd: Any) -> None:
        """注册 SSE fd。"""
        raise NotImplementedError

    def get(self, request_id: str) -> Any | None:
        """按 request_id 取 SSE fd;不存在返回 None(可能客户端已断开)。"""
        raise NotImplementedError

    def unregister(self, request_id: str) -> None:
        """注销(请求完成或客户端断开)。"""
        raise NotImplementedError


async def sse_stream(request_id: str) -> AsyncIterator[bytes]:
    """SSE 流式响应生成器。

    - 每 15 秒注入 `: keepalive\\n\\n` 心跳
    - 接收 gRPC 回灌的 token chunk 后 yield 给客户端
    - 收到 `data: [DONE]` 后结束
    """
    raise NotImplementedError
    yield b""  # pragma: no cover - 让 type checker 识别为 generator
