"""推理协调服务(Inference Coordinator)— 业务主链路 ④ ⑤ ⑥ ⑦ 节段。

完全无状态多活(Consumer Group 互斥分发 + PEL 故障恢复,详 SADS §2.4.1)。
职责:Consumer Group 消费 / XPENDING 准入控制 / 推理调用与流式透传 / gRPC 回灌 client。

详 SADS §4.2.1 推理协调服务模块清单。
"""
