"""日志脱敏横切关注点。

V1.0 脱敏规则(详 SADS §7.2 安全设计):
- Bearer token / API key 替换为 `<REDACTED>`
- 邮箱保留域名,本地部分掩码(`a***@example.com`)
- 手机号中间 4 位掩码
- prompt 文本默认完整保留(便于调试),但显式标注的敏感字段强制脱敏

约定:所有产生日志的模块统一通过 [shared/observability/logging.py](observability/logging.py)
的 logger,本模块作为 structlog processor 嵌入日志管线。
"""

import re

BEARER_PATTERN = re.compile(r"(Bearer\s+)[A-Za-z0-9._\-]+", re.IGNORECASE)
EMAIL_PATTERN = re.compile(r"([A-Za-z0-9])[A-Za-z0-9._%+\-]*(@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})")
PHONE_CN_PATTERN = re.compile(r"(\d{3})\d{4}(\d{4})")

REDACTED = "<REDACTED>"


def sanitize_text(text: str) -> str:
    """对单条字符串施加脱敏规则。"""
    raise NotImplementedError


def sanitize_processor(_logger, _method, event_dict):  # noqa: ANN001 - structlog signature
    """structlog processor:对 event_dict 中的字符串字段批量脱敏。

    挂入 logging.configure_logging 的 processor chain 末端。
    """
    raise NotImplementedError
