#!/usr/bin/env bash
# 全栈健康检查(详 SADS §5.5.3 手动 N+1 滚动)。
#
# 滚动升级前/后调用,任一失败立即中止升级流程。

set -euo pipefail

GATEWAY_URL="${GATEWAY_URL:-http://localhost:8000}"
OLLAMA_URL="${OLLAMA_URL:-http://localhost:11434}"
TEI_URL="${TEI_URL:-http://localhost:8080}"
REDIS_HOST="${REDIS_HOST:-localhost}"
REDIS_PORT="${REDIS_PORT:-6379}"

check() {
  local name=$1
  local cmd=$2
  if eval "${cmd}" > /dev/null 2>&1; then
    echo "[OK]   ${name}"
  else
    echo "[FAIL] ${name}"
    exit 1
  fi
}

check "access_gateway"        "curl -fsS ${GATEWAY_URL}/healthz"
check "ollama"                "curl -fsS ${OLLAMA_URL}/api/tags"
check "ollama:code-chat-v1"   "curl -fsS ${OLLAMA_URL}/api/show -d '{\"name\":\"code-chat-v1\"}'"
check "ollama:code-fim-v1"    "curl -fsS ${OLLAMA_URL}/api/show -d '{\"name\":\"code-fim-v1\"}'"
check "tei:embedding"         "curl -fsS ${TEI_URL}/health"
check "redis"                 "redis-cli -h ${REDIS_HOST} -p ${REDIS_PORT} PING"

echo "[health_check] all green."
