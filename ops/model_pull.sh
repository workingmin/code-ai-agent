#!/usr/bin/env bash
# 模型权重拉取(裸机部署,详 SADS §5.5.3 + [[project-v1-model-deployment-baremetal]])。
#
# 用法:bash ops/model_pull.sh [chat|fim|embedding|rerank|classify|all]
#
# 仅作占位骨架,实际权重源在 config/.env.{env} 配置 MODEL_REGISTRY_URL。

set -euo pipefail

TARGET="${1:-all}"
WEIGHTS_DIR="${WEIGHTS_DIR:-./weights}"

echo "[model_pull] target=${TARGET} weights_dir=${WEIGHTS_DIR}"
mkdir -p "${WEIGHTS_DIR}"

case "${TARGET}" in
  chat|all)     echo "[TODO] pull Qwen3-Coder-14B-Instruct-Int8.gguf → ${WEIGHTS_DIR}/" ;;
esac
case "${TARGET}" in
  fim|all)      echo "[TODO] pull Qwen2.5-Coder-3B-Instruct-Int8.gguf → ${WEIGHTS_DIR}/" ;;
esac
case "${TARGET}" in
  embedding|all) echo "[TODO] pull BAAI/bge-large-zh-v1.5 (safetensors) → ${WEIGHTS_DIR}/" ;;
esac
case "${TARGET}" in
  rerank|all)    echo "[TODO] pull bge-reranker-v2-m3-Q8_0.gguf → ${WEIGHTS_DIR}/" ;;
esac
case "${TARGET}" in
  classify|all)  echo "[TODO] pull Qwen2.5-0.5B-Instruct-Q8_0.gguf → ${WEIGHTS_DIR}/" ;;
esac
