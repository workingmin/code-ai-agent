# 推理协调服务部署镜像(详 SADS §5.1)。
#
# 常驻 worker 进程,不暴露 HTTP 端口;
# 出向 gRPC 直 dial 网关 gateway_id,无须 expose。

FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml ./
RUN pip install --no-cache-dir \
        httpx redis grpcio protobuf \
        pydantic pydantic-settings prometheus-client structlog

COPY services/inference_coordinator services/inference_coordinator
COPY shared shared
COPY services/__init__.py services/__init__.py

CMD ["python", "-m", "services.inference_coordinator.app"]
