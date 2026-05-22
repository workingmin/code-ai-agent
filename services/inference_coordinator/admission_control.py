"""推理协调服务 - 准入控制模块。

业务主链路 ④ 节段补充:用 XPENDING 作 in-flight 计数权威信源,
超阈值(每 GPU 节点 ~10 并发,详 SADS §1.3.3 + §8.2 R1)时暂停消费。

为什么用 XPENDING 而非本地计数器:
- 多实例多活下,本地计数器无法反映全局 in-flight 状态
- XPENDING 是 Redis Streams 原生 PEL(Pending Entry List)的查询命令,
  返回所有未 XACK 的消息数,跨实例视图天然全局一致
- 无须 Leader Election / 分布式锁(详 SADS §2.4.3 无须组件清单)

详 SADS §4.2.1 + §6.1.1 + SADS_INPUT_DRAFT B6。
"""

from .consumer_group import CONSUMER_GROUP, STREAM_KEY

# V1.0 单 GPU 节点并发上限,每卡 ~10;2 卡共 ~20(详 SRS §2.1)
PER_NODE_CONCURRENCY = 10
GPU_NODE_COUNT = 2
MAX_IN_FLIGHT = PER_NODE_CONCURRENCY * GPU_NODE_COUNT


async def current_in_flight() -> int:
    """XPENDING 查询当前 in-flight 计数(全局视图)。"""
    raise NotImplementedError


async def should_pause_consume() -> bool:
    """判定当前是否应该暂停消费(满载保护)。"""
    return await current_in_flight() >= MAX_IN_FLIGHT
