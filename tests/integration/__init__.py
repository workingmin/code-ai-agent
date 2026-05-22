"""集成测试。

约定:
- 必须在已拉起 docker-compose 的环境运行(Redis / Milvus / TEI 实例真实可达)
- 不 mock 数据库 / 缓存(详 SADS §7.6 测试策略 + [[feedback-no-mock-database]])
- 测试集应覆盖业务主链路 8 节段端到端
"""
