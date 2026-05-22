# 请求编排服务(Request Orchestrator)

业务主链路 ② ③ 节段载体。

## 部署形态

Python + FastAPI + httpx + redis-py;**完全无状态**(OpenAI 协议契约,[[feedback-openai-protocol-stateless-default]])。

## 模块清单

| 模块 | 文件 | 职责 |
| ---- | ---- | ---- |
| 协议适配 | [protocol_adapter.py](protocol_adapter.py) | OpenAI 协议入参解析 / 出参组装 |
| 请求范围过滤 | [scope_filter.py](scope_filter.py) | 调用分类模型短路非编程请求,返回固定文本(SRS §3.5)|
| RAG 检索装配 | [rag_assembler.py](rag_assembler.py) | 调用检索端 + 信任分层加权(`+0.15 / +0.05 / +0`)装配 system prompt |
| 自动摘要降维 | [summarizer.py](summarizer.py) | 兜底补救;超 32k token 阈值触发(SRS §3.6 + SADS_INPUT_DRAFT C2)|
| Redis pending 写入 | [redis_writer.py](redis_writer.py) | XADD 写业务请求体,等待协调服务消费(③ 节段)|

## 启动

```bash
uvicorn services.request_orchestrator.app:app --host 0.0.0.0 --port 8001
```

详 SADS §4.2.1 + §6.1.2 AI 项目专属。
