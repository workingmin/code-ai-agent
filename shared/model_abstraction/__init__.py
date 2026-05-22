"""推理框架抽象层(Model Abstraction)。

统一封装下游推理框架,屏蔽 Ollama / TEI 协议差异,
对应用层暴露稳定接口(详 [[feedback-architecture-extensibility-balance]] + SADS §3.1)。

- ollama_client.py:Ollama HTTP API client(主推理 / FIM / 重排 / 分类)
- tei_client.py:TEI HTTP API client(嵌入)

V1.x 内换基线不改 model id,V2.0 大版本演进才升 `v2`(详 [[project-v1-model-deployment-baremetal]] + SADS §5.5.2)。
"""
