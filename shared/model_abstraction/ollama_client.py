"""推理框架抽象 - Ollama HTTP client。

封装 Ollama 原生 API,对上层暴露统一接口:
- /api/chat → chat_stream / chat_blocking
- /api/generate → generate_stream(FIM 走此端点带 `suffix`)
- /api/embed → embed(V1.0 嵌入主走 TEI,Ollama 端点保留兼容位)
- /api/show → list_loaded_models(健康检查用)

详 SADS §3.1 + §3.2。
"""

from collections.abc import AsyncIterator
from typing import Any

OLLAMA_DEFAULT_BASE_URL = "http://localhost:11434"


class OllamaClient:
    """Ollama HTTP client(httpx.AsyncClient 包装)。"""

    def __init__(self, base_url: str = OLLAMA_DEFAULT_BASE_URL, timeout_s: float = 60.0) -> None:
        self.base_url = base_url
        self.timeout_s = timeout_s

    async def chat_stream(
        self,
        model: str,
        messages: list[dict[str, str]],
        options: dict[str, Any] | None = None,
    ) -> AsyncIterator[bytes]:
        """流式调用 /api/chat,yield 原始字节 chunk。"""
        raise NotImplementedError
        yield b""  # pragma: no cover

    async def generate_stream(
        self,
        model: str,
        prompt: str,
        suffix: str | None = None,
        options: dict[str, Any] | None = None,
    ) -> AsyncIterator[bytes]:
        """流式调用 /api/generate(FIM 时带 `suffix`)。"""
        raise NotImplementedError
        yield b""  # pragma: no cover

    async def list_loaded_models(self) -> list[str]:
        """列出 Ollama 当前已加载的模型 id(用于热加载校验)。"""
        raise NotImplementedError
