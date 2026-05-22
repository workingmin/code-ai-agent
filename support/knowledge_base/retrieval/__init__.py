"""知识库 - 在线检索路径(RAG)。

业务主链路 ③ 节段:
- vector_recall:Milvus HNSW 召回 Top-K(M=16/efConstruction=200/efSearch=64)
- reranker:bge-reranker-v2-m3 cross-encoder 精排

详 SADS §3.2 + §4.2.2 + [[project-rag-ingestion-strategy]]。
"""
