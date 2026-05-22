"""知识库摄入 - Git 仓库代码源(公司内部)。

摄入策略(详 [[project-rag-ingestion-strategy]] + [[project-code-ingestion-strategy]]):
- 代码主体:Git CLI clone / pull(浅克隆 + 增量 fetch)
- 元数据(分支/release/PR):Git 平台 REST API
- 信任档位:internal_release(已发布主干)/ 其他 internal
- 授权制:数据所有者自助授权制(仓库白名单)

详 SADS §4.2.2。
"""

from typing import Any


async def clone_or_update(repo_url: str, local_path: str) -> str:
    """clone(首次)或 fetch+reset(增量)指定仓库。

    Returns:
        当前 HEAD commit sha。
    """
    raise NotImplementedError


async def list_release_branches(repo_url: str) -> list[str]:
    """通过 Git 平台 API 列出仓库的 release 分支(用于打 `internal_release` 信任档位)。"""
    raise NotImplementedError


async def ingest_repo(
    repo_url: str,
    is_release: bool,
) -> int:
    """摄入单个仓库的代码 chunk(经 chunker 切片后写入 Milvus)。

    Args:
        repo_url: Git 仓库 URL。
        is_release: 是否为已发布主干(True 时打 `internal_release` 档位)。

    Returns:
        本次摄入的 chunk 数。
    """
    raise NotImplementedError


def trust_tier_for(is_release: bool) -> str:
    """返回信任档位标签(写入 chunk metadata)。"""
    return "internal_release" if is_release else "internal"
