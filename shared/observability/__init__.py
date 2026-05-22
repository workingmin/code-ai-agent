"""可观测性横切关注点(Observability)。

V1.0 范围(详 SADS §5.4 + §7.4):
- metrics.py:Prometheus 指标(QPS / 延迟 / in-flight / 推理失败率)
- logging.py:结构化日志(structlog,JSON 输出,统一字段)
- tracing 暂不引入(V2.0 接 OpenTelemetry,详 SADS §5.5.2)

日志脱敏由 shared/log_sanitizer.py 统一拦截。
"""
