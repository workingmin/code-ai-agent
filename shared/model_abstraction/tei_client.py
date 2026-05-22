"""推理框架抽象 - TEI(text-embeddings-inference)HTTP client。

封装 HuggingFace TEI API:
- POST /embed     → 批量编码 vector
- POST /rerank    → cross-encoder 打分(V1.0 重排走 Ollama,本端点保留兼容位)
- GET  /health    → 健康检查

详 SADS §3.2 + services/inference_cluster/tei/code-embedding-v1.env。
"""

TEI_DEFAULT_BASE_URL = "http://localhost:8080"


class TEIClient:
    """TEI HTTP client(httpx.AsyncClient 包装)。"""

    def __init__(self, base_url: str = TEI_DEFAULT_BASE_URL, timeout_s: float = 10.0) -> None:
        self.base_url = base_url
        self.timeout_s = timeout_s

    async def embed(self, inputs: list[str]) -> list[list[float]]:
        """批量编码文本为 dense vector。

        Args:
            inputs: 待编码文本批(单批不超过 TEI 配置的 MAX_CLIENT_BATCH_SIZE)。

        Returns:
            与 inputs 一一对应的 vector 列表。
        """
        raise NotImplementedError

    async def health(self) -> bool:
        """健康检查。"""
        raise NotImplementedError
