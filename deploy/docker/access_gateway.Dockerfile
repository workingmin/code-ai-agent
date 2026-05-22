# 接入网关部署镜像(详 SADS §5.1)。

FROM python:3.11-slim AS base

WORKDIR /app

# 系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
        curl \
    && rm -rf /var/lib/apt/lists/*

# 依赖安装(只装运行时需要的)
COPY pyproject.toml ./
RUN pip install --no-cache-dir \
        fastapi uvicorn[standard] sse-starlette httpx redis \
        grpcio protobuf pydantic pydantic-settings \
        prometheus-client structlog

# 业务代码
COPY services/access_gateway services/access_gateway
COPY shared shared
COPY services/__init__.py services/__init__.py

EXPOSE 8000 50051

CMD ["uvicorn", "services.access_gateway.app:app", "--host", "0.0.0.0", "--port", "8000"]
