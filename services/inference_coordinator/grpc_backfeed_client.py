"""推理协调服务 - gRPC 回灌 client 模块。

业务主链路 ⑦ 节段:按 `gateway_id`(`<ip>:<gRPC 端口>` 字符串编码)
直接 gRPC dial 接入网关 gRPC server,无须服务发现(详 SADS §2.4.3 无须组件清单)。

gRPC bidirectional stream 关联 `request_id`,确保 token chunk 路由到对应 SSE fd。

详 SADS §4.2.1 + §6.1.1 业务主链路 ⑦ 节段。
"""

from collections.abc import AsyncIterator


# gRPC 服务定义详 shared/proto/backfeed.proto


class BackfeedClientPool:
    """gRPC channel 复用池(按 gateway_id 缓存 channel,避免每请求重建)。"""

    def get_channel(self, gateway_id: str):  # noqa: ANN201 - grpc.aio.Channel
        """获取或创建针对 gateway_id 的 gRPC channel。"""
        raise NotImplementedError

    async def close_all(self) -> None:
        """关闭全部 channel(进程退出时调用)。"""
        raise NotImplementedError


async def backfeed_tokens(
    gateway_id: str,
    request_id: str,
    chunks: AsyncIterator[bytes],
) -> None:
    """按 gateway_id 直 dial,通过 bidirectional stream 回灌 token chunk。

    Args:
        gateway_id: 接入网关地址(`<ip>:<gRPC 端口>` 字符串)。
        request_id: 关联 SSE fd 的请求 ID。
        chunks: 流式 token chunk 异步迭代器(来自 inference_streamer.stream_inference)。
    """
    raise NotImplementedError
