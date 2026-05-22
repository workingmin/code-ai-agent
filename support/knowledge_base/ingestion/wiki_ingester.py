"""知识库摄入 - Wiki 治理类知识源。

摄入策略(详 [[project-rag-ingestion-strategy]]):
- 首次冷启动:DB 旁路全量(SQL 直读 Wiki 后端库,跳过 REST 限流)
- 周期增量:REST API 拉取上次同步点后的变更
- 授权制:数据所有者自助授权制,平台不做 visibility 分类判断

治理类知识源 5 类(详 PIR § Wiki 范围划定):
研发规范 / API 文档 / 架构决策记录 / 故障复盘 / 项目专项文档。

详 SADS §4.2.2。
"""

from typing import Any


async def full_ingest_from_db() -> int:
    """冷启动全量摄入:DB 旁路直读。

    Returns:
        本次摄入的 chunk 数量。
    """
    raise NotImplementedError


async def incremental_ingest(since_checkpoint: str | None) -> tuple[int, str]:
    """周期增量摄入:REST API 拉取变更。

    Args:
        since_checkpoint: 上次成功点(更新时间游标或 revision id)。

    Returns:
        (本次摄入 chunk 数, 新的 checkpoint)。
    """
    raise NotImplementedError


def normalize_doc(raw: dict[str, Any]) -> dict[str, Any]:
    """统一 wiki 原始文档为内部 ingestion 格式(供 chunker)。"""
    raise NotImplementedError
