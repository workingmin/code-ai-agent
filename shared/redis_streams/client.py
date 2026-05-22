"""Redis Streams 客户端封装。

V1.0 单节点 Redis,AOF everysec(详 SADS §5.4.4 持久化与故障恢复)。
V2.0 切 Redis Cluster 时本模块统一改造,上层无须改动(详 SADS §5.5.2)。
"""

from typing import Any

import redis.asyncio as redis


def make_redis(url: str) -> redis.Redis:
    """构造单例化的 redis.asyncio.Redis 连接池。"""
    raise NotImplementedError


async def xadd(
    client: redis.Redis,
    stream_key: str,
    payload: dict[str, Any],
    maxlen: int | None = None,
) -> str:
    """XADD 写入 stream(可选 MAXLEN 近似裁剪)。"""
    raise NotImplementedError


async def xreadgroup(
    client: redis.Redis,
    group: str,
    consumer: str,
    stream_key: str,
    count: int,
    block_ms: int,
) -> list[tuple[str, dict[str, Any]]]:
    """XREADGROUP 阻塞读取(单 stream)。"""
    raise NotImplementedError


async def xack(client: redis.Redis, stream_key: str, group: str, entry_id: str) -> None:
    """XACK 确认。"""
    raise NotImplementedError


async def xpending_count(client: redis.Redis, stream_key: str, group: str) -> int:
    """XPENDING 返回当前未 ACK 消息数(全局 in-flight)。"""
    raise NotImplementedError


async def xclaim_idle(
    client: redis.Redis,
    stream_key: str,
    group: str,
    consumer: str,
    min_idle_ms: int,
    count: int,
) -> list[tuple[str, dict[str, Any]]]:
    """XCLAIM 接管超过 min_idle_ms 未 ACK 的 PEL 消息。"""
    raise NotImplementedError
