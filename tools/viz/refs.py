import sys; sys.path.insert(0,'.')
from common import *
G = [
 ("Agentic AI design", [
  ("A1","Anthropic","Building effective agents","https://www.anthropic.com/engineering/building-effective-agents","Augmented LLM, workflows vs agents, routing, evaluator-optimizer, stopping, tool design"),
  ("A2","Anthropic","Writing effective tools for agents","https://www.anthropic.com/engineering/writing-tools-for-agents","Choosing tools, namespacing, token efficiency, errors, tool evaluation"),
  ("A3","Anthropic","Effective context engineering for AI agents","https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents","Context budget, just-in-time retrieval, compaction, note-taking, sub-agents"),
  ("A4","Anthropic","Demystifying evals for AI agents","https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents","Tasks, trials, graders, pass@k vs pass^k, capability vs regression"),
  ("A5","Anthropic","API errors","https://platform.claude.com/docs/en/api/errors","Retryable errors, retry-after, spend-limit handling"),
  ("A6","Anthropic","Mitigate jailbreaks and prompt injections","https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks","Harmlessness screens, input validation, continuous monitoring"),
  ("A7","Anthropic","Reduce hallucinations","https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations","Quote-first grounding, retract unsupported claims, best-of-N"),
  ("O1","OpenAI","A practical guide to building agents","https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf","Model, tools, instructions; single vs multi-agent; guardrail types; human intervention"),
 ]),
 ("Agentic security and governance", [
  ("W1","OWASP","Top 10 for Agentic Applications","https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/","Risks ASI01 to ASI10"),
  ("M1","Model Context Protocol","Security best practices","https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices","Confused deputy, token passthrough, SSRF, session hijacking, local MCP server compromise, scope minimization"),
  ("N1","NIST","AI 600-1, Generative AI Profile","https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf","Generative AI risks: human-AI configuration, information security"),
  ("N2","NIST","AI 100-1, AI Risk Management Framework (AI RMF 1.0)","https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf","Core functions: Govern, Map, Measure, Manage"),
  ("T1","OpenTelemetry","GenAI semantic conventions","https://github.com/open-telemetry/semantic-conventions-genai","gen_ai.* trace attribute names"),
 ]),
 ("System design", [
  ("Z1","Microsoft","Azure Architecture Center, Cloud design patterns","https://learn.microsoft.com/en-us/azure/architecture/patterns/","Cache-Aside, Circuit Breaker, Retry, Queue-Based Load Leveling, Gatekeeper, Gateway, Bulkhead"),
  ("W2","AWS","Well-Architected Framework, pillars","https://docs.aws.amazon.com/wellarchitected/latest/framework/the-pillars-of-the-framework.html","Six pillars: operational excellence to sustainability"),
  ("F1","Heroku (A. Wiggins)","The Twelve-Factor App","https://12factor.net/","Config, backing services, processes, disposability, logs"),
  ("S2","Google","SRE Book, chapters 4, 6, 19 to 22","https://sre.google/sre-book/table-of-contents/","SLOs, monitoring, load balancing, handling overload, cascading failures"),
  ("C1","Gilbert and Lynch (2002)","Brewer's Conjecture: the CAP theorem","https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf","Consistency vs availability under partition"),
 ]),
 ("System design catalogue (table 2B)", [
  ("AS","Microsoft","Architecture styles","https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/","N-tier, Web-Queue-Worker, Microservices, Event-driven, Big data"),
  ("MZ","Microsoft","Asynchronous messaging options","https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/messaging","Commands vs events, brokers vs event streams"),
  ("KF","Apache","Kafka introduction","https://kafka.apache.org/intro","Topics, partitions, ordering, retention, replication"),
  ("RB","RabbitMQ","AMQP 0-9-1 model explained","https://www.rabbitmq.com/tutorials/amqp-concepts","Exchanges, queues, bindings, acknowledgements"),
  ("SQ","AWS","What is Amazon SQS","https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html","At-least-once, FIFO exactly-once, visibility timeout, DLQ"),
  ("OB","Microsoft","Transactional Outbox pattern","https://learn.microsoft.com/en-us/azure/architecture/databases/guide/transactional-outbox-cosmos","Save and publish atomically"),
  ("BJ","AWS Builders' Library","Timeouts, retries and backoff with jitter","https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter","Timeouts, limited retries, jitter, idempotent APIs"),
  ("TB","AWS","API Gateway request throttling","https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html","Token bucket: rate and burst, 429"),
  ("CB","AWS","Caching best practices","https://aws.amazon.com/caching/best-practices/","Lazy loading, write-through, TTL, thundering herd"),
  ("RD","Redis","Key eviction","https://redis.io/docs/latest/develop/reference/eviction/","maxmemory and eviction policies"),
  ("PG","PostgreSQL","High availability, load balancing, and replication","https://www.postgresql.org/docs/current/high-availability.html","Primary, standby, sync vs async replication"),
  ("DY","DeCandia et al. (2007)","Dynamo: Amazon's Highly Available Key-value Store","https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf","Consistent hashing, replication, eventual consistency"),
  ("PA","Abadi (2012)","Consistency Tradeoffs in Modern Distributed Database System Design","https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf","PACELC"),
  ("RF","Raft","The Raft consensus algorithm","https://raft.github.io/","Majority-based consensus"),
  ("OS","AWS","What is Amazon OpenSearch Service","https://docs.aws.amazon.com/opensearch-service/latest/developerguide/what-is.html","Search and analytics engine"),
  ("FL","Apache","Flink architecture","https://flink.apache.org/what-is-flink/flink-architecture/","Stateful stream processing"),
  ("GR","gRPC","Introduction to gRPC","https://grpc.io/docs/what-is-grpc/introduction/","RPC with Protocol Buffers"),
  ("WS","IETF","RFC 6455, The WebSocket Protocol","https://www.rfc-editor.org/rfc/rfc6455","Two-way communication"),
  ("OA","IETF","RFC 6749, The OAuth 2.0 Authorization Framework","https://www.rfc-editor.org/rfc/rfc6749","Delegated, limited access"),
  ("KS","Kubernetes","Service","https://kubernetes.io/docs/concepts/services-networking/service/","Service discovery and cluster DNS"),
  ("HP","Kubernetes","Horizontal Pod Autoscaling","https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/","Horizontal vs vertical scaling"),
  ("RP","AWS","Well-Architected, disaster recovery objectives","https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/disaster-recovery-dr-objectives.html","RTO and RPO"),
 ]),
 ("Problem solving: root cause analysis", [
  ("S1","Google","SRE Book, Effective troubleshooting","https://sre.google/sre-book/effective-troubleshooting/","Problem report, triage, examine, diagnose, test and treat, cure; pitfalls"),
  ("D1","Dynatrace","Root cause analysis","https://docs.dynatrace.com/docs/dynatrace-intelligence/root-cause-analysis","Causal topology, root cause entity, problems"),
 ]),
 ("Cloud services and databases", [
  ("G2","Google Cloud","Compare AWS and Azure services to Google Cloud","https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison","Service names per concept on AWS, Azure and Google Cloud"),
  ("Z2","Microsoft","AWS to Azure services comparison","https://learn.microsoft.com/en-us/azure/architecture/aws-professional/services","AWS and Azure service names"),
  ("Z3","Microsoft","Azure Cache for Redis retirement FAQ","https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/retirement-faq","Azure Managed Redis replaces Azure Cache for Redis"),
  ("Z4","Microsoft","Relational and NoSQL databases on Azure and AWS","https://learn.microsoft.com/en-us/azure/architecture/aws-professional/databases","Azure database names per AWS service"),
  ("G3","Google Cloud","Databases","https://cloud.google.com/products/databases","Google Cloud database products by type"),
  ("G4","Google Cloud","Bigtable overview","https://docs.cloud.google.com/bigtable/docs/overview","Bigtable data model: sorted key-value map, thousands of columns"),
  ("D2","AWS","Databases (purpose-built types)","https://aws.amazon.com/products/databases/","Relational, key-value, document, wide-column, in-memory, graph, time-series"),
  ("R5","Anthropic","Claude Code feature availability by model provider","https://code.claude.com/docs/en/feature-availability","Amazon Bedrock, Claude Platform on AWS, Google Cloud's Agent Platform, Microsoft Foundry"),
 ]),
 ("Models, agents and building blocks", [
  ("H1","Hugging Face","Hub: models and datasets","https://huggingface.co/models","Open-weight models and datasets"),
  ("H2","Hugging Face","smolagents documentation","https://huggingface.co/docs/smolagents/index","Python agents that write code"),
  ("L2","LangChain","The best AI agent frameworks (vendor-written list)","https://langchain.com/resources/ai-agent-frameworks","Framework names only"),
  ("MS1","Microsoft","Introducing Microsoft Agent Framework","https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/","Successor to AutoGen and Semantic Kernel"),
  ("K8","CNCF","K8sGPT project page","https://www.cncf.io/projects/k8sgpt/","Sandbox since December 2023"),
  ("LF1","Linux Foundation","Agent2Agent Protocol Project launch","https://linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents","A2A: agent-to-agent protocol"),
  ("H3","CNCF","HolmesGPT: agentic troubleshooting","https://www.cncf.io/blog/2026/01/07/holmesgpt-agentic-troubleshooting-built-for-the-cloud-native-era/","Open-source RCA agent, CNCF Sandbox"),
  ("M2","Model Context Protocol","Reference servers on GitHub","https://github.com/modelcontextprotocol/servers","Official MCP server examples"),
  ("M3","Model Context Protocol","MCP Registry preview","https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/","Finding published MCP servers"),
 ]),
 ("Operate and govern", [
  ("D3","Dynatrace","Workflows: event triggers","https://docs.dynatrace.com/docs/analyze-explore-automate/workflows/trigger/event-trigger","Problem trigger, wait for root cause analysis"),
  ("K1","Kubernetes","Role Based Access Control Good Practices","https://kubernetes.io/docs/concepts/security/rbac-good-practices/","Least privilege, minimize privileged tokens, periodic review"),
  ("S3","Google","SRE Book, Testing for Reliability","https://sre.google/sre-book/testing-reliability/","Unit, integration, system, configuration, stress, canary tests"),
  ("R6","Anthropic","Model deprecations","https://platform.claude.com/docs/en/about-claude/model-deprecations","Deprecated vs retired, 60 days' notice, test before retirement"),
  ("R7","Anthropic","Pricing","https://platform.claude.com/docs/en/about-claude/pricing","Per-token prices, cache read multipliers"),
  ("E1","European Commission","AI Act, regulatory framework","https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai","4 risk levels, application dates after the AI Omnibus"),
  ("I1","ISO and IEC","ISO/IEC 42001:2023, Information technology - Artificial intelligence - Management system","https://webstore.iec.ch/publication/90574","Requirements for an AI management system, any organisation"),
 ]),
 ("Implementation and how others build agents", [
  ("L1","LangChain","LangGraph.js interrupts and checkpointers","https://docs.langchain.com/oss/javascript/langgraph/interrupts","Human stop, resume, per-run state"),
  ("R1","Anthropic","Building agents with the Claude Agent SDK","https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk","Gather context, take action, verify work"),
  ("R8","Anthropic","How we built our multi-agent research system","https://www.anthropic.com/engineering/multi-agent-research-system","Orchestrator-worker, CitationAgent, checkpoints, rainbow deployments, tracing"),
  ("R2","OpenAI","Introducing ChatGPT agent","https://openai.com/index/introducing-chatgpt-agent/","Tools, virtual computer, confirmations, takeover"),
  ("R3","xAI","Tools overview","https://docs.x.ai/developers/tools/overview","Server-side and client-side tool calling"),
  ("R4","Auth0","Lessons from the OWASP agentic Top 10","https://auth0.com/blog/owasp-top-10-agentic-applications-lessons/","Secondary summary, incl. least agency"),
 ]),
]
REUSE = [
 "Write the problem in one line: who asks, what decision they make, which systems hold the proof.",
 "Walk table 1, row by row: keep each On default unless the problem needs an Off option; write down why.",
 "Walk table 2 the same way: hosting, users and load decide load balancer, gateway, queue, cache and CAP choice.",
 "Pick services in table 4 for the cloud you run on, and check table 5 for models, frameworks and agents to reuse before building.",
 "Before go-live, walk table 6: trigger, least privilege, tests, eval gate, model lifecycle, cost, regulation.",
 "Fill table 3 for the new app: every agentic layer names the system design concept and the component behind it.",
 "Switch on 'next' items only with a reason you can measure: users, load, risk, or an eval result.",
 "Keep the sources: every new On or Off item cites one, or is marked as your own design choice.",
]
W=1890; o=[]; y=110
o.append(text(40,46,'Official references and how to reuse these tables',22,'#2C2C2A',bold=True))
o.append(text(40,72,'Every source cited in the pack, with its link and what it was used for. Tap a link in the PDF to open it.',13.5,'#5F5E5A'))
for g,items in G:
    o.append(text(40,y+18,g,16,'#2C2C2A',bold=True)); o.append(f'<line x1="40" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=48
    for tag,pub,title,url,used in items:
        o.append(text(40,y,tag,13,'#3C3489',bold=True))
        o.append(f'<text x="96" y="{y}" font-size="13.5"><tspan font-weight="bold" fill="#2C2C2A">{e(title)}</tspan><tspan fill="#5F5E5A" dx="10">{e(pub)}</tspan></text>')
        o.append(f'<a href="{e(url)}" xlink:href="{e(url)}" target="_blank"><text x="96" y="{y+19}" font-size="12" fill="#185FA5" text-decoration="underline">{e(url)}</text></a>')
        o.append(text(1260,y,'Used for',11.5,MUTED,bold=True))
        ul=wrap(used,600,6.9)
        for j,l in enumerate(ul): o.append(text(1260,y+17+j*16,l,12.5,'#4A4945'))
        y+=max(50, 17+len(ul)*16+20)
    y+=6
o.append(text(40,y+18,'Why tables show both On and Off: reuse for the next agentic solution',16,'#2C2C2A',bold=True)); o.append(f'<line x1="40" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=50
o.append(text(40,y,'The Off column is the menu of proven alternatives for each layer. A new solution starts from the same rows and picks differently where its problem differs.',13.5,'#5F5E5A')); y+=28
for i,s in enumerate(REUSE):
    o.append(f'<circle cx="52" cy="{y-5}" r="11" fill="#EEEDFE" stroke="#534AB7"/>'); o.append(text(52,y-1,str(i+1),12,'#3C3489',bold=True,anchor='middle'))
    o.append(text(74,y,s,13.5,'#2C2C2A')); y+=28
o.append(text(40,y+10,'Tags: [DC] in the tables marks our own design choice, not taken from any source.',12.5,MUTED,italic=True))
H=y+40
svg=svg_doc(W,H,''.join(o),defs=False).replace('<svg xmlns="http://www.w3.org/2000/svg"','<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"',1)
open('/home/claude/out/v2/8-references.svg','w').write(svg); print(H)
