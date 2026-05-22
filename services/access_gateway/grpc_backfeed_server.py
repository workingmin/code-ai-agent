"""接入网关 - gRPC 回灌 server 端模块。

职责:
- 接收推理协调服务发起的 gRPC bidirectional stream(⑦ 节段)
- 按 `request_id` 关联到 SSE fd 映射表(详 sse_egress.SSEFdRegistry)
- 将流式 token chunk 转发到对应客户端 SSE 长连接

部署形态:与 FastAPI HTTP server 同进程启动,监听独立端口(gRPC 端口);
`gateway_id = <ip>:<gRPC 端口>` 字符串编码由本进程上报到请求(②  节段透传),
推理协调服务直接 dial 此地址,无须服务发现(详 SADS §2.4 无须组件清单)。

详 SADS §6.1 业务主链路 ⑦ 节段 + SADS_MAINPATH_INTERACTION_DRAFT §B⑦。
"""

# gRPC 服务定义详 shared/proto/backfeed.proto
# 生成代码命令:python -m grpc_tools.protoc -I shared/proto --python_out=shared/proto --grpc_python_out=shared/proto shared/proto/backfeed.proto


async def serve(port: int) -> None:
    """启动 gRPC server,监听指定端口。

    Args:
        port: gRPC 端口(同时作为 gateway_id 的端口部分)。
    """
    raise NotImplementedError


def get_gateway_id(host: str, port: int) -> str:
    """生成 gateway_id 字符串(`<ip>:<gRPC 端口>`)。

    透传到下游请求编排服务,最终落到 Redis Stream entry,
    供推理协调服务回灌时直接 gRPC dial。
    """
    return f"{host}:{port}"
