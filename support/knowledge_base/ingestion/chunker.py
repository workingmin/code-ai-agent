"""知识库摄入 - 切片器(Chunker)。

切片策略:
- 代码:tree-sitter AST 切片(按函数/类边界,不破坏语法块)
- Markdown:按标题层级 + 段落切片
- 其他文本:固定窗口 + 重叠滑动

输出 chunk schema:
{
    "text": str,              # chunk 文本内容
    "metadata": {
        "source": str,        # "wiki" / "git_internal" / "public_oss"
        "trust_tier": str,    # "internal_release" / "internal" / "public_oss" / "wiki"
        "repo": str | None,
        "path": str | None,
        "lang": str | None,
        ...
    }
}

详 SADS §3.2 + §4.2.2。
"""

from typing import Any


def chunk_code(
    source_code: str,
    language: str,
    metadata: dict[str, Any],
) -> list[dict[str, Any]]:
    """用 tree-sitter 按 AST 切片代码。"""
    raise NotImplementedError


def chunk_markdown(text: str, metadata: dict[str, Any]) -> list[dict[str, Any]]:
    """按标题层级 + 段落切片 Markdown。"""
    raise NotImplementedError


def chunk_plain_text(
    text: str,
    metadata: dict[str, Any],
    window_size: int = 512,
    overlap: int = 64,
) -> list[dict[str, Any]]:
    """固定窗口滑动切片纯文本。"""
    raise NotImplementedError
