"""测试根包。

- unit/:模块单测(纯函数 / mock 依赖)
- integration/:跨服务集成测试(命中真实 Redis / Milvus / TEI / Ollama)

V1.0 集成测试不 mock 数据库(详 SADS §7.6 测试策略 + 通用经验)。
"""
