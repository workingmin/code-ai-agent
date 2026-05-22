"""横切关注点 + 共享工具(Shared)。

包含:
- proto/:gRPC 协议定义(backfeed.proto)
- schemas/:对外协议数据结构(OpenAI / Cohere 兼容)
- model_abstraction/:推理框架统一封装(Ollama / TEI)
- redis_streams/:Redis Streams 共享 client
- observability/:可观测性(metrics / logging)
- log_sanitizer.py:日志脱敏(横切关注点)

详 SADS §3.1 + §4.2.3。
"""
