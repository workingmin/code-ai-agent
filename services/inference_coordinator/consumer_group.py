"""推理协调服务 - Consumer Group 消费模块。

业务主链路 ④ 节段:从 Redis Stream Consumer Group 阻塞读取待处理请求。

关键设计:
- 多实例多活,Consumer Group 原生互斥分发,无须 Leader Election(详 SADS §2.4.3 无须组件清单)
- 处理成功后 XACK 确认
- 处理超时(默认 30 秒未 XACK)由其他实例通过 XCLAIM 接管 PEL 中超时消息

详 SADS §4.2.1 + §5.4.4 Redis 持久化与故障恢复 + SADS_INPUT_DRAFT B6。
"""

from collections.abc import AsyncIterator
from typing import Any

STREAM_KEY = "code-ai-agent:requests"
CONSUMER_GROUP = "code-ai-coordinator"
CLAIM_IDLE_MS = 30_000  # PEL 超时阈值(毫秒)


async def ensure_consumer_group() -> None:
    """启动时确保 Consumer Group 存在(`XGROUP CREATE ... MKSTREAM`)。"""
    raise NotImplementedError


async def consume(consumer_name: str) -> AsyncIterator[tuple[str, dict[str, Any]]]:
    """阻塞读取并 yield (stream_entry_id, payload) 元组。

    Args:
        consumer_name: 当前实例的 consumer 名(进程级唯一,可用 hostname + pid)。
    """
    raise NotImplementedError
    yield "", {}  # pragma: no cover


async def ack(stream_entry_id: str) -> None:
    """XACK 确认 entry 处理完成。"""
    raise NotImplementedError


async def claim_stale(consumer_name: str) -> AsyncIterator[tuple[str, dict[str, Any]]]:
    """XCLAIM 接管 PEL 中超时未 XACK 的消息(其他实例故障兜底)。

    超过 CLAIM_IDLE_MS 毫秒未 ACK 的消息会被本实例认领。
    """
    raise NotImplementedError
    yield "", {}  # pragma: no cover
