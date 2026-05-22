#!/usr/bin/env bash
# 启动 TEI(text-embeddings-inference)CPU 嵌入服务。
#
# Docker 形态,参数详 services/inference_cluster/tei/code-embedding-v1.env。

set -euo pipefail

ENV_FILE="${ENV_FILE:-services/inference_cluster/tei/code-embedding-v1.env}"
WEIGHTS_DIR="${WEIGHTS_DIR:-$(pwd)/weights}"
PORT="${PORT:-8080}"

echo "[tei_start] env_file=${ENV_FILE} weights_dir=${WEIGHTS_DIR}"

docker run -d --name code-ai-tei \
  --env-file "${ENV_FILE}" \
  -p "${PORT}:8080" \
  -v "${WEIGHTS_DIR}:/data" \
  ghcr.io/huggingface/text-embeddings-inference:cpu-1.5
