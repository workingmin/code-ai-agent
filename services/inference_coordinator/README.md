# 推理协调服务(Inference Coordinator)

业务主链路 ④ ⑤ ⑥ ⑦ 节段载体。

## 部署形态

Python + redis-py + httpx + grpcio;**完全无状态多活**(Consumer Group 互斥分发 + PEL 故障恢复)。

## 模块清单

| 模块 | 文件 | 职责 |
| ---- | ---- | ---- |
| Consumer Group 消费 | [consumer_group.py](consumer_group.py) | XREADGROUP 阻塞读 + XACK 确认 + XCLAIM 接管 PEL 超时未完成消息 |
| 准入控制 | [admission_control.py](admission_control.py) | XPENDING 作 in-flight 计数权威信源;超阈值(每 GPU 节点 ~10 并发)暂停消费 |
| 推理调用与流式透传 | [inference_streamer.py](inference_streamer.py) | httpx.AsyncClient stream=true 调用 + chunk 透传 |
| gRPC 回灌 client | [grpc_backfeed_client.py](grpc_backfeed_client.py) | 按 gateway_id 直 dial 接入网关 gRPC server |

## 启动

```bash
python -m services.inference_coordinator.app
```

(本服务为常驻 worker 进程,不是 HTTP server,无须 uvicorn)

详 SADS §4.2.1 + §6.1.1 业务主链路 8 节段同异步策略。
