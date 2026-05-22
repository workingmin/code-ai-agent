"""接入网关(Access Gateway)— 业务主链路 ① ⑦ ⑧ 节段。

部署形态:nginx(stable)前置 + Python FastAPI 应用层。
双角色:SSE 出口端 + gRPC 回灌 server 端。

详 SADS §4.2.1 接入网关模块清单。
"""
