# 请求编排服务部署镜像(详 SADS §5.1)。

FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends curl git \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml ./
RUN pip install --no-cache-dir \
        fastapi uvicorn[standard] httpx redis \
        pydantic pydantic-settings pymilvus \
        sqlalchemy pymysql prometheus-client structlog \
        tree-sitter tree-sitter-languages

COPY services/request_orchestrator services/request_orchestrator
COPY support support
COPY shared shared
COPY services/__init__.py services/__init__.py

EXPOSE 8001

CMD ["uvicorn", "services.request_orchestrator.app:app", "--host", "0.0.0.0", "--port", "8001"]
