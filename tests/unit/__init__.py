"""单元测试。

约定:
- 一文件对一被测模块,命名 `test_<module>.py`
- 外部依赖(httpx / redis / milvus)统一 mock
- 覆盖 protocol_adapter / scope_filter / chunker / log_sanitizer 等纯函数模块
"""
