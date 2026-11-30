# Interview question bank: each question mapped to the rooms (and city rules) of city 1 that answer it.
# kind: A = covered before today, B = covered by rooms added today, OUT = outside system design (ML training).
# Source of the questions: Keerti Purswani, "20 Agentic AI System Design Interview Questions & Solutions" (YouTube, Aug 2026).
SRC = ('Keerti Purswani, 20 Agentic AI System Design Interview Questions & Solutions (YouTube)', 'https://www.youtube.com/watch?v=I4sGn8Z1vpI')
Q = [
 ('Design a RAG system for over 10 million documents', 'B', [('aD', '1·10', 'Chunking'), ('aD', '1·10', 'Contextual Retrieval'), ('aD', '1·10', 'Reranking'), ('B12', 'batch', 'Scheduled jobs'), ('B11', 'index', 'Inverted')], []),
 ('RAG chatbot gives fluent but wrong answers', 'B', [('aD', '1·10', 'Retrieval evals'), ('aF', '1·12', 'Verify'), ('aF', '1·12', 'Allow')], []),
 ('AI agent keeps calling the wrong tool', 'A', [('aD', '1·9', 'Poka-yoke'), ('aD', '1·9', 'Tool safeguards')], ['X2']),
 ('Why can LLM training be parallel', 'OUT', [], []),
 ('Standardize LLM access for multiple teams', 'B', [('B4', 'aigw', 'Token rate limiting'), ('B4', 'aigw', 'Backend load balancing'), ('B4', 'aigw', 'Emit token metrics'), ('aE', '1·6', 'An LLM')], []),
 ('Can smaller models improve AI systems', 'A', [('aD', '1·5', 'Optimize'), ('aE', 'models', 'Open-weight')], []),
 ('Eval scores are high, but users still complain', 'A', [('OPS1', 'evalgate', 'Capability'), ('B13', 'signals', 'Traces')], ['X1']),
 ('Measure LLM latency in a chat app', 'B', [('B13', 'aiperf', 'Time to first token')], []),
 ('Scale RAG from 10K documents to 100 million', 'B', [('aD', '1·10', 'Contextual Retrieval'), ('B12', 'batch', 'Scheduled jobs'), ('B9', 'part', 'Sharding')], []),
 ('Design memory for an agentic app', 'A', [('aD', '1·11', 'Memory'), ('aD', '1·4', 'Compaction')], []),
 ('Handle prompt injection in retrieval', 'A', [('aB', '1·1', 'Safety'), ('aD', '1·9', 'Tool safeguards')], ['X4']),
 ('Why semantic search is not enough for production RAG', 'B', [('aD', '1·10', 'Contextual Retrieval'), ('aD', '1·10', 'Reranking')], []),
 ('Recall vs precision in RAG', 'B', [('aD', '1·10', 'Retrieval evals'), ('aD', '1·10', 'Reranking')], []),
 ('Multi-tenant isolation in AI systems', 'B', [('B5', 'authz', 'OAuth'), ('B4', 'aigw', 'Token rate limiting')], ['P2']),
 ('Why agentic RAG', 'A', [('aD', '1·10', 'Generating'), ('aD', '1·8', 'LLMs using tools')], []),
 ('Design an agent that can recover from failures', 'A', [('B6', 'resil', 'Retry'), ('B6', 'resil', 'Circuit Breaker'), ('aD', '1·8', 'Errors'), ('aG', '1·14', 'Exceeding')], []),
 ('Handle conflicting documents in a RAG system', 'B', [('aD', '1·10', 'Reranking'), ('aF', '1·12', 'Verify'), ('aF', '1·12', 'Allow')], []),
 ('AI traffic grows 100×', 'B', [('B4', 'aigw', 'Semantic caching'), ('B4', 'aigw', 'Token rate limiting'), ('B6', 'scale', 'Horizontal'), ('B8', 'mq', 'Queue-Based')], []),
 ('Prevent agent memory from becoming stale', 'A', [('aD', '1·11', 'Memory'), ('aD', '1·4', 'Tool result clearing')], []),
]
OUT_NOTE = 'Outside system design: how models are trained (data, tensor and pipeline parallelism), not how to build with them.'
