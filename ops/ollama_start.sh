#!/usr/bin/env bash
# 启动 Ollama 主推理 + FIM(GPU 共置同卡,详 SADS §5.3.2)。
#
# 默认假设单机双卡(GPU0 + GPU1);每卡常驻 chat + fim 实现 N+1 冗余。
# 调用方:开发人员自行运维(裸机/Docker,V1.0 不上 K8s,详 [[project-v1-model-deployment-baremetal]])。

set -euo pipefail

OLLAMA_HOST="${OLLAMA_HOST:-0.0.0.0:11434}"
MODELFILE_DIR="${MODELFILE_DIR:-services/inference_cluster/ollama}"

echo "[ollama_start] host=${OLLAMA_HOST} modelfile_dir=${MODELFILE_DIR}"

# 后台拉起 ollama serve(假定 ollama binary 已安装)
OLLAMA_HOST="${OLLAMA_HOST}" ollama serve &
SERVE_PID=$!
sleep 3

# 注册 GPU 共置的两组模型(chat + fim 同卡)
ollama create code-chat-v1     -f "${MODELFILE_DIR}/code-chat-v1.Modelfile"
ollama create code-fim-v1      -f "${MODELFILE_DIR}/code-fim-v1.Modelfile"

# CPU 节点模型(单独启动脚本可拆 ops/ollama_start_cpu.sh,V1.0 简化为同一脚本)
ollama create code-rerank-v1   -f "${MODELFILE_DIR}/code-rerank-v1.Modelfile"
ollama create code-classify-v1 -f "${MODELFILE_DIR}/code-classify-v1.Modelfile"

echo "[ollama_start] models registered, serve_pid=${SERVE_PID}"
wait "${SERVE_PID}"
