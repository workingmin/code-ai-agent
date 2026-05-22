"""联网搜索代理 - SearxNG 元搜索 client(兜底)。

SearxNG 自托管(详 docker-compose.yml services.searxng),
作为 vertical_search 失败时的兜底通道。

详 SADS §4.2.2 + [[project-search-subsystem-self-built]]。
"""

from typing import Any

SEARXNG_BASE_URL = "http://searxng:8080"
SEARXNG_TIMEOUT_S = 5


async def search(query: str, top_k: int = 5) -> list[dict[str, Any]]:
    """通过 SearxNG JSON API 执行搜索。

    Args:
        query: 检索关键词。
        top_k: 返回结果数。

    Returns:
        与 vertical_search.search 同 schema。
        失败时返回 `[]`(软降级,详 [[project-v1-failure-handling]])。
    """
    raise NotImplementedError
