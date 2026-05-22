# 部署清单(deploy/)

V1.0 应用层部署形态(详 SADS §5.1 + [[project-v1-app-layer-python-stack]]):
- **早期**:云服务器直装(uvicorn + supervisord)
- **集成测试通过后**:Docker → K8s

## 目录

```
deploy/
├── nginx/
│   └── nginx.conf                # 接入网关前置(SSE 友好配置)
└── docker/                       # 应用层 3 个 Dockerfile
    ├── access_gateway.Dockerfile
    ├── request_orchestrator.Dockerfile
    └── inference_coordinator.Dockerfile
```

## 注意

- 模型层(Ollama / TEI)**不**走应用层 Dockerfile,详 [services/inference_cluster/README.md](../services/inference_cluster/README.md) 与 [ops/](../ops/)。
- 顶层 [docker-compose.yml](../docker-compose.yml) 主要为依赖中间件(Redis/MySQL/Milvus/SearxNG/Loki/Grafana)的本地开发拉起,**不**用于生产。
- K8s manifest 与 Helm chart 待 V1.0 集成测试通过后补充(详 SADS §5.5.2)。
