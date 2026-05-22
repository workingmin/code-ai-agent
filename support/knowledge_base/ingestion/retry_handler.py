"""知识库摄入 - 失败重试 + 续摄入。

V1.0 容错策略(详 [[project-v1-failure-handling]] + SADS §5.4.1):
- 摄入失败(单仓 / 单文件)记录到失败队列,下次任务重试
- 上次成功点持久化到 Redis,故障重启后从该点续摄入
- 摄入失败不影响在线 RAG 检索(检索软降级到空召回即可)

不做内嵌指数退避循环(把控制权交给 cron 调度器)。
"""

CHECKPOINT_KEY_PREFIX = "code-ai-agent:ingestion:checkpoint:"
FAILED_QUEUE_KEY = "code-ai-agent:ingestion:failed"


async def save_checkpoint(source: str, checkpoint: str) -> None:
    """持久化指定源的上次成功点。"""
    raise NotImplementedError


async def load_checkpoint(source: str) -> str | None:
    """加载指定源的上次成功点(首次返回 None 触发全量)。"""
    raise NotImplementedError


async def enqueue_failed(source: str, item_id: str, error: str) -> None:
    """记录失败条目供下次重试。"""
    raise NotImplementedError


async def drain_failed(source: str) -> list[tuple[str, str]]:
    """取出指定源的失败队列(供重试任务消费)。"""
    raise NotImplementedError
