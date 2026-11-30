# The Atlas Story: Business Problem to Decision

Nov 30, 2026 · @Rajender

## How to read the cities

Five 3D views, one grammar. Learn it once and every view reads the same way.

| Level | Means | Example |
| --- | --- | --- |
| **City** | One system for one business problem | An app with an agent inside it |
| **Building** | A part that runs | API gateway, Agent, Database |
| **Floor** | An official concept (one index row) | 1·9 Tools, Caching strategy |
| **Room** | An official option that executes: in → runs → out | Poka-yoke your tools, Cache-Aside |
| **Road** | What one building hands to the next | "Routed request", "Model call" |
| **City rules** | Concepts that apply to every building | X1 to X4, the AWS Well-Architected pillars |
| **Equipment** | The products a building is built with | Amazon API Gateway, Redis, LangGraph |

Each room is tagged **Always**, **Only if** a condition holds, or an **Alternative** to another room. Colour shows the component: violet shades are agentic, blue shades are app system design, pink is operate and govern, orange is the Environment. On floors, teal is cloud, yellow is programming languages, lime is models and the agent ecosystem.

City, building, floor, room, road and equipment are our labels. Every name on them is official, with its source in brackets.

**The example used in every chapter.** A user asks the system a question. The answer needs live data and documents, and any change it proposes needs a person's approval. That is the business problem at the start; the decision a person makes is the end.

## Chapter 1: 2 Agentic city

**What it shows:** the agent, as 7 buildings plus its Environment, with Delivery and Architecture practice beside it.

- **The road:** T · Trigger and interface → Guardrails (1·1) → Routing (1·2) → Agent → Evaluator (1·12) → Guardrails again (1·13) → Human (1·14).
- **T · Trigger and interface:** a command or discussion with the user (official), plus event and scheduled triggers (our labels).
- **The Agent building** holds the loop: 1·3 Instructions, 1·4 Context engineering, 1·5 Selecting your models, 1·8 Agents, 1·9 Tools, 1·10 Retrieval (classic RAG, hybrid strategy, agentic search, just in time, chunking, Contextual Retrieval, reranking, retrieval evals), 1·11 Memory (including a memory tool across sessions).
- **The Augmented LLM building (1·6)** is shared: Guardrails, Routing, Agent and Evaluator all call it. Its Model API features floor holds prompt caching, the Message Batches API and structured outputs.
- **The Environment** is where tools read and act: data through MCP Resources, actions through MCP Tools.
- **Roads that matter:** the Evaluator sends feedback back to the Agent; an action tool goes to Human for approval *before* it runs.
- **City rules:** 1·7 Orchestration is the road layout (single agent, Manager, Decentralized), X1 Evals, X2 Writing effective tools, X3 Stopping conditions, X4 OWASP and MCP security.
- **Interview line:** "An agent is an augmented LLM in a loop with its environment, wrapped in guardrails, an evaluator and a human."

## Chapter 2: 3 App city

**What it shows:** the application a request passes through, as 14 buildings (the 13 on the request path plus Network), with Delivery and Architecture practice beside them.

- **The road:** Client → Edge → Load balancer → API gateway (with the Identity provider) → Service → Database.
- **Beside the road:** Cache, Messaging, Object storage, Search index, Data processing, and Observability, which receives telemetry from every building.
- **Network:** virtual network and subnets, private endpoints, security groups and network policies, NAT and the egress allow-list, hybrid connectivity.
- **API gateway floors:** Gateway Routing, Gateway Offloading (TLS, authentication, Throttling), Gatekeeper, the AI gateway, Gateway Aggregation and API design (versioning, pagination, OpenAPI, webhooks).
- **Data floors:** data patterns (CQRS, Event Sourcing, Materialized View), data governance (catalog, change data capture, residency) and analytics storage (warehouse, lake, lakehouse).
- **Observability floors:** golden signals, SLOs, LLM latency, cost, and IT service management (incident, change enablement, CMDB).
- **The ingestion road:** Data processing → Search index, where documents are chunked and embedded before any request.
- **The ground:** Region and Availability Zone, with the disaster recovery strategies.
- **Layout switch:** Architecture style (Monolith, N-tier, Web-Queue-Worker, Microservices, Event-driven, Serverless).
- **Roads carry:** the protocol (REST, gRPC, GraphQL), synchronous or asynchronous, service discovery, backing services.
- **City rules:** the six AWS Well-Architected pillars. Tenant isolation (silo, pool or bridge, AWS SaaS Lens) sits under Security.
- **Interview line:** "Every request walks the same path; each building owns its concepts once, and the pillars apply everywhere."

