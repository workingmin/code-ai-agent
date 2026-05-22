#!/usr/bin/env bash
# 应急日志检索(详 SADS §5.4.1 操作日志 C10)。
#
# V1.0 日志写本地 + Loki(详 docker-compose.yml services.loki),
# 本脚本提供从 Loki 按 request_id / 时间段批量取日志的便捷入口。

set -euo pipefail

LOKI_URL="${LOKI_URL:-http://localhost:3100}"
REQUEST_ID="${1:-}"
SINCE="${SINCE:-1h}"

if [[ -z "${REQUEST_ID}" ]]; then
  echo "Usage: $0 <request_id> [SINCE=1h]" >&2
  exit 1
fi

curl -fsS -G "${LOKI_URL}/loki/api/v1/query_range" \
  --data-urlencode "query={service=~\"code-ai-.*\"} |= \"${REQUEST_ID}\"" \
  --data-urlencode "since=${SINCE}" \
  | python -m json.tool
