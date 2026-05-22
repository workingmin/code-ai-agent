# 推理服务集群(Inference Service Cluster)

业务主链路 ⑤ ⑥ 节段载体;**非 Python 应用代码**,本目录仅含 Ollama / TEI 部署配置。

## 模型清单与 model id

| 角色 | model id | 基线 | 推理框架 | 部署位置 |
| ---- | ---- | ---- | ---- | ---- |
| 主推理 | `code-chat-v1` | Qwen3-Coder-14B-Int8(GGUF) | Ollama | GPU(RTX 4090,与 FIM 共置) |
| FIM 补全 | `code-fim-v1` | Qwen2.5-Coder-3B | Ollama | GPU(RTX 4090,与主推理共置) |
| 嵌入 | `code-embedding-v1` | bge-large-zh-v1.5 | TEI | CPU |
| 重排 | `code-rerank-v1` | bge-reranker-v2-m3 | Ollama | CPU |
| 分类(内部) | `code-classify-v1` | Qwen2.5-0.5B-Instruct | Ollama | CPU |

## 目录结构

```
inference_cluster/
├── ollama/                      # Ollama Modelfile(主推理 / FIM / 重排 / 分类)
│   ├── code-chat-v1.Modelfile
│   ├── code-fim-v1.Modelfile
│   ├── code-rerank-v1.Modelfile
│   └── code-classify-v1.Modelfile
└── tei/                         # TEI 启动参数(嵌入)
    └── code-embedding-v1.env
```

## 启动

详 [ops/ollama_start.sh](../../ops/ollama_start.sh) + [ops/tei_start.sh](../../ops/tei_start.sh)。

## GPU 显存共置

主推理 + FIM **必须共置同卡**;每卡 ~13-14GB 常驻 + ~10-11GB KV cache。
单卡故障时健康卡承载全部流量,并发降级到 10。

详 SADS §5.3.2 + [[project-v1-redundancy-cost-basis]]。

## 模型升级

V1.0 模型层裸机部署,**手动 N+1 滚动**(详 SADS §5.5.3 + [ops/health_check.sh](../../ops/health_check.sh))。

V1.x 内换模型基线**不改 model id**(`code-chat-v1` 保持不变),客户端零改配置;
V2.0 大版本演进才升 `v2`(详 SADS §5.5.2)。
