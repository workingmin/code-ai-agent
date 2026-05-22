"""Prometheus 指标定义(全局单例)。

指标命名约定:`code_ai_<subsystem>_<metric>`(详 SADS §7.4)。
告警分级 P1/P2/P3 由 Prometheus rules 定义(详 SADS §5.5.x)。
"""

from prometheus_client import Counter, Gauge, Histogram

# ===== 业务主链路指标 =====

request_total = Counter(
    "code_ai_gateway_request_total",
    "网关接收的请求总数",
    labelnames=("endpoint", "model", "status"),
)

inference_latency_seconds = Histogram(
    "code_ai_inference_latency_seconds",
    "推理端到端延迟(派单 → 首 token)",
    labelnames=("model",),
    buckets=(0.1, 0.3, 0.5, 1, 2, 5, 10, 30, 60),
)

in_flight_gauge = Gauge(
    "code_ai_coordinator_in_flight",
    "推理协调服务当前 in-flight 请求数(XPENDING)",
)

inference_failure_total = Counter(
    "code_ai_inference_failure_total",
    "推理失败计数(超时 / 5xx / 连接失败)",
    labelnames=("model", "reason"),
)

# ===== 知识库指标 =====

rag_recall_latency_seconds = Histogram(
    "code_ai_rag_recall_latency_seconds",
    "知识库召回 + 重排端到端延迟",
)

rag_fallback_total = Counter(
    "code_ai_rag_fallback_total",
    "知识库软降级次数(空召回)",
    labelnames=("stage",),
)
