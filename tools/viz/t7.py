import sys; sys.path.insert(0,'.')
from common import *
G=[
('Agentic design (table 1)',[
('Agent','A system where the model directs its own process and tool use in a loop, from environment feedback. [A1]','1·8'),
('Workflow','LLMs and tools orchestrated through predefined code paths. [A1]','1·7'),
('Augmented LLM','An LLM enhanced with retrieval, tools and memory; the building block of all patterns. [A1]','1·6'),
('Routing','Classify an input and send it to a specialized follow-up. [A1]','1·2'),
('Prompt chaining','A task split into a fixed sequence of LLM calls, each using the last output. [A1]','1·7'),
('Parallelization','Sectioning (independent subtasks) or voting (same task several times). [A1]','1·7'),
('Orchestrator-workers','A central LLM breaks down a task at runtime and delegates to workers. [A1]','1·7'),
('Evaluator-optimizer','One LLM generates, another evaluates and gives feedback in a loop. [A1]','1·12'),
('Guardrails','Layered checks on input and output: classifiers, PII filter, rules, output validation. [O1]','1·1, 1·13'),
('Instructions','The routine the agent follows; one of model, tools, instructions. [O1]','1·3'),
('Context engineering','Curating the smallest set of high-signal tokens the model sees each turn. [A3]','1·4'),
('Context rot','Recall degrades as the context window fills. [A3]','1·4'),
('Just-in-time retrieval','The agent loads data by reference through tools when it needs it. [A3]','1·4, 1·10'),
('Compaction','Summarizing a long context and restarting with the summary. [A3]','1·4'),
('RAG (pre-inference retrieval)','Embedding search that fills the context before the model runs. [A3]','1·10'),
('Manager pattern','A central agent calls other agents as tools. [O1]','1·7'),
('Decentralized pattern','Agents hand off control to each other as peers. [O1]','1·7'),
('Human intervention','A person takes over on failure thresholds or high-risk actions. [O1]','1·14'),
('Stopping conditions','Limits such as a maximum number of iterations that keep control. [A1]','X3'),
('Evals: task, trial, grader','One test case; one attempt at it; logic that scores the attempt. [A4]','X1'),
('pass^k','The task counts as passed only if all k trials pass. [A4]','X1, 6·4'),
('ACI','Agent-computer interface: tool definitions and their documentation. [A1]','Principles'),
('Poka-yoke','Design tool arguments so mistakes are hard to make. [A1]','1·9'),
('Prompt injection / goal hijack','Untrusted content steering the agent away from its task (ASI01 Agent Goal Hijack). [W1, A6]','X4'),
('Token passthrough','Forwarding a client token to a downstream API; forbidden by MCP. [M1]','X4'),
('MCP','Model Context Protocol: a standard way to expose tools and data to models. [M1]','2·11'),
]),
('System design (table 2) and operations (table 6)',[
('Load balancing','Spread requests across healthy instances. [S2]','2·2'),
('API gateway','One front door that routes, offloads TLS and auth, or aggregates calls. [Z1]','2·3'),
('Federated Identity','Delegate authentication to an external identity provider (SSO). [Z1]','2·4'),
('Rate Limiting / Throttling','Cap request rate per caller / degrade under load instead of failing. [Z1]','2·5'),
('Gatekeeper','A layer that validates and sanitizes requests before trusted code. [Z1]','2·6'),
('Stateless processes','Processes keep no state between requests; state lives in backing services. [F1]','2·7'),
('Queue-Based Load Leveling','A queue between task and service to absorb bursts. [Z1]','2·8'),
('Asynchronous Request-Reply','Return immediately, let the caller poll for a long result. [Z1]','2·8'),
('Cache-Aside','Load data into a cache on demand from the store. [Z1]','2·9'),
('CAP theorem','Under a network partition, choose consistency or availability. [C1]','2·10'),
('CQRS / Event Sourcing','Separate read and write models / store state as a log of events. [Z1]','2·10'),
('Sharding','Split data into horizontal partitions across stores. [Z1]','2·10'),
('Backing service','Any service the app uses over the network, attached by config. [F1]','2·11'),
('Anti-Corruption Layer','A translation layer between our model and an external system. [Z1]','2·11'),
('Retry / Circuit Breaker / Bulkhead','Retry transient faults / stop calling a failing service / isolate pools. [Z1]','2·12'),
('Cascading failure','A failure that grows by positive feedback across components. [S2]','2·12'),
('SLO','Service level objective: a target value for a measured service level. [S2]','2·14'),
('Golden signals','Latency, traffic, errors, saturation. [S2]','2·14'),
('Build, release, run','Separate the build, the config-bound release and the running process. [F1]','2·16'),
('Well-Architected pillars','Operational excellence, security, reliability, performance efficiency, cost optimization, sustainability. [W2]','2·13 to 2·20'),
('Least privilege (Kubernetes RBAC)','Minimal RBAC rights for users and service accounts. [K1]','6·2'),
('Unit, integration, system tests','Test one function / components together / the whole system. [S3]','6·3'),
('Canary test','Roll a change to a small share of production first. [S3]','6·3'),
('Deprecated / retired model','Still works, not recommended / requests fail. [R6]','6·5'),
('AI Act risk levels','Unacceptable, high, transparency, minimal or no risk. [E1]','6·8'),
('ISO/IEC 42001','Standard for an AI management system. [I1]','6·9'),
('NIST AI RMF functions','Govern, Map, Measure, Manage. [N2]','2·18, 6·9'),
]),
('System design catalogue (table 2B)',[
('Message queue','Each message goes to one consumer; e.g. Amazon SQS, RabbitMQ, Azure Service Bus. [SQ, RB, MZ]','2B·5'),
('At-least-once / exactly-once','A message may arrive more than once / is processed once (SQS FIFO). [SQ]','2B·8'),
('Idempotent API','Safe to retry: the same call twice gives the same result. [BJ]','2B·8'),
('Dead-letter queue','Where messages that keep failing are set aside. [SQ]','2B·9'),
('Publisher-Subscriber','One event delivered to every subscriber. [Z1]','2B·6'),
('Exchange (RabbitMQ)','Routes messages to queues: direct, fanout, topic, headers. [RB]','2B·5, 2B·6'),
('Event streaming (Kafka)','Partitioned, replicated topics; order within a partition; events kept after reading. [KF]','2B·7'),
('Command vs event','A request to act vs a notice that something happened. [MZ]','2B·2'),
('Transactional Outbox','Save the event in the same transaction, publish it later. [OB]','2B·10'),
('Saga','A multi-step change undone by compensating transactions. [Z1]','2B·10'),
('Replication','Primary takes writes; standbys copy; hot standby serves reads. [PG]','2B·13'),
('Consistent hashing','Spreads keys over nodes so few move when nodes change. [DY]','2B·14'),
('PACELC','Partition: availability vs consistency; else: latency vs consistency. [PA]','2B·15'),
('Eventual consistency','All updates reach all replicas eventually. [DY]','2B·15'),
('Raft','Consensus that progresses while a majority of servers is up. [RF]','2B·16'),
('Write-through / TTL','Cache updated with the database / keys expire after a set time. [CB]','2B·19'),
('LRU eviction (Redis)','When memory is full, drop the least recently used keys. [RD]','2B·19'),
('Thundering herd','Many simultaneous cache misses hit the database at once; add randomness to TTLs and prewarm the cache. [CB]','2B·19'),
('Token bucket','Rate refills tokens, burst is bucket size; excess gets 429. [TB]','2B·20'),
('Backoff with jitter','Wait longer after each retry, with randomness to spread retries. [BJ]','2B·21'),
('Horizontal vs vertical scaling','More Pods vs more CPU or memory per Pod. [HP]','2B·22'),
('Service discovery','A stable Service name and DNS over changing Pods. [KS]','2B·4'),
('RTO / RPO','Max acceptable downtime / max acceptable data loss window. [RP]','2B·23'),
('OAuth 2.0','Limited access to an HTTP service on a user\'s behalf. [OA]','2B·24'),
('gRPC / WebSocket','RPC with Protocol Buffers / two-way client-server channel. [GR, WS]','2B·3'),
]),
]
W=2000; X0=40; colw=(W-80-80)//3; o=[]
o.append(text(X0,40,'Glossary: every term in one line',24,'#2C2C2A',bold=True))
o.append(text(X0,68,'Definitions follow the source tagged in brackets. Right-hand number = where it appears (1·N table 1, 2·N table 2, 2B·N table 2B, 6·N table 6).',13.5,'#5F5E5A'))
ys=[]
for gi,(g,items) in enumerate(G):
    x=X0+gi*(colw+40); y=110
    o.append(text(x,y,g,16,'#2C2C2A',bold=True)); o.append(f'<line x1="{x}" y1="{y+10}" x2="{x+colw}" y2="{y+10}" stroke="#B4B2A9"/>'); y+=36
    for term,d,ref in items:
        o.append(text(x,y,term,13.5,'#3C3489',bold=True)); o.append(text(x+colw,y,ref,12,'#854F0B',anchor='end'))
        y+=19
        for l in wrap(d,colw,6.9,10): o.append(text(x,y,l,12.5,'#2C2C2A')); y+=17
        y+=10
    ys.append(y)
H=max(ys)+20
open('/home/claude/out/v2/7-glossary.svg','w').write(svg_doc(W,H,''.join(o),defs=False)); print(H)