## Chapter 3: 4 Side by side

**What it shows:** the two cities as districts, joined by real roads.

- **Service → T:** the Service starts an agent run.
- **Agent → Cache, Database, Search index, Object storage, Messaging:** the agent's Environment is the app's own data buildings.
- **Augmented LLM → API gateway:** model calls go through the AI gateway (token rate limiting and quotas, semantic caching, load balancer and circuit breaker, token metrics).
- **Agent → Database:** long-term memory is stored outside the context.
- **Human → Client:** the decision goes back to the user.
- **Interview line:** "The agent is not a separate product; it runs inside the app and uses the app's data and gateway."

## Chapter 4: 1 One city, all concepts

**What it shows:** every concept from index tables 1, 2, 2B, 4, 5 and 6 in one city, each with exactly one home, plus the concepts in index table 8 (beyond tables 1 to 6).

- **One road, in request order:** Client → Edge → Load balancer → API gateway → Service → T → Guardrails → Routing → Agent → Evaluator → Guardrails → Human → Client.
- **Each component keeps its colour** from its own city, so you see agentic and app parts building the system together.
- **Floors by category inside each building:** a teal Cloud services floor at the base (AWS · Azure · Google Cloud), yellow languages in Service, lime models in the Augmented LLM, the lime agent ecosystem in the Agent.
- **Delivery building:** CI/CD; build, release, run; dev/prod parity; GitOps; infrastructure as code; container images; security scanning; feature toggles; least privilege; testing (including load and chaos); evals as the release gate; model lifecycle with fine-tuning and model serving; prompt versioning.
- **Architecture practice building:** requirements (ISO/IEC 25010) and back-of-the-envelope estimation; the C4 model, ATAM, ADRs and the Well-Architected review; TOGAF ADM, ArchiMate and the cloud adoption frameworks; landing zones and policy as code.
- **Client floors:** web frameworks (React, Angular, Vue.js, Next.js) and mobile (native, cross-platform).
- **Production feedback road:** Observability → Delivery, where production monitoring and user feedback become new eval tasks.
- **Interview questions:** each room lists the interview questions it answers. A question with no room fails the build.
- **Interview line:** "Design it from the request inward: the app path, the agent inside it, the data it reads, the people who decide, the signals that improve it."

## Chapter 5: 5 One building

**What it shows:** the same system as one tower, fully integrated.

- Every floor of the one city, stacked in request order from Client at the bottom to Delivery and Architecture practice at the top.
- Each floor reads "Component · Floor" and keeps its component colour.
- Play climbs the tower room by room with one request.
- **Interview line:** "One request, top to bottom: every concept it touches, in the order it touches them."

## In the index

- **Atlas catalogue: every room** lists every room of the one city with its source, when, in → runs → out, why and examples. It is generated from the atlas, so the two always match.
- **Table 8 · Concepts beyond tables 1 to 6** lists the concepts added after the first six tables.

## How to use them

1. **Learn the parts:** 2 Agentic city, then 3 App city.
2. **Learn the joins:** 4 Side by side.
3. **Learn the whole:** 1 One city, then 5 One building.
4. **Practise:** press Play and say each room out loud: what goes in, what runs, what comes out, and why.

## The one-minute interview version

> Requirements and an estimate come first; the decisions are recorded. A request enters through the Client, Edge, Load balancer and API gateway, inside a private network, and the Service starts an agent run. Guardrails screen it, Routing sends it down the right path, and the Agent loops: Instructions, Context engineering and the chosen model prepare each turn, every model call goes through the Augmented LLM, and Tools, Retrieval and Memory reach the app's own data. The Evaluator keeps only claims with evidence, Guardrails check the output, and a person decides. Observability watches every building, Delivery ships every change behind evals, and the Well-Architected pillars and X1 to X4 apply everywhere.

Say it once in order, then go deep on whichever building the interviewer picks.
