# Generic app system design city. Same grammar as the agentic city.
# Products, tools and languages are equipment (not rooms). Cloud is the ground. Pillars are city rules.
# idx: the index table 2 / 2B rows whose one home is here (checked: each row has exactly one home).
AWS, AZ, TF, SRE = 'AWS', 'Azure', 'Twelve-Factor', 'Google SRE'
def R(n, src, i, run, out, method='', idx=()):
    return dict(n=n, src=src, i=i, run=run, out=out, m=method, idx=list(idx))
def F(id, n, src, rooms, idx=()):
    return dict(id=id, n=n, src=src, rooms=rooms, idx=list(idx))

CITY = dict(
 key='sd', file='atlas-sd.html', title='App system design city',
 sub='Any application. Building = a part a request passes through. Floor = an official concept. Room = an official option that executes; open it for in → runs → out. '
     'Products and languages are equipment in each building. Source in brackets. Press Play to walk one request through.',
 ground=dict(n='Cloud: Region → Availability Zone (AWS, Azure) · zone (Google Cloud)', idx=['2B·23'], rooms=[
  R('Multi-AZ deployment', AWS, 'A failure in one Availability Zone', 'Traffic moves to another zone', 'The service stays up'),
  R('Disaster recovery: Backup and restore · Pilot light · Warm standby · Multi-site active/active', AWS, 'A Region fails', 'The chosen recovery strategy runs', 'Back within the RTO, losing at most the RPO')]),
 layout=dict(n='Architecture style', idx='2B·1', src=AZ, note='The city layout: it decides how many Service buildings there are.',
  options=[('Monolith', 'Common term', 'One Service building'), ('N-tier', AZ, 'Layers: web, business, data'),
           ('Web-Queue-Worker', AZ, 'A web front end and a worker joined by a queue'), ('Microservices', AZ, 'Many small Service buildings'),
           ('Event-driven architecture', AZ, 'Producers and consumers joined by events'), ('Serverless (AWS Lambda)', AWS, 'Functions run on demand')]),
 roadprops=[dict(n='Protocol: REST · gRPC · GraphQL', idx=['2B·3'], src='Common terms'),
            dict(n='Synchronous request-reply · Asynchronous Request-Reply (Azure)', idx=['2·8', '2B·2'], src=AZ),
            dict(n='Service discovery (AWS Cloud Map)', idx=['2B·4'], src=AWS),
            dict(n='Backing services: attached resources, swapped by config (Twelve-Factor IV)', idx=['2·11'], src=TF),
            dict(n='Service mesh (option): mutual TLS, retries and traffic shifting between services, in sidecar proxies (Istio, Linkerd)', idx=[], src='CNCF, Azure')],
 rules=[dict(id='P1', n='Operational excellence', src=AWS, applies='every building', idx=['2·15', '2·16'], note='Includes Config (Twelve-Factor III) and Build, release, run (Twelve-Factor V)'),
        dict(id='P2', n='Security', src=AWS, applies='every building', idx=['2·18'], note='Tenant isolation: silo, pool or bridge model (AWS SaaS Lens). Least privilege, encryption, AI risk management (NIST AI RMF)'),
        dict(id='P3', n='Reliability', src=AWS, applies='every building', idx=['2·17'], note='Recovery strategies live on the ground'),
        dict(id='P4', n='Performance efficiency', src=AWS, applies='every building', idx=[], note='Scaling rooms live in the Service building'),
        dict(id='P5', n='Cost optimization', src=AWS, applies='every building', idx=['2·19'], note=''),
        dict(id='P6', n='Sustainability', src=AWS, applies='every building', idx=['2·20'], note='')],
 buildings=[
  dict(id='B1', n='Client', col='#F2A7C3', pos=(0, 0), equip='Web: React, Angular, Vue.js, Next.js | Mobile: Swift (iOS), Kotlin (Android), React Native, Flutter | Other: CLI', floors=[
   F('client', 'Client', 'Common term', [
    R('Web app · Mobile app · CLI', 'Common terms', 'A user action', 'The request is sent', 'The response is shown'),
    R('Retries with exponential backoff and jitter', AWS, 'A failed call', 'Wait, then retry', 'Success, or give up')], idx=['2·1'])]),
  dict(id='B2', n='Edge', col='#FDBA74', pos=(1, 0), equip='AWS: Amazon Route 53, Amazon CloudFront, AWS WAF | Azure: Azure DNS, Azure Front Door, Azure Web Application Firewall | Google Cloud: Cloud DNS, Cloud CDN, Google Cloud Armor | Self-managed or other: BIND (DNS), NGINX as a caching proxy, ModSecurity (WAF), Cloudflare, Cloudflare Workers, Vercel, Netlify', floors=[
   F('dns', 'DNS', AWS, [
    R('Routing policies: Simple · Weighted · Latency · Failover · Geolocation', AWS, 'A domain name', 'The policy picks an endpoint', 'An IP address')]),
   F('cdn', 'Content delivery network (CDN)', AWS, [
    R('Edge locations · Origin · Cache behaviors', AWS, 'A request for content', 'Served from the edge, or fetched from the origin', 'The content')])]),
  dict(id='B3', n='Load balancer', col='#7DD3FC', pos=(2, 0), equip='AWS: Elastic Load Balancing: Application Load Balancer (Layer 7), Network Load Balancer (Layer 4) | Azure: Azure Application Gateway (Layer 7), Azure Load Balancer (Layer 4) | Google Cloud: Cloud Load Balancing (Layer 7 and Layer 4) | Self-managed or other: NGINX, HAProxy, Envoy', floors=[
   F('l7', 'Layer 7 load balancing', AWS, [
    R('Round robin · Least outstanding requests', AWS, 'A request', 'The algorithm picks a target', 'A healthy instance')], idx=['2·2']),
   F('l4', 'Layer 4 load balancing', AWS, [
    R('Flow hash', AWS, 'A connection', 'Hashed to a target', 'A target')]),
   F('hc', 'Health checks', AWS, [
    R('Health checks', AWS, 'A probe', 'The target answers, or not', 'Unhealthy targets removed')])]),
  dict(id='B4', n='API gateway', col='#F5B942', pos=(3, 0), equip='AWS: Amazon API Gateway | Azure: Azure API Management | Google Cloud: Apigee, API Gateway | Self-managed or other: Kong, NGINX, Envoy, or a gateway service you build yourself | AI gateway: Azure API Management AI gateway (Azure) · Apigee LLM token and semantic caching policies (Google Cloud) · Guidance for Multi-Provider Generative AI Gateway on AWS (AWS) · LiteLLM proxy (self-managed)', floors=[
   F('groute', 'Gateway Routing', AZ, [
    R('Route by path or header', AZ, 'A request', 'Matched to a route', 'The right service')], idx=['2·3']),
   F('goff', 'Gateway Offloading', AZ, [
    R('TLS termination', AZ, 'An encrypted request', 'Decrypted at the gateway', 'A plain request inside'),
    R('Authentication', AZ, 'A token', 'Validated with the Identity provider', 'An identity, or 401'),
    R('Throttling (Azure, AWS)', f'{AZ}, {AWS}', 'A request', 'Counted against the caller\'s limit (the client-side counterpart is the Rate Limiting pattern, Azure)', 'Allow, or 429', 'Token bucket (AWS) · Leaky bucket · Fixed window · Sliding window', idx=['2·5', '2B·20']),
    R('API caching', AWS, 'A repeat request', 'Served from the gateway cache', 'A fast response')]),
   F('gk', 'Gatekeeper', AZ, [
R('Gatekeeper', AZ, 'A request', 'Validated against schema and policy', 'A clean request, or 400', idx=['2·6'])]),
   F('aigw', 'AI gateway', 'Azure, Google Cloud, AWS', [
    R('Token rate limiting and quotas', AZ, 'A model call from a team', 'Tokens counted against the team quota', 'Allowed, or 429'),
    R('Semantic caching', AZ, 'A prompt similar to an earlier one', 'Answered from the semantic cache', 'A cached response, no model call'),
    R('Load balancer · Circuit breaker', AZ, 'A model call', 'Spread across model endpoints; a failing endpoint is skipped', 'A healthy model endpoint'),
    R('Token metrics (emit token metric policy)', AZ, 'Each model call', 'Token use recorded per team and model', 'Cost and usage per team')]),
   F('gagg', 'Gateway Aggregation', AZ, [
    R('Aggregate calls', AZ, 'One client request', 'Fans out to several services', 'One combined response')])]),
  dict(id='B5', n='Identity provider', col='#FCA5A5', pos=(3, -1.35), equip='AWS: Amazon Cognito, AWS IAM, AWS Secrets Manager | Azure: Microsoft Entra ID, Azure Key Vault | Google Cloud: Identity Platform, Identity and Access Management (IAM), Secret Manager | Self-managed or other: Keycloak, Okta, Auth0, Clerk, HashiCorp Vault', floors=[
   F('authn', 'Authentication', 'OpenID Foundation', [
    R('Federated Identity (Azure) · OpenID Connect', f'{AZ}, OpenID Foundation', 'Credentials', 'Verified by the identity provider', 'An ID token')], idx=['2·4']),
   F('authz', 'Delegated authorization', 'IETF', [
    R('OAuth 2.0 · scopes · least privilege', f'IETF, {AWS}', 'A grant', 'Checked against the scopes', 'An access token with scopes')], idx=['2B·24'])]),
  dict(id='B6', n='Service', col='#8B7CF6', pos=(4.4, 0), big=True, equip='Languages: Node.js, Python, Java, Go | AWS: AWS Lambda, AWS Fargate, Amazon ECS, Amazon EKS | Azure: Azure Functions, Azure Container Apps, Azure Kubernetes Service (AKS) | Google Cloud: Cloud Run, Cloud Run functions, Google Kubernetes Engine (GKE) | Self-managed or other: Kubernetes (NGINX Ingress, Karpenter, KEDA), virtual machines, Temporal (durable workflows) | SaaS backing services: Stripe (payments), Twilio (messaging)', floors=[
   F('stateless', 'Stateless processes', TF, [
    R('Processes (VI) · Disposability (IX)', TF, 'A request', 'Handled with no local state; starts fast, stops cleanly', 'A response; any instance can serve it')], idx=['2·7']),
   F('resil', 'Resilience patterns', f'{AZ}, {AWS}', [
    R('Timeouts', 'AWS Builders\' Library', 'A call', 'Waits up to a limit', 'A result, or a timeout'),
    R('Retry (Azure) · backoff with jitter (AWS)', f'{AZ}, {AWS}', 'A transient error', 'Retried after a growing, random wait', 'Success, or failure', idx=['2B·21']),
    R('Circuit Breaker', AZ, 'Repeated failures', 'The circuit opens', 'Fail fast until the service recovers'),
    R('Bulkhead', AZ, 'Load', 'Isolated pools of resources', 'One failure is contained'),
    R('Idempotency', 'AWS Builders\' Library', 'A repeated request', 'Deduplicated by an idempotency key', 'One effect', idx=['2B·8'])], idx=['2·12']),
   F('scale', 'Scaling', AWS, [
    R('Horizontal scaling · Auto Scaling', AWS, 'A load metric', 'Instances added or removed', 'Capacity matches load', idx=['2B·22']),
    R('Vertical scaling', AWS, 'Load', 'A bigger instance', 'More capacity')], idx=['2·13'])]),
  dict(id='B7', n='Cache', col='#5EEAD4', pos=(5.8, -1.35), equip='AWS: Amazon ElastiCache | Azure: Azure Managed Redis | Google Cloud: Memorystore | Self-managed or other: Redis, Valkey, Memcached', floors=[
   F('cstrat', 'Caching strategy', f'{AWS}, {AZ}', [
    R('Cache-Aside (Azure) · Lazy loading (AWS)', f'{AZ}, {AWS}', 'A read', 'On a miss, load from the database and fill the cache', 'The data'),
    R('Write-through', AWS, 'A write', 'Cache and database updated together', 'A consistent cache'),
    R('Adding TTL · eviction', AWS, 'An entry ages', 'Expired, or evicted (LRU)', 'Fresh data on the next read')], idx=['2·9', '2B·19'])]),
  dict(id='B8', n='Messaging', col='#FDE68A', pos=(5.8, 1.45), equip='AWS: Amazon SQS (queue), Amazon SNS (pub/sub), Amazon Kinesis Data Streams and Amazon MSK (streaming), Amazon MQ (managed ActiveMQ and RabbitMQ) | Azure: Azure Service Bus (queues and topics), Azure Event Hubs (streaming) | Google Cloud: Cloud Tasks (queue), Pub/Sub (pub/sub), Google Cloud Managed Service for Apache Kafka (streaming) | Self-managed or other: RabbitMQ, Apache Kafka', floors=[
   F('mq', 'Message queue', AWS, [
    R('Competing Consumers', AZ, 'A message', 'One of many consumers takes it', 'Processed once'),
    R('Queue-Based Load Leveling · Priority Queue', AZ, 'A burst of work', 'Buffered; high priority first', 'A steady load', idx=['2B·11']),
    R('Dead-letter queue', AWS, 'A message that keeps failing', 'Moved aside', 'Inspected later', idx=['2B·9'])], idx=['2B·5']),
   F('pubsub', 'Publish-subscribe', f'{AWS}, {AZ}', [
    R('Fan-out', AWS, 'An event', 'Copied to every subscriber', 'Many consumers act on it')], idx=['2B·6']),
   F('stream', 'Event streaming', f'Apache Kafka, {AWS}', [
    R('Partitions · consumer offsets', 'Apache Kafka', 'Events', 'Appended to an ordered log per partition', 'A replayable stream')], idx=['2B·7']),
   F('deliv', 'Delivery semantics', AWS, [
    R('At-least-once (SQS standard) · Exactly-once processing (SQS FIFO)', AWS, 'A message', 'Delivered under a guarantee', 'Duplicates handled by Idempotency')]),
   F('dtx', 'Distributed transactions', f'{AWS}, {AZ}', [
    R('Transactional outbox (AWS)', AWS, 'A business change', 'The event is saved in the same transaction as the data, then published', 'Data and event never disagree')], idx=['2B·10'])]),
  dict(id='B9', n='Database', col='#93C5FD', pos=(7.2, 0), equip='AWS: Amazon RDS, Amazon Aurora, Amazon DynamoDB | Azure: Azure SQL Database, Azure Database for PostgreSQL, Azure Cosmos DB | Google Cloud: Cloud SQL, AlloyDB for PostgreSQL, Spanner, Firestore, Bigtable | Self-managed or other: PostgreSQL, MySQL, MongoDB, Apache Cassandra', floors=[
   F('model', 'Data model', AWS, [
    R('Relational (SQL, ACID) · NoSQL: key-value, document', AWS, 'Data', 'Stored in the chosen model', 'Queries that fit it')], idx=['2B·12']),
   F('repl', 'Replication', AWS, [
    R('Read replicas · Multi-AZ', AWS, 'Writes', 'Copied to other nodes', 'Read scale and failover')], idx=['2B·13']),
   F('part', 'Partitioning', f'{AZ}, {AWS}', [
    R('Sharding (Azure) · Partition key (DynamoDB)', f'{AZ}, {AWS}', 'Data', 'Split by a key', 'Load spread across partitions')], idx=['2B·14']),
   F('cons', 'Consistency', 'Brewer, Abadi', [
    R('CAP theorem · PACELC · strongly vs eventually consistent reads (DynamoDB)', f'Brewer, Abadi, {AWS}', 'A read during a partition, or in normal running', 'Consistency traded against availability, or latency', 'The chosen guarantee')], idx=['2·10', '2B·15']),
   F('consensus', 'Consensus', AZ, [
    R('Leader Election (Azure) · Raft', f'{AZ}, Raft', 'Nodes', 'Elect one leader', 'One writer at a time')], idx=['2B·16'])]),
  dict(id='B10', n='Object storage', col='#D9F99D', pos=(7.2, 1.45), equip='AWS: Amazon S3 | Azure: Azure Blob Storage | Google Cloud: Cloud Storage | Self-managed or other: MinIO, Ceph', floors=[
   F('obj', 'Objects', AWS, [
    R('Buckets · Versioning · Presigned URLs', AWS, 'A file', 'Stored under a key', 'A durable object, with time-limited access')]),
   F('life', 'Lifecycle', f'{AWS}, {AZ}', [
    R('Storage classes · Lifecycle rules (AWS) · Access tiers (Azure)', f'{AWS}, {AZ}', 'An object ages', 'Moved to a cheaper class', 'Lower cost')])]),
  dict(id='B11', n='Search index', col='#FBCFE8', pos=(8.6, 0), equip='AWS: Amazon OpenSearch Service | Azure: Azure AI Search | Google Cloud: Agent Search (formerly Vertex AI Search), Agent Retrieval (formerly Vector Search 2.0) | Self-managed: OpenSearch, Elasticsearch, pgvector (PostgreSQL), Qdrant, Weaviate | SaaS: Elastic Cloud, Pinecone, Weaviate Cloud', floors=[
   F('index', 'Indexing', AWS, [
    R('Inverted index', 'Common term (OpenSearch, Elasticsearch)', 'Documents', 'Tokenized and indexed', 'Searchable data')], idx=['2B·17']),
   F('query', 'Query', AWS, [
    R('Full-text search · Vector search', AWS, 'A query', 'Ranked matching', 'Results')])]),
  dict(id='B12', n='Data processing', col='#A5B4FC', pos=(8.6, 1.45), equip='AWS: AWS Glue, Amazon EMR, Amazon Managed Service for Apache Flink, Amazon Redshift, AWS Lake Formation | Azure: Azure Data Factory, Azure Databricks, Microsoft Fabric, Azure Synapse Analytics | Google Cloud: Dataflow, Dataproc, BigQuery | Self-managed: Apache Spark, Apache Flink, Apache Airflow | SaaS: Databricks, Snowflake', floors=[
   F('batch', 'Batch processing', AWS, [
    R('Scheduled jobs (ETL)', AWS, 'A stored dataset', 'Transformed in bulk', 'A new dataset')], idx=['2B·18']),
   F('streamp', 'Stream processing', AWS, [
    R('Windowed processing', 'Apache Flink', 'An event stream', 'Processed continuously, window by window', 'Live results')])]),
  dict(id='B13', n='Observability', col='#3DDC97', pos=(4.4, -2.7), off=True, equip='OpenTelemetry (CNCF) | AWS: Amazon CloudWatch, AWS X-Ray | Azure: Azure Monitor, Application Insights | Google Cloud: Cloud Monitoring, Cloud Logging, Cloud Trace | Self-managed: Prometheus, Grafana (with Loki and Tempo), Jaeger, Elastic (ELK) | SaaS: Dynatrace, Datadog, New Relic, Splunk | LLM observability: LangSmith, Langfuse, Arize Phoenix | IT service management: ServiceNow, Jira Service Management, PagerDuty', floors=[
   F('signals', 'Signals (OpenTelemetry)', 'CNCF', [
    R('Traces · Metrics · Logs', 'OpenTelemetry', 'Telemetry from every building', 'Collected and exported', 'Stored signals')], idx=['2·14']),
   F('targets', 'Reliability targets', SRE, [
    R('SLI · SLO · Error budget', SRE, 'Signals', 'Measured against the target', 'An alert, or budget burn')]),
   F('health', 'Health', AZ, [
    R('Health Endpoint Monitoring', AZ, 'A probe', 'The endpoint reports its status', 'An alert')]),
   F('aiperf', 'LLM latency', 'Anthropic', [
    R('Time to first token (TTFT) · baseline latency', 'Anthropic', 'Each model call', 'Time to the first token, and to the full response, recorded', 'Latency per model and step')])])],
 roads=[dict(f='B1', t='B2', l='Request (HTTPS)', k='flow', n=1), dict(f='B2', t='B3', l='Request to the origin', k='flow', n=2),
        dict(f='B3', t='B4', l='Request to a healthy gateway', k='flow', n=3), dict(f='B4', t='B5', l='Token check', k='call'),
        dict(f='B4', t='B6', l='Routed request (REST or gRPC)', k='flow', n=4), dict(f='B6', t='B7', l='Read, cache first', k='call'),
        dict(f='B6', t='B9', l='Read or write', k='flow', n=5), dict(f='B6', t='B8', l='Async message or event', k='call'),
        dict(f='B6', t='B10', l='Files', k='call'), dict(f='B9', t='B11', l='Index for search', k='call'), dict(f='B12', t='B11', l='Ingestion: documents chunked and embedded into the index', k='call'), dict(f='B6', t='B11', l='Search query', k='call'),
        dict(f='B8', t='B12', l='Events to process', k='call'), dict(f='B6', t='B13', l='Telemetry (every building sends; one road drawn)', k='telemetry')],
 order_note='The request path order is our framework; every name on it is official.',
)
W = [('B1', 'client', 'Web app'), ('B2', 'dns', 'Routing policies'), ('B2', 'cdn', 'Edge locations'), ('B3', 'hc', 'Health checks'), ('B3', 'l7', 'Round robin'),
     ('B4', 'goff', 'TLS'), ('B4', 'goff', 'Authentication'), ('B5', 'authn', 'Federated'), ('B5', 'authz', 'OAuth'), ('B4', 'goff', 'Throttling'), ('B4', 'gk', 'Gatekeeper'),
     ('B4', 'groute', 'Route by'), ('B6', 'stateless', 'Processes'), ('B6', 'resil', 'Timeouts'), ('B7', 'cstrat', 'Cache-Aside'), ('B9', 'part', 'Sharding'),
     ('B9', 'cons', 'CAP'), ('B9', 'repl', 'Read replicas'), ('B7', 'cstrat', 'Write-through'), ('B6', 'resil', 'Retry'), ('B6', 'resil', 'Idempotency'),
     ('B8', 'dtx', 'Transactional'), ('B8', 'mq', 'Competing'), ('B8', 'deliv', 'At-least-once'), ('B10', 'obj', 'Buckets'), ('B9', 'model', 'Relational'), ('B11', 'index', 'Inverted'),
     ('B6', 'scale', 'Horizontal'), ('B13', 'signals', 'Traces'), ('B13', 'targets', 'SLI'), ('B4', 'groute', 'Route by'), ('B1', 'client', 'Web app')]
CITY['walk'] = [dict(b=b, f=f, r=r) for b, f, r in W]
