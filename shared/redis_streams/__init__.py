"""Redis Streams 共享 client。

复用方:
- request_orchestrator.redis_writer(生产者:XADD)
- inference_coordinator.consumer_group(消费者:XREADGROUP/XACK/XCLAIM)
- inference_coordinator.admission_control(查询者:XPENDING)

封装连接池 + 重试 + 序列化,屏蔽 redis-py 原生差异。

详 SADS §3.1 + §4.2.3 + §5.4.4。
"""
