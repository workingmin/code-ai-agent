"""OpenAI 兼容协议数据结构(Pydantic models)。

V1.0 对外暴露端点(详 SADS §6.2):
- POST /v1/chat/completions          → ChatCompletionRequest / ChatCompletionChunk
- POST /v1/completions               → CompletionRequest(含 FIM `suffix` 扩展字段)
- POST /v1/embeddings                → EmbeddingsRequest / EmbeddingsResponse
- GET  /v1/models                    → ModelListResponse

服务端默认无状态:每次请求自包含完整 `messages` 数组(详 [[feedback-openai-protocol-stateless-default]])。
"""

from typing import Literal

from pydantic import BaseModel, Field


# ===== /v1/chat/completions =====


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant", "tool"]
    content: str
    name: str | None = None


class ChatCompletionRequest(BaseModel):
    model: str  # `code-chat-v1`
    messages: list[ChatMessage]
    stream: bool = True
    temperature: float | None = None
    top_p: float | None = None
    max_tokens: int | None = None
    stop: list[str] | str | None = None
    # 服务端无状态,不接受 session id / conversation id 扩展字段。


class ChatCompletionChunkDelta(BaseModel):
    role: Literal["assistant"] | None = None
    content: str | None = None


class ChatCompletionChunkChoice(BaseModel):
    index: int
    delta: ChatCompletionChunkDelta
    finish_reason: Literal["stop", "length", "content_filter"] | None = None


class ChatCompletionChunk(BaseModel):
    id: str
    object: Literal["chat.completion.chunk"] = "chat.completion.chunk"
    created: int
    model: str
    choices: list[ChatCompletionChunkChoice]


# ===== /v1/completions(含 FIM) =====


class CompletionRequest(BaseModel):
    model: str  # `code-chat-v1` 或 `code-fim-v1`(由 prompt 形态推断)
    prompt: str
    suffix: str | None = None  # FIM 后缀(存在即视为 FIM 请求)
    stream: bool = True
    max_tokens: int | None = None
    temperature: float | None = None
    stop: list[str] | str | None = None


# ===== /v1/embeddings =====


class EmbeddingsRequest(BaseModel):
    model: str  # `code-embedding-v1`
    input: list[str] | str
    encoding_format: Literal["float", "base64"] = "float"


class EmbeddingData(BaseModel):
    object: Literal["embedding"] = "embedding"
    index: int
    embedding: list[float]


class EmbeddingsResponse(BaseModel):
    object: Literal["list"] = "list"
    data: list[EmbeddingData]
    model: str
    usage: dict[str, int] = Field(default_factory=dict)


# ===== /v1/models =====


class ModelInfo(BaseModel):
    id: str
    object: Literal["model"] = "model"
    owned_by: str = "code-ai-agent"


class ModelListResponse(BaseModel):
    object: Literal["list"] = "list"
    data: list[ModelInfo]
