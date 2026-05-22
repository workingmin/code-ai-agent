"""请求编排服务(Request Orchestrator)— 业务主链路 ② ③ 节段。

完全无状态(OpenAI 协议契约,详 SADS §2.4.1)。
职责:协议适配 / 鉴权后置 / 请求范围过滤 / RAG 装配 / 摘要降维 / 写 Redis pending。

详 SADS §4.2.1 请求编排服务模块清单。
"""
