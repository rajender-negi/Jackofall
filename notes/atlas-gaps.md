# Atlas and index: what is still missing

Updated 1 Dec 2026. A list to think about later.

**Done on 1 Dec:** on/off switches in every atlas view. Five families with official technology names (Agentic AI: OpenAI's agent guide plus Anthropic's context engineering and evals; App system design, Data, Operate: AWS product categories, AWS Well-Architected, OpenTelemetry, FinOps Foundation; Cloud (AWS)). Off turns rooms dark but keeps them in place; Cloud (AWS) off darkens the ground and switches each room's "Runs on" from the AWS service to the default technology. Connector types (calls and data, approval, feedback, telemetry) switch separately; the request path always shows; tapping a building fades every connector not touching it. Audit: API design and five more rooms moved to index only; the Integration floor split (Responses floor for streaming); Harmlessness screens folded into the safety classifier note; model-call roads merged into one; triggers renamed to official names (Event-driven architecture style, Kubernetes CronJob).

**Open:** visitor analytics and an admin page (GoatCounter, Cloudflare Web Analytics, or a custom AWS Lambda + DynamoDB counter); waiting on the owner's choice.

**Removed on 30 Nov (to keep the atlas simple):** the Network building (virtual network and subnets, private endpoints, security groups and network policies, NAT and egress allow-list, hybrid connectivity). Its rooms and examples are still in tools/city3/extra.py (NET) if wanted later. Delivery and Architecture practice now appear only in views 1, 4 and 5.

**Done on 30 Nov (evening):** section 1 is covered by index table 8 (generated from the atlas); section 4 (stories and Claude Docs) is updated; from section 7, the build code is saved in tools/, the three build checks exist, and the Architecture practice building covers requirements, estimation, C4, ATAM, ADRs, TOGAF, ArchiMate, cloud adoption frameworks, landing zones and policy as code. An independent review (Opus) was run and its findings fixed.

Still open from the review: Node.js 22 is in maintenance (not checked); "request coalescing" not confirmed at AWS (removed from the room name); MCP Registry status; whether the EU AI Act Annex III date is final in the Official Journal; the Agentic Design Story keeps its own checkout-incident case.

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

## 6. Open questions

- Do room names now show on iPhone (build stamp check)?
- The 5 BCG Enterprise Architect gap questions
- Should each room get a one-line "What it is" definition?
- Mac memory: city 1 uses about 615 MB of canvas textures at full quality; fine on most Macs, may be heavy on older ones

## 7. Found on a second pass

Risks in how the site is built:
- The build code is not in any repository: city3 (specs, learner text, examples, the 3D engine), viz (index tables), wfcheck.py, site.js, roomcat.py, splice.py, headtags.py, and the towers data. It lives only in a temporary session folder and is lost when the session ends. Save it somewhere durable (a private repo, or a tools/ folder here once checked for anything private).
- The official-name check runs before the 30 Nov extension rooms (extra.py) are added, so those rooms are not checked against index options.
- examples.py matches by name prefix; a short key (for example "Graph", "Voting", "Python") could attach the wrong example to a new room. Add a check that each room's example key is the intended one.
- Table 1 now says "each option is a room in the atlas"; add a build check that proves it.

Interview topics not covered yet:
- How to run a system design interview: functional vs non-functional requirements, back-of-the-envelope capacity estimation, trade-off framing
- Enterprise architecture (relevant to the BCG Enterprise Architect role): TOGAF, ArchiMate, the C4 model, architecture decision records (ADRs), cloud adoption frameworks (AWS CAF, Azure CAF), landing zones (AWS Control Tower, Azure landing zones), policy as code (OPA, Azure Policy, AWS SCPs)
- Agentic: reasoning models and extended thinking; planning patterns (ReAct, plan-and-execute, reflection); handoffs, supervisor and swarm multi-agent styles; memory types (semantic, episodic, procedural, as LangGraph names them); long context vs RAG trade-off
- Guardrail products as equipment: Amazon Bedrock Guardrails, Azure AI Content Safety, Google Model Armor, NVIDIA NeMo Guardrails, Llama Guard; Spotlighting (Microsoft) for indirect prompt injection
- RAG internals: embedding model choice, vector index types (HNSW, IVF), similarity metrics, quantization
- LLM serving: KV cache, quantization, distillation, speculative decoding
- Responsible AI: bias and fairness, explainability, content provenance (C2PA)
- Data stores: database indexes (B-tree, LSM tree), quorum reads and writes (N, R, W), two-phase commit, distributed locks, unique ID generation, Bloom filters, data modelling and normalisation
- App patterns: Backend for Frontend (BFF), micro-frontends, cell-based architecture, load shedding, backpressure, long polling, saga choreography vs orchestration, offline sync for mobile
- Delivery: deployment strategies (blue/green, canary, rolling), trunk-based development, DORA metrics, SBOM and SLSA, artifact signing (Sigstore)
- Operate: blameless postmortems, on-call, runbooks, AIOps; workload identity (IRSA, Workload Identity Federation)
- Data: data mesh, data contracts, data quality
- Learner features: one-line "What it is" per room, quizzes or flashcards per building, accessibility of the 3D view (keyboard, screen reader)
