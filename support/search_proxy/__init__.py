"""联网搜索代理子系统(Search Proxy)。

V1.0 不依赖商用搜索 API,采用自建替代方案(详 [[project-search-subsystem-self-built]]):
- vertical_search:自建垂直搜索(白名单技术站点列表,冷路径离线更新)
- searxng_client:SearxNG 元搜索引擎兜底

详 SADS §4.2.2。
"""
