"""推理协调服务入口(常驻 worker 进程)。

业务主链路 ④ ⑤ ⑥ ⑦ 节段:从 Redis Stream Consumer Group 消费请求,
调用推理服务获取流式 token,再通过 gRPC 直连回灌到接入网关。

无 HTTP server;直接以协程 worker 形式运行(支持多实例多活)。

详 SADS §4.2.1 + §6.1.1。
"""

import asyncio


async def main() -> None:
    """主入口:启动 Consumer Group 消费循环 + gRPC client 池。"""
    raise NotImplementedError


if __name__ == "__main__":
    asyncio.run(main())
