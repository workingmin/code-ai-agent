# 测试骨架(tests/)

## 目录

```
tests/
├── unit/           # 单元测试(mock 外部依赖)
└── integration/    # 集成测试(真实中间件)
```

## 运行

```bash
# 单元测试
pytest tests/unit -v

# 集成测试(需先拉起 docker-compose 依赖)
docker compose up -d redis mysql milvus tei-embedding
pytest tests/integration -v
```

## 集成测试约定

不 mock 真实数据库/缓存。集成测试目的就是验证 mock 测试照顾不到的"协议兼容性 / 持久化语义 / 网络边界"问题(详 SADS §7.6)。

## 待补充测试集

业务主链路 8 节段端到端测试:
- ① 鉴权 + 配额
- ② FIM vs Chat 路由
- ③ RAG 召回 + 重排 + 信任加权
- ④ Redis 派单 + Consumer Group 互斥消费
- ⑤ Ollama 流式推理 + 60s idle 超时
- ⑥ TEI 嵌入(用于 RAG 摄入与在线召回)
- ⑦ gRPC token 回灌 + SSE 透传
- ⑧ XACK / XCLAIM 故障接管
