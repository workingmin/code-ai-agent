#!/usr/bin/env bash
# 知识库摄入任务调度入口(由系统 cron 调起)。
#
# 三类源并行,各源自带 retry_handler 失败重试机制
# (详 support/knowledge_base/ingestion/retry_handler.py)。

set -euo pipefail

SOURCE="${1:-all}"

case "${SOURCE}" in
  wiki|all)
    python -m support.knowledge_base.ingestion.wiki_ingester
    ;;
esac

case "${SOURCE}" in
  git|all)
    python -m support.knowledge_base.ingestion.git_ingester
    ;;
esac

case "${SOURCE}" in
  public|all)
    python -m support.knowledge_base.ingestion.public_ingester
    ;;
esac
