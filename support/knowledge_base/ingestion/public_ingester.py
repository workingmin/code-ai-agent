"""知识库摄入 - 外部公开开源代码源。

摄入策略(详 [[project-code-ingestion-strategy]]):
- V1.0 全摄入(白名单仓库,无价值过滤)
- 信任档位固定 `public_oss`(rerank 加权 +0.05)
- V2.0 将引入代码价值分层智能体取代静态打标

来源:GitHub / Gitee 公开仓库(白名单,在 config/public_repos.yaml 维护)。

详 SADS §4.2.2。
"""


async def ingest_public_repo(repo_url: str) -> int:
    """克隆并摄入单个公开开源仓库。

    Returns:
        本次摄入的 chunk 数。
    """
    raise NotImplementedError


def trust_tier_for_public() -> str:
    """公开开源代码统一信任档位。"""
    return "public_oss"
