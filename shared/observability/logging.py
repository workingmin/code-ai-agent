"""结构化日志配置(structlog,JSON 输出)。

统一日志字段(详 SADS §5.4.1 操作日志 C10):
- ts:ISO 8601 时间戳
- level:DEBUG/INFO/WARN/ERROR
- service:access_gateway / request_orchestrator / inference_coordinator / ingestion
- request_id:关联 SSE fd 的请求 ID(主链路全程透传)
- event:事件名(snake_case)
- ...:业务字段

日志输出脱敏由 [shared/log_sanitizer.py](../log_sanitizer.py) 统一拦截
(避免 prompt 中的 token / secret 落盘)。
"""

import logging

import structlog


def configure_logging(service_name: str, level: str = "INFO") -> None:
    """全局初始化 structlog(应用启动时调用一次)。"""
    raise NotImplementedError


def get_logger(name: str | None = None) -> structlog.stdlib.BoundLogger:
    """获取 bound logger(自动注入 service / request_id 上下文)。"""
    raise NotImplementedError


def bind_request_context(request_id: str) -> None:
    """绑定本请求上下文(由 access_gateway 在入口处调用,后续日志自动带 request_id)。"""
    raise NotImplementedError


LOG_LEVEL_MAP = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARN": logging.WARNING,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
}
