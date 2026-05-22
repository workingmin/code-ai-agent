# 联网搜索代理子系统(Search Proxy)

支撑子系统之一,**自建联网搜索替代**(V1.0 不依赖商用搜索 API,详 [[project-search-subsystem-self-built]])。

## 目录

```
search_proxy/
├── vertical_search.py     # 自建垂直搜索(白名单站点)
└── searxng_client.py      # SearxNG 元搜索兜底
```

## 调用顺序

1. `vertical_search.search` 优先(白名单站点定向抓取)
2. 失败软降级 → `searxng_client.search` 兜底
3. 仍失败 → 返回 `[]`,主链路降级到无联网上下文(详 [[project-v1-failure-handling]])

## 冷路径

白名单站点地址列表周期性更新,避免站点改版导致抓取失效(详 SADS §4.2.2)。
