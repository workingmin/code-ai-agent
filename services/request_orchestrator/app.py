"""请求编排服务 FastAPI 应用入口。

业务主链路 ② ③ 节段:接收接入网关转发的 OpenAI 协议请求,
经过滤 / RAG 装配 / 降维处理后 XADD 到 Redis Stream。

完全无状态;OpenAI 协议每次请求自包含 messages 数组。

详 SADS §4.2.1 + §6.1.2。
"""

from fastapi import FastAPI

app = FastAPI(
    title="code-ai-agent · Request Orchestrator",
    version="1.0.0",
    description="OpenAI 协议适配 / 过滤 / RAG 装配 / 摘要降维",
)


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    """K8s/Docker 健康检查。"""
    return {"status": "ok"}


@app.post("/orchestrate/chat")
async def orchestrate_chat() -> dict[str, str]:
    """编排入口(由接入网关 ② 节段转发调用)。

    流程:
    1. 协议适配解析
    2. 请求范围过滤(非编程请求短路返回)
    3. 长输入触发摘要降维(兜底补救)
    4. RAG 检索 + 信任分层加权装配上下文
    5. XADD 写入 Redis Stream pending,等待协调服务消费
    """
    raise NotImplementedError
