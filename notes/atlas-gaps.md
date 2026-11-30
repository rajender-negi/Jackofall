# Atlas and index: what is still missing

Updated 30 Nov 2026. A list to think about later. Nothing here is built yet.

## 1. Index rows for concepts that live only in the atlas

These are rooms in the 3D atlas and in the generated "Atlas catalogue: every room" section, but they have no row of their own in index tables 1 to 6, so the one-home check does not cover them:

- Delivery: GitOps, Infrastructure as code, Container images and registries, Security scanning (SAST, SCA, image scanning), Feature flags, Dev/prod parity, Load testing, Chaos engineering, End-to-end and API tests
- LLMOps: Fine-tuning, Model serving (vLLM, KServe)
- FinOps: Budgets and cost anomaly alerts, Cost allocation tags
- Network building: virtual network and subnets, private endpoints, security groups and network policies, NAT and egress allow-list, hybrid connectivity
- App: API design (Versioning, Pagination, OpenAPI, Webhooks), Anti-Corruption Layer, External Configuration Store, Streaming responses (SSE, WebSocket), Graceful degradation, Deployment Stamps, Horizontal Pod Autoscaler, Thundering herd guard, Static Content Hosting
- Data: CQRS, Event Sourcing, Materialized View, Saga as its own room, synchronous vs asynchronous replication, consistent hashing, data catalog, change data capture, data residency, data warehouse, data lake, lakehouse
- Observability: Golden signals, OpenTelemetry GenAI conventions, IT service management (Incident management, Change enablement, CMDB)
- Client: web frameworks (React, Angular, Vue.js, Next.js), mobile (native, cross-platform)
- Agentic: event and scheduled triggers, model API features (prompt caching, Message Batches API, structured outputs)

## 2. Concepts not in the atlas yet

- Security: zero trust, encryption in transit and at rest as rooms, audit logs, SSO (SAML), MFA
- Multi-tenancy: silo, pool and bridge are only a note on the Security rule; no rooms
- Service mesh: only a road note; no room
- Agent interoperability: A2A is only a road note; no room
- Agent sandboxing for code execution (for example Firecracker, E2B), and computer-use and browser agents
- MCP authorization (OAuth for remote MCP servers) in more detail
- Red-teaming for prompt injection; eval tooling (for example promptfoo, Braintrust)
- ML platform: model registry, feature store, GPU autoscaling
- Data quality checks
- Multi-region active-active as its own room (today it sits inside the disaster recovery room)
- GraphQL federation

## 3. Leftovers from the RCA version

- Table 2B: a few inputs still read RCA-like (for example "Bursts of incidents")
- Table 2, row 20 Sustainability: the only option is our own "[DC]" line ("Run on demand; nothing idle"), not an official option
- Table 5: the category "Open-source RCA agents" is kept because HolmesGPT and K8sGPT are RCA agents

## 4. Stories and docs not yet updated with the 30 Nov additions

- Claude Docs: Full Agentic Story, Agentic Design Story, Atlas Story
- story/*.md and story.html

## 5. To verify against official docs

- Product names added on 30 Nov that were not each checked page by page: Twilio, Clerk, Wiz, LaunchDarkly, Pulumi, Infrastructure Manager, Cloud Deploy, Karpenter, KEDA, Temporal, Weaviate Cloud, Qdrant
- Google Cloud renames: Agent Search (formerly Vertex AI Search), Agent Retrieval (formerly Vector Search 2.0)
- Trigger room names come from AWS EventBridge terms; check if Anthropic or OpenAI name triggers

## 6. Open questions

- Do room names now show on iPhone (build stamp check)?
- The 5 BCG Enterprise Architect gap questions
- Should each room get a one-line "What it is" definition?
- Mac memory: city 1 uses about 615 MB of canvas textures at full quality; fine on most Macs, may be heavy on older ones
