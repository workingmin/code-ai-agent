# 配置示例(config/)

三环境差异参数(详 SADS §5.2):

| 环境 | 文件 | 用途 |
| ---- | ---- | ---- |
| dev | [.env.dev.example](.env.dev.example) | 本地开发(docker-compose 拉起依赖) |
| staging | [.env.staging.example](.env.staging.example) | 预发布(prod 同拓扑缩规模) |
| prod | [.env.prod.example](.env.prod.example) | 生产(2 GPU + N+1 CPU) |

## 用法

```bash
cp config/.env.dev.example .env
# 修改 .env 内本地实际值
```

实际 `.env` 文件**不入仓**(详 [.gitignore](../.gitignore))。
生产环境密钥统一由公司密钥管理系统注入,不从文件读取(详 SADS §7.2)。
