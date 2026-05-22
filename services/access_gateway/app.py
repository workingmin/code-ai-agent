"""接入网关 FastAPI 应用入口。

业务主链路 ① ⑧ 节段:OpenAI 兼容 HTTP + SSE 服务端。
同进程启动 gRPC server(⑦ 节段回灌通道,详 grpc_backfeed_server.py)。

详 SADS §6.1 业务主链路 8 节段同异步策略。
"""

from fastapi import FastAPI

app = FastAPI(
    title="code-ai-agent · Access Gateway",
    version="1.0.0",
    description="OpenAI 兼容 HTTP + SSE 接入网关",
)


@app.on_event("startup")
async def on_startup() -> None:
    """启动时:加载配置 / 初始化 gRPC server / 建立 SSE fd 映射表。"""
    raise NotImplementedError


@app.on_event("shutdown")
async def on_shutdown() -> None:
    """关闭时:优雅关闭 SSE 长连接 + gRPC server。"""
    raise NotImplementedError


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    """K8s/Docker 健康检查。"""
    return {"status": "ok"}
