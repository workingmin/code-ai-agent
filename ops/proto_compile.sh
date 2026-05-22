#!/usr/bin/env bash
# 从 .proto 生成 Python gRPC stub(详 shared/README.md)。
#
# 生成产物不入版本管理(详 .gitignore)。

set -euo pipefail

PROTO_DIR="shared/proto"

python -m grpc_tools.protoc \
  -I "${PROTO_DIR}" \
  --python_out="${PROTO_DIR}" \
  --grpc_python_out="${PROTO_DIR}" \
  "${PROTO_DIR}/backfeed.proto"

echo "[proto_compile] done."
