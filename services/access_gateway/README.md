# 接入网关(Access Gateway)

业务主链路 ① ⑦ ⑧ 节段载体。

## 部署形态

- **nginx 前置**(配置在 [deploy/nginx/nginx.conf](../../deploy/nginx/nginx.conf)):TLS 终止 + 按 token 维度 60 次/分钟限速 + TTL 5 分钟黑名单 + burst=20
- **Python 应用层**(本目录):OpenAI 协议路由 / token 鉴权 / SSE 出口端 / gRPC 回灌 server

## 模块清单

| 模块 | 文件 | 职责 |
| ---- | ---- | ---- |
| OpenAI 协议路由 | [openai_router.py](openai_router.py) | 5 类 endpoint 路由 + FIM 提示格式识别 |
| token 鉴权 | [token_auth.py](token_auth.py) | 应用层 Bearer token 校验 |
| SSE 出口端 | [sse_egress.py](sse_egress.py) | 持有客户端 SSE 长连接 fd + `request_id ↔ SSE fd` 映射 + 15s `: keepalive` 心跳 |
| gRPC 回灌 server | [grpc_backfeed_server.py](grpc_backfeed_server.py) | 接收推理协调服务流式回灌 token 并按 `request_id` 路由到 SSE fd flush |

## 启动

```bash
uvicorn services.access_gateway.app:app --host 0.0.0.0 --port 8000
```

详 SADS §4.2.1 + §5.1 + §5.5.5。
