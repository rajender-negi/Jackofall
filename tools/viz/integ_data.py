import sys; sys.path.insert(0,'.')
ON,OFF,NX='on','off','next'
# Table 4 rows, names exactly as in table 4
CL = {
 'model':("Claude model hosting","Amazon Bedrock","Microsoft Foundry","Gemini Enterprise Agent Platform"),
 'obj':("Object storage","Amazon Simple Storage Service (Amazon S3)","Azure Blob Storage","Cloud Storage"),
 'lb':("Load balancing","Elastic Load Balancing","Azure Load Balancer","Cloud Load Balancing"),
 'gw':("API gateway","Amazon API Gateway","Azure API Management","API Gateway"),
 'redis':("Cache (Redis)","Amazon ElastiCache","Azure Managed Redis","Memorystore"),
 'queue':("Queues","Amazon SQS","Azure Service Bus","Cloud Tasks"),
 'pubsub':("Pub/sub","Amazon SNS","Azure Service Bus","Pub/Sub"),
 'wf':("Workflow orchestration","AWS Step Functions","Azure Logic Apps","Workflows"),
 'svl':("Serverless containers","AWS Fargate; Amazon ECS Express Mode","Azure Container Apps","Cloud Run"),
 'k8s':("Managed Kubernetes","Amazon EKS","Azure Kubernetes Service (AKS)","Google Kubernetes Engine (GKE)"),
 'sec':("Secrets and keys","AWS Secrets Manager; AWS KMS","Azure Key Vault","Secret Manager; Cloud KMS"),
 'iam':("Identity and access","AWS IAM","Microsoft Entra ID; Azure RBAC","Identity and Access Management (IAM)"),
 'mon':("Monitoring, logs, traces","Amazon CloudWatch","Azure Monitor; Application Insights","Cloud Monitoring; Cloud Trace"),
 'cicd':("CI/CD","AWS CodePipeline","Azure DevOps","Cloud Build"),
 'waf':("Web application firewall","AWS WAF","Azure Web Application Firewall (WAF)","Google Cloud Armor"),
 'cdn':("CDN","Amazon CloudFront","Azure Front Door","Cloud CDN"),
 'pg':("Relational (PostgreSQL)","Amazon RDS; Amazon Aurora","Azure Database for PostgreSQL","Cloud SQL; AlloyDB for PostgreSQL"),
 'vec':("Vector search","Amazon Aurora (pgvector)","Azure AI Search","AlloyDB AI"),
 'search':("Search","Amazon OpenSearch Service","Azure AI Search","Agent Search (formerly Vertex AI Search)"),
}
# per agentic layer: system design concepts (table 2 and 2B) that serve it, cloud rows, and the Everything On case. Generic: all on.
SDN = {
 '1':[("2·6 Gatekeeper (request validation)",ON),("2·4 Identity and access management",ON),("2·5 Rate Limiting and Throttling",ON),("2B·20 Rate limiting algorithm: token bucket per user",ON),("2B·24 Delegated authorization: OAuth 2.0",ON)],
 '2':[("2·3 API gateway: Gateway Routing, the same idea at the edge",ON),("2B·2 Synchronous vs asynchronous: commands by type",ON),("2B·5 Message queue: route by key",ON)],
 '3':[("2·15 Config and dependencies: prompts versioned with the code",ON),("2·16 Build, release, run",ON)],
 '4':[("2·9 Caching: cache stable data, read live data fresh",ON),("2B·19 Caching strategy: Redis cache-aside, TTL",ON),("Token efficiency: pagination, truncation [A2]",ON)],
 '5':[("2·11 Backing services: model providers",ON),("2·19 Cost optimization",ON),("2B·20 Rate limiting algorithm: spend per team",ON)],
 '6':[("2·3 API gateway: AI gateway (token limits, semantic caching, model load balancing)",ON),("2·12 Resilience patterns: Retry",ON),("2B·21 Timeouts, retries, backoff with jitter",ON)],
 '7':[("2·7 Stateless processes",ON),("2·8 Concurrency and messaging",ON),("2B·1 Architecture style: Web-Queue-Worker or event-driven",ON),("2B·5 Message queue between web and worker",ON)],
 '8':[("2·5 Rate Limiting and Throttling: turn, time and cost limits",ON),("2·12 Resilience patterns: timeouts",ON),("2B·11 Load leveling and priority",ON),("2B·9 Dead-letter queue: failed cases",ON)],
 '9':[("2·11 Backing services: Anti-Corruption Layer adapters",ON),("2·6 Gatekeeper (request validation): tool arguments",ON),("2B·3 API and protocol style: MCP (JSON-RPC), REST",ON),("2B·8 Delivery semantics and idempotency: idempotency key on refund_issue",ON),("2B·4 Service discovery",ON)],
 '10':[("2B·17 Search index: full-text and vector search",ON),("2B·18 Batch and stream processing: ingestion, chunking, embedding",ON),("2·10 Data consistency: live data read fresh",ON)],
 '11':[("2·7 Stateless processes: state in a store, not the process",ON),("2B·12 SQL vs NoSQL and ACID: case state and memory",ON),("2B·13 Replication and read replicas",ON),("2B·19 Caching strategy: Redis for session state",ON)],
 '12':[("2·11 Backing services: claims checked against the systems of record",ON),("2B·15 Consistency: CAP and PACELC: no stale proof",ON)],
 '13':[("2·18 Security and AI risk management: PII masked",ON)],
 '14':[("2·17 Reliability and recovery: the case resumes after the pause",ON),("2B·6 Publish-subscribe: notify the approver",ON),("2B·10 Transactional Outbox and Saga: refund and replacement",ON)],
 'X1':[("2·16 Build, release, run: tests and evals gate a release",ON)],
 'X2':[("2·11 Backing services: contract check on connect",ON)],
 'X3':[("2·5 Rate Limiting and Throttling",ON),("2·19 Cost optimization",ON),("2B·20 Rate limiting algorithm: token bucket",ON)],
 'X4':[("2·4 Identity and access management",ON),("2·18 Security and AI risk management",ON),("2·15 Config and dependencies: secrets in a secrets store",ON),("2B·24 Delegated authorization: OAuth 2.0 per user",ON)],
}
CLN = {
 '1':[('waf',ON),('gw',ON)], '2':[('gw',ON),('queue',ON)], '3':[('sec',ON),('cicd',ON)], '4':[('redis',ON)],
 '5':[('model',ON)], '6':[('model',ON),('gw',ON)], '7':[('svl',ON),('queue',ON),('wf',ON)], '8':[('queue',ON)],
 '9':[('k8s',ON)], '10':[('search',ON),('vec',ON)], '11':[('pg',ON),('obj',ON),('redis',ON)], '12':[], '13':[('sec',ON)],
 '14':[('pubsub',ON),('obj',ON)], 'X1':[('cicd',ON)], 'X2':[], 'X3':[('gw',ON)], 'X4':[('iam',ON),('sec',ON)],
}
APPN = {
 '1':"The card number is masked; the pasted email is screened for injection",'2':"Damage → Orders · charge and refund → Billing · policy → Policy",
 '3':"Billing playbook from the real refund SOP",'4':"Billing sees only the message and the two charges",'5':"Small model routes; capable model runs the Manager agent",
 '6':"Every call (screen, route, agent, evaluator) through one model layer",'7':"Manager agent calls Orders, Billing, Policy as tools",
 '8':"Calls Orders, then Billing; ends with submit_resolution",'9':"orders_get, payments_list, policy_search · refund_issue after approval",
 '10':"Policy chunks retrieved and reranked; live charges by agentic search",'11':"\"Charge 2 is a duplicate\" carries to the next turn; the case resumes after Rita",
 '12':"Every claim cites the charges or the policy",'13':"Card shows last four digits; policy-safe wording",'14':"Rita approves the refund above the limit",
 'X1':"Recorded cases score each release",'X2':"payments_list tested on real duplicate-charge cases",'X3':"Turn, time and cost limits per case",'X4':"refund_issue takes a charge id; large refunds need Rita",
}
PLATFORM = [  # outside the agent loop: (system design concepts, cloud key)
 ("2·1 Client",[("Web app, mobile app, CLI",ON),("Static Content Hosting",ON)],'cdn'),
 ("2·2 Load balancing",[("Load balancer with health checks",ON)],'lb'),
 ("2·3 API gateway",[("Gateway Routing, Offloading, Aggregation",ON),("AI gateway",ON)],'gw'),
 ("2·13 Performance efficiency and scaling · 2B·22 Scaling",[("Horizontal scaling",ON),("Horizontal Pod Autoscaler",ON)],'k8s'),
 ("2·14 Monitoring and SLOs",[("Traces, metrics, logs; gen_ai.* names",ON),("SLOs and error budgets",ON)],'mon'),
 ("2·17 Reliability and recovery · 2B·23 Disaster recovery: RTO and RPO",[("Multi-AZ",ON),("Backups with RTO and RPO",ON)],'obj'),
 ("2B·7 Event streaming: Apache Kafka",[("Kafka or Event Hubs for replayable events",ON)],'pubsub'),
 ("2B·14 Partitioning and sharding · 2B·16 Consensus and leader election",[("Sharding, Raft, Leader Election",ON)],None),
 ("2B·18 Batch and stream processing",[("Batch ETL, Apache Flink",ON)],None),
]
