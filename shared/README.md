# 横切关注点 + 共享工具(Shared)

非部署单元,被 [services/](../services/) 和 [support/](../support/) 各模块共享导入。

## 目录

```
shared/
├── proto/                       # gRPC 协议(.proto + 生成的 _pb2 Python)
│   └── backfeed.proto
├── schemas/                     # 对外协议 Pydantic 模型
│   ├── openai_compat.py
│   └── cohere_compat.py
├── model_abstraction/           # 推理框架抽象层
│   ├── ollama_client.py
│   └── tei_client.py
├── redis_streams/               # Redis Streams 共享 client
│   └── client.py
├── observability/               # 可观测性
│   ├── metrics.py
│   └── logging.py
└── log_sanitizer.py             # 日志脱敏 processor
```

## 模型抽象层定位

V1.x 内换基线不改 model id(详 SADS §5.5.2),换基线只改本目录 client 实现 + Modelfile,
应用层零改动。V2.0 大版本演进才升 `code-chat-v2`(详 [[project-v1-model-deployment-baremetal]])。

## proto 生成

```bash
# 详 ops/proto_compile.sh(待编写)
python -m grpc_tools.protoc -I shared/proto \
  --python_out=shared/proto --grpc_python_out=shared/proto \
  shared/proto/backfeed.proto
```

生成产物 `backfeed_pb2.py` / `backfeed_pb2_grpc.py` 不入版本管理(详 [.gitignore](../.gitignore))。
