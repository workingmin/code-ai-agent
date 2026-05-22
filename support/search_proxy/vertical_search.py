"""联网搜索代理 - 自建垂直搜索模块。

热路径(在线):
对预定义白名单技术站点(GitHub / StackOverflow / 官方文档站等)做定向查询,
HTML 抓取 + 正文抽取,返回结构化片段。

冷路径(离线):
白名单站点地址列表周期性更新(避免站点改版失效)。

V1.0 不依赖商用搜索 API,详 [[project-search-subsystem-self-built]] + SADS §4.2.2。

失败语义:软降级,失败返回空列表交由 searxng_client 兜底。
"""

from typing import Any


async def search(query: str, top_k: int = 5) -> list[dict[str, Any]]:
    """对白名单站点做并行垂直搜索。

    Args:
        query: 检索关键词。
        top_k: 返回结果数。

    Returns:
        每个结果含 `url` / `title` / `snippet` / `source_domain` 字段。
        失败时返回 `[]`。
    """
    raise NotImplementedError


def load_site_whitelist() -> list[dict[str, Any]]:
    """加载当前白名单站点列表(由冷路径更新任务维护)。"""
    raise NotImplementedError
