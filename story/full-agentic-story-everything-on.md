# The Full Agentic Story: Everything On

Nov 29, 2026 · @Rajender

One story in which every agentic concept and every official option from index.html is switched on, in index.html order. Nothing is off. Each chapter gives the official name, what happens, why it is needed, and each option at work.

## The case

An online retailer runs a customer resolution system built with agentic AI. One evening a customer writes:

> "My order arrived broken, I was charged twice, and I want my money back. Also, what is your return policy for electronics?"

One message, four problems: a damaged item, a duplicate charge, a refund and a policy question. Some parts need only facts, some need actions that move money, and one needs a person's approval. That is why this case needs every concept.

**The cast**

How to read names in this story: the **bold** name is the official name from the source. "Our case name" is only the label this retailer gives it. In an interview, say the official name first.

| Official name | Source | Our case name | What it does here |
| --- | --- | --- | --- |
| **Triage agent** | OpenAI, Decentralized pattern (their example is named "Triage Agent") | Triage agent | Reads the message and hands each part to the right specialized agent |
| **Manager agent** | OpenAI, Manager pattern (a central "manager" agent) | Manager agent | Owns the case and calls the specialized agents as tools |
| **Specialized agents** | OpenAI, Manager pattern | Orders agent, Billing agent, Policy agent | Each handles one part of the case |
| **Evaluator** | Anthropic, Evaluator-optimizer workflow | Evaluator | Checks every answer before it leaves |
| **Human intervention** | OpenAI, Plan for human intervention | Rita, the support lead | Approves high-risk actions and takes over when failure thresholds are exceeded |
| **Data tools** | OpenAI, tool types | orders\_get, payments\_list, policy\_search | Read facts |
| **Action tools** | OpenAI, tool types | refund\_issue, replacement\_create | Change things |
| **Orchestration tools** | OpenAI, tool types | the Orders, Billing and Policy agents, called as tools | Let one agent call another |
| **Final-output tool** (defined by a specific output type) | OpenAI, exit conditions | submit\_resolution | Ends the run with a typed result |

**The road (runtime order):** T · Trigger and interface → 1·1 Guardrails: input validation → 1·2 Routing → 1·8 Agents, which calls 1·9 Tools, 1·10 Retrieval and 1·11 Memory on each turn → 1·12 Evaluator-optimizer → 1·13 Guardrails: output validation → 1·14 Human intervention. 1·3 Instructions, 1·4 Context engineering, 1·5 Selecting your models and 1·6 Augmented LLM are used inside every 1·8 turn. 1·7 Orchestration shapes the flow around every step. X1 to X4 apply across steps.

**What is official:** every concept and option name below comes from the sources at the end. No source numbers the steps: the runtime order is our framework, and each link in it rests on a source (for example, Routing "classifies an input and directs it to a specialized followup task"). Chapters follow index.html numbering, not runtime order.

## T and 1·1 Guardrails: input validation

**T · Trigger and interface.** The message arrives in the chat widget. A run starts with a case id and the customer's id. *In → out:* a customer message → a run with a case id → 1·1.

**1·1 Guardrails: input validation.** Before any agent acts, the message passes a set of checks that run side by side. *Why:* catch unsafe, off-topic or manipulative input before the agent acts. *In → out:* the request → an allowed request, or a refusal → 1·2.

Every input guardrail type is on (Tool safeguards are in 1·9; PII filter and Output validation check the output in 1·13):

- **Relevance classifier:** is this about orders, payments or policy? Yes. (A request to write a poem would be refused politely.)
- **Safety classifier:** does it try to jailbreak or inject instructions? The customer pasted text from an email; the classifier checks it holds no hidden orders.
- **Moderation:** is there hateful or abusive content? No.
- **Rules-based protections:** a blocklist, an input length limit and a regex filter run without a model. The regex masks the full card number the customer typed before any model sees it.
- **Harmlessness screens:** a lightweight model such as Claude Haiku pre-screens the input.

*Sources:* OpenAI, Guardrails; Anthropic, Mitigate jailbreaks and prompt injections (Harmlessness screens, Input validation).

## 1·2 Routing

**Story:** the message holds four needs. Routing classifies each one and sends it to the path built for it: damage to Orders, duplicate charge to Billing, refund to Billing, policy question to Policy.

- **In → out:** screened request → request on a specialized path → 1·8.
- **Why:** distinct input types are handled better by separate, specialized follow-ups.
- **Options at work:**
  - **A more traditional classification model/algorithm:** keywords such as "charged twice" route to Billing instantly, with no model call.
  - **Classification by an LLM:** the vaguer parts ("arrived broken") go to a small model that picks the path.
- **Source:** Anthropic, Workflow: Routing.

## 1·3 Instructions

**Story:** each specialized agent gets its playbook. The Billing agent's says: "1. Find both charges. 2. If they match the same order, the second is a duplicate. 3. Refund the duplicate. 4. If the amount is above the limit, ask Rita."

- **In → out:** route → system prompt for the step → used inside every 1·8 turn.
- **Why:** clear routines with a defined action per step reduce ambiguity and errors.
- **Options at work:**
  - **Use existing documents:** the playbooks were turned from the support team's real help-centre articles and SOPs.
  - **Prompt agents to break down tasks; Define clear actions:** each numbered step maps to one tool call or one message.
  - **Capture edge cases:** "if the order is older than 30 days", "if the card has expired".
  - **System prompt at the right altitude:** specific enough to guide, flexible enough to reason, without hardcoded brittle logic or vague guidance.
  - **Few-shot prompting (diverse, canonical examples):** three solved duplicate-charge cases show the expected answer.
- **Sources:** OpenAI, Configuring instructions; Anthropic, Effective context engineering.

## 1·4 Context engineering

**Story:** this customer has written to support six times this year, and tonight's chat runs long. The agents must not drown in it.

- **In → out:** instructions, history, tool results → the smallest high-signal context → used inside every 1·8 turn.
- **Why:** context is a finite attention budget; extra tokens can degrade results (context rot).
- **Options at work:**
  - **The smallest possible set of high-signal tokens:** only this order, these two charges and this policy section go in.
  - **"Just in time" context strategy:** order details are fetched when needed, not loaded up front.
  - **Tool result clearing:** once a payment lookup is summarized, the raw response is dropped.
  - **Compaction:** when the chat nears the context limit, earlier turns are summarized into a short brief.
  - **Structured note-taking:** the Manager agent keeps a case-notes file ("duplicate confirmed, refund pending approval") outside the window.
  - **Sub-agent architectures:** Orders, Billing and Policy each work in their own clean context window and return only a short result.
- **Source:** Anthropic, Effective context engineering for AI agents.

## 1·5 Selecting your models

**Story:** not every step needs the strongest model. Triage, routing and the guardrail screen run on a small, fast model. The Manager agent, which reasons across all four problems, runs on the most capable one.

- **In → out:** context and task type → a model call sized to the task → used inside every 1·8 turn.
- **Why:** balance accuracy against cost and latency for each task.
- **Options at work:**
  - **Focus on meeting your accuracy target with the best models available:** the team first built every agent on the largest model.
  - **Set up evals to establish a performance baseline:** that version's scores became the bar.
  - **Optimize for cost and latency by replacing larger models with smaller ones where possible:** triage and routing were moved to a small model only after their evals still passed.
- **Source:** OpenAI, Selecting your models.

## 1·6 Augmented LLM

**Story:** every agent in the cast is the same building block: a model given search, tools and memory. The model decides what to search, which tool to call and what to remember.

- **In → out:** model call → a model that can retrieve, call tools and keep memory → used by every model call.
- **Why:** this is the base unit every workflow and agent is built from.
- **Options at work:**
  - **An LLM enhanced with augmentations such as retrieval, tools, and memory:** used by the Triage agent, the Manager agent and each specialized agent.
  - **Generating their own search queries, selecting appropriate tools, and determining what information to retain:** no fixed script decides it.
  - **Optimizing single LLM calls with retrieval and in-context examples:** the simple policy question ("30-day returns on electronics?") is answered by one call with the right policy page. No agent is needed for that part.
- **Source:** Anthropic, Building block: The augmented LLM.

## 1·7 Orchestration

**Story:** this chapter is the shape of the whole case. Each official pattern has a job somewhere in it.

- **In → out:** the task → control flow around every step.
- **Why:** start with the simplest pattern; add complexity only when it improves results. Each pattern below earns its place.

| Pattern (official name) | Kind | Where it works in the story |
| --- | --- | --- |
| Single-agent systems | Agent (OpenAI) | The Policy agent alone answers the return-policy question in its own loop |
| Decentralized pattern (agents handing off to agents) | Multi-agent system (OpenAI) | The Triage agent hands the whole case to the Manager agent, which takes over the conversation |
| Manager pattern (agents as tools) | Multi-agent system (OpenAI) | The Manager agent calls Orders, Billing and Policy as tools and keeps control of the reply |
| Routing | Workflow (Anthropic) | Chapter 1·2: each need goes to its specialized path |
| Parallelization: sectioning | Workflow (Anthropic) | Orders, Billing and Policy work at the same time on their parts |
| Parallelization: voting | Workflow (Anthropic) | The damage photo is assessed three times; two of three must agree it is broken |
| Orchestrator-workers | Workflow (Anthropic) | For the duplicate charge, Billing decides at runtime which checks to run (card network, wallet, bank) and combines the workers' results |
| Prompt chaining | Workflow (Anthropic) | The reply is built in fixed steps: outline → draft → tone check (gate) → translate to the customer's language |
| Evaluator-optimizer | Workflow (Anthropic) | Chapter 1·12: the Evaluator checks the reply and sends it back if needed |

- **Sources:** OpenAI, Orchestration; Anthropic, Building effective agents.

## 1·8 Agents

**Story:** inside the Manager agent, the loop turns. It calls Orders, reads the result, calls Billing, reads that, then decides what to do next. Each turn it chooses from what the tools actually returned.

- **In → out:** context and tools → tool calls, then a final output → 1·12.
- **Why:** open-ended tasks need the next step chosen from ground truth each turn.
- **Options at work:**
  - **LLMs using tools based on environmental feedback in a loop:** the core of every agent here.
  - **Gain "ground truth" from the environment at each step:** no guessing about the order or the charges.
  - **A final-output tool is invoked, defined by a specific output type:** the Manager agent ends by calling `submit_resolution` with a typed result (refund, replacement, answer).
  - **The model returns a response without any tool calls:** the Policy agent ends when it replies in plain text with no tool call.
  - **Errors, or reaching a maximum number of turns:** if the payment system keeps failing, the loop stops and hands over.
  - **Autonomous agents, after extensive testing in sandboxed environments, along with the appropriate guardrails:** a replacement under a low value limit is shipped without asking anyone. It runs only in a scoped environment, with every guardrail on.
- **Sources:** Anthropic, Agents; OpenAI, run and exit conditions.

## 1·9 Tools

**Story:** the agents act through tools. Some only read, some move money, and some call other agents.

- **In → out:** tool call → high-signal results or actionable errors → back to 1·8.
- **Why:** tools are how the agent sees and acts; the interface needs the care of a UI.
- **The three tool types (OpenAI), all on:**
  - **Data tools:** `orders_get`, `payments_list`, `policy_search` read facts.
  - **Action tools:** `refund_issue`, `replacement_create` change things. They are rated high risk and gated behind human approval above a limit.
  - **Orchestration tools:** the Orders, Billing and Policy agents, exposed to the Manager agent as tools (the manager pattern).
- **Tool design options at work (Anthropic, Writing effective tools for agents):**
  - **Choosing the right tools for agents:** one `payments_list`, not five overlapping payment tools.
  - **Namespacing your tools:** `orders_*`, `payments_*`, `policy_*`. Returning meaningful context from your tools: names and ids a model can use, not raw internal codes.
  - **Optimizing tool responses for token efficiency:** pagination, filtering and truncation, so a lookup returns only the two relevant charges.
  - **Error responses with specific and actionable improvements (part of Optimizing tool responses for token efficiency):** "order id must look like ORD-123456".
  - **Poka-yoke your tools:** `refund_issue` takes a charge id, never a free amount, so it cannot refund more than was paid. Prompt-engineering your tool descriptions: each description says when to use the tool and gives an example input.
  - **Tool safeguards:** every tool has a risk rating (low for data tools, high for action tools) that decides when a person must approve.
- **Sources:** OpenAI, Defining tools; Anthropic, Writing effective tools for agents.

## 1·10 Retrieval

**Story:** three kinds of knowledge are needed: the return policy (a document set), the customer's order and payment data (live systems), and similar past cases (a history store). Each is retrieved in the way that suits it.

- **In → out:** query from the agent → context loaded at runtime → back to 1·4.
- **Why:** ground answers in current data instead of model memory.
- **Options at work:**
  - **Embedding-based pre-inference time retrieval (classic RAG):** the policy pages are split into chunks, embedded and stored in a vector index. Before the Policy agent answers, the top matching chunks for "electronics return policy" are loaded into its context.
  - **Hybrid strategy:** the core policy summary is loaded up front, then the agent explores for details.
  - **Chunking:** at ingestion, before any customer writes, the policy pages are broken into chunks of a few hundred tokens.
  - **Contextual Retrieval: Contextual Embeddings and Contextual BM25, combined by rank fusion:** each chunk carries a line of context ("from the electronics return policy, section 3"). Embeddings find chunks by meaning; BM25 finds exact terms such as "30-day" or an order id. The two result lists are merged.
  - **Reranking:** a reranking model scores the top 150 candidate chunks against the question and keeps the top 20 for the Policy agent.
  - **Retrieval evals:** a test set of policy questions with known answers measures recall@20 (how often the right chunk is in the top 20; the top-20-chunk retrieval failure rate is 1 minus recall@20), so a wrong answer can be traced to retrieval or to the model.
  - **Agentic search: generating their own search queries:** the Billing agent writes its own query for charges on this card in the last 48 hours.
  - **"Just in time": lightweight identifiers (file paths, stored queries, web links):** the agent keeps only order ids and file paths, and loads the full record when it needs it.
- **Why several:** classic RAG is fast for stable documents but can go stale. Agentic search suits live data. Hybrid balances both. Contextual Retrieval and reranking make document retrieval precise; retrieval evals prove it.
- **Sources:** Anthropic, the augmented LLM (retrieval); Effective context engineering.

## 1·11 Memory

**Story:** the case takes two days, because the refund waits for Rita's approval and the replacement ships later. The agents must remember across that gap and across conversations.

- **In → out:** results, plans, decisions → state carried to the next step → back to 1·8.
- **Why:** the agent decides what to retain so the work stays coherent.
- **Options at work:**
  - **Memory (an augmentation of the LLM):** what the Manager agent learned this turn ("charge 2 is a duplicate").
  - **Pause for human feedback at checkpoints:** the run pauses while waiting for Rita and resumes exactly where it stopped.
  - **Structured note-taking, or agentic memory:** the case-notes file outside the context window, updated after each step.
  - **A memory tool:** next month, when the customer writes again, the agent recalls "had a damaged item and a duplicate charge in November" and their preferred language.
- **Sources:** Anthropic, the augmented LLM (memory); Effective context engineering.

## 1·12 Evaluator-optimizer

**Story:** before the reply goes out, the Evaluator checks it. The first draft says "refunded in 3 days", but the policy says 5 to 7 days, so it goes back for another loop.

- **In → out:** draft output and its evidence → kept claims, or feedback for another loop → 1·13.
- **Why:** a second evaluation with clear criteria improves output; unsupported claims are retracted.
- **Options at work:**
  - **One LLM call generates a response while another provides evaluation and feedback in a loop:** the Evaluator returns specific feedback until the reply passes.
  - **Use direct quotes for factual grounding; Verify with citations:** every promise in the reply quotes the policy or the payment record.
  - **Allow Claude to say "I don't know":** for the replacement's delivery date, the reply says it will confirm by email instead of guessing.
  - **Best-of-N verification:** the same prompt is run several times and the outputs are compared; if the runs disagree on which charge is the duplicate, the reply is flagged as a likely hallucination, not sent.
  - **Chain-of-thought verification:** the Evaluator explains its reasoning step by step, then checks each step. Iterative refinement: the corrected draft is fed back as the next input. External knowledge restriction: the Policy agent answers only from the policy pages, never from general knowledge.
- **Sources:** Anthropic, Workflow: Evaluator-optimizer; Reduce hallucinations.

## 1·13 Guardrails: output validation

**Story:** the approved reply passes the gate on its way out to the customer.

- **In → out:** final output → output safe to show → 1·14.
- **Why:** validate the output against policy before anyone relies on it.
- **Options at work:**
  - **Output validation:** the reply matches the brand voice and the resolution schema, and makes no promise the policy does not allow.
  - **PII filter:** the card number shows only its last four digits; no other customer's data appears.
  - **Chain safeguards:** output validation, the PII filter and the Evaluator are layered, so what one misses the next catches.
  - **Continuous monitoring:** a sample of sent replies is reviewed every week to catch slow drift.
- **Sources:** OpenAI, Output validation, PII filter; Anthropic, Continuous monitoring, Chain safeguards.

## 1·14 Human intervention

**Story:** the duplicate refund is above the auto-approval limit, so the run pauses and Rita gets a card: the cited evidence and the proposed refund. She approves it. Earlier that night, on a different case, the payment system failed three times in a row, so the agent stopped and handed that case to Rita.

- **In → out:** output and any proposed action → approve or reject.
- **Why:** high-risk actions need a person; the agent pauses when blocked.
- **Options at work:**
  - **High-risk actions:** the large refund.
  - **Exceeding failure thresholds:** after repeated failure, a person takes the case.
  - **Pause for human feedback at checkpoints:** the run waits for Rita, then resumes (1·11).
  - **Human-AI configuration (a NIST AI 600-1 risk):** Rita sees why the agent proposed the refund, so she does not approve on blind trust.
  - **Autonomous agents:** only for low-value replacements, in a sandbox with guardrails (1·8).
- **The ending:** the customer gets the duplicate charge refunded, a replacement on its way and a clear policy answer. Rita stays accountable for the money that moved.
- **Sources:** OpenAI, Plan for human intervention; Anthropic; NIST AI 600-1.

## X1 to X4: the rules around every step

**X3 Stopping conditions.** Every loop has limits: a maximum number of iterations or turns, a time limit and a cost budget per case. Autonomy raises cost and the risk of compounding errors, so latency and cost are spent only for real gains. Unbounded loops are never allowed. (Anthropic, stopping conditions; OpenAI, maximum number of turns)

**X1 Evals.** The team measures the agents before and after every change. Evals catch problems before customers do and set a baseline for new models. (Anthropic, Demystifying evals for AI agents)

- **Tasks, trials, graders, transcripts, outcomes and the evaluation harness:** 50 real past cases run several times each through the agents.
- **Code-based graders first:** did the refund amount equal the duplicate charge exactly?
- **Model-based graders, calibrated by human graders:** is the tone right? A model scores it, and support leads checked those scores.
- **Capability evals and regression evals:** new skills are tested, and old ones must not break.
- **pass@k and pass^k:** pass@k asks whether at least one of k tries succeeds; pass^k asks whether all k do. A refund must be right in every run, so pass^k is the measure.
- **20-50 simple tasks drawn from real failures:** the suite began with cases the old bot got wrong.
- **Production monitoring:** live resolution rate and refund errors on a dashboard.
- **A/B testing:** the new reply style goes to 10% of customers first.
- **User feedback:** the customer's rating after each chat. Manual transcript review: the team reads full agent transcripts each week.
- **Systematic human studies:** each quarter, experts review a sample of cases in depth.

**X2 Writing effective tools for agents.** The tools improve by measuring the agents that use them. (Anthropic, Writing effective tools for agents)

- **Building a prototype, then Running an evaluation:** `payments_list` was tested on real duplicate-charge cases.
- **Prompt-engineering your tool descriptions from the results:** its description now says "use for charges on one card within a date range".
- **Collaborating with agents:** an agent reads failed transcripts and proposes better tool descriptions.

**X4 OWASP Top 10 for Agentic Applications · MCP Security Best Practices.** Money moves, so every risk is in scope.

- **OWASP Top 10 for Agentic Applications:**
  - **ASI01 Agent Goal Hijack:** text pasted from an email is treated as data, never as instructions.
  - **ASI02 Tool Misuse:** `refund_issue` only accepts a charge id, and large refunds need Rita.
  - **ASI03 Identity & Privilege Abuse:** each agent has its own least-privilege credential; Policy cannot touch payments.
  - **ASI04 Agentic Supply Chain Vulnerabilities:** models, MCP servers and libraries are pinned and reviewed.
  - **ASI05 Unexpected Code Execution:** the agents run no code outside a sandbox.
  - **ASI06 Memory & Context Poisoning:** only verified facts enter cross-session memory.
  - **ASI07 Insecure Inter-Agent Communication:** handoffs between agents are authenticated and carry only the fields needed.
  - **ASI08 Cascading Failures:** budgets, stopping conditions and failure hand-over stop one error from spreading.
  - **ASI09 Human-Agent Trust Exploitation:** replies are marked AI-generated, and Rita sees evidence, not just a recommendation.
  - **ASI10 Rogue Agents:** every action is logged, budgeted and can be switched off.
- **MCP specification, Security best practices:**
  - **Confused deputy:** the payments MCP proxy server gets per-client consent before using its OAuth credentials.
  - **Token passthrough:** forbidden; each MCP server uses tokens issued for itself.
  - **Server-Side Request Forgery (SSRF):** the agents can only reach allow-listed hosts.
  - **Session hijacking:** the HTTP MCP servers use secure random session ids and never use them for authentication.
  - **Local MCP server compromise:** local servers are pinned and run with least privilege.
  - **Scope minimization:** tokens carry only the scopes each tool needs.
  - **OAuth authorization URL validation:** the client checks every authorization URL before opening it.

## Around the agent: the system it runs in

The agent never runs alone. The same case passes through the app and the platform around it. Each item below is a building, floor or room in the 3D atlas, with its official name; "our label" marks a name the sources do not give.

**How a run starts (T).** Besides the chat widget, two more starts (our labels): an **event trigger** (a payment dispute from the payment provider starts a Billing run) and a **scheduled trigger** (every night, unresolved duplicate charges older than two days are checked).

**Model API features (Anthropic).**
- **Prompt caching:** the Billing playbook and tool definitions are cached, so each new case pays only for its own message.
- **Message Batches API:** last month's cases are re-scored with a new evaluator overnight, at lower cost.
- **Structured outputs:** `submit_resolution` always returns refund, replacement and answer in the agreed schema.

**The request path (app).**
- **Network:** the payments database sits in a private subnet; model calls use private endpoints (AWS PrivateLink, Azure Private Link, Private Service Connect); the agent may call only allowed hosts (egress allow-list, the SSRF guard).
- **API gateway:** Gateway Routing, Gateway Offloading (TLS, authentication), **Throttling** (a bot over its limit gets 429), **Gatekeeper** (a malformed order id gets 400), and the **AI gateway** (token rate limiting and quotas, semantic caching for the public returns question, load balancer and circuit breaker across model endpoints, token metrics).
- **API design:** versioning (/v2 adds the case id), pagination (order history, 20 per page), an OpenAPI contract, and a webhook when a refund settles.
- **Streaming responses (SSE):** the reply streams into the chat word by word, so the first words appear in under a second (time to first token).
- **Resilience:** timeouts, retry with backoff and jitter, circuit breaker, an idempotency key on `refund_issue`, and graceful degradation: if policy search is down, the refund is answered and the policy answer follows.

**Data.**
- **Data patterns (Azure):** the case is stored as events (**Event Sourcing**: opened, charge found, refund proposed, approved by Rita, refunded); Rita's queue reads a **Materialized View**; refund commands and support-screen queries are split (**CQRS**); refund and replacement run as a **Saga** with compensating steps.
- **Cache:** Cache-Aside for order summaries, with TTLs; against **the thundering herd**, TTLs carry randomness and the policy summary is prewarmed (AWS caching best practices).
- **Data governance:** tables are registered in a data catalog with owners; each new refund streams out by change data capture; EU customers' data stays in EU regions (data residency).
- **Analytics storage:** resolved cases load into a data warehouse for the weekly duplicate-charge report; a lakehouse serves both that report and a model that predicts duplicate charges.

**Delivery.**
- **CI/CD** builds and tests every change; **evals are the release gate**; **GitOps** (OpenGitOps: declarative, versioned and immutable, pulled automatically, continuously reconciled): Argo CD or Flux applies the new version from Git.
- **Infrastructure as code:** the payments queue is added with a reviewed Terraform plan.
- **Container images and registries**, **security scanning** (SAST, SCA, image scanning) and **feature toggles** (the new refund flow reaches 5% of customers first).
- **Testing:** unit, integration and system tests, end-to-end tests of the chat, load testing for the evening peak, and chaos engineering (the payments database is failed over on purpose).

**Operate.**
- **Golden signals** (latency, traffic, errors, saturation), SLOs and error budgets; OpenTelemetry traces with gen_ai.* attributes.
- **IT service management (ITIL 4):** three payment failures raise an alert and a ServiceNow **incident**; the new Billing playbook release goes through **change enablement**; the CMDB shows what the refund service depends on.
- **FinOps:** budgets and cost anomaly alerts, and cost allocation tags per team.

**Frontend.** The chat widget is built with a web framework (React, Angular, Vue.js or Next.js); the mobile app is native or cross-platform.

**Architecture practice (how the architect works).**
- **Requirements:** functional (resolve damage, double charges, refunds and policy questions) and non-functional (first words in under a second; no card numbers stored), using the ISO/IEC 25010 quality characteristics.
- **Back-of-the-envelope estimation:** 2,000 chats an hour at peak × 6 model calls = about 3.3 calls a second; the AI gateway quota is sized from that.
- **Decisions:** a C4 model for each audience; ATAM to name the trade-offs; an ADR records "refunds above the limit need Rita"; a Well-Architected review before launch.
- **Enterprise architecture:** TOGAF ADM plans the move to AI-assisted support across teams; ArchiMate links the "resolve a case" process to the systems; the cloud adoption framework, a landing zone and policy as code (no public storage buckets) set the foundation.

## Checklist: every concept, every option, all on

| Concept | Options, all on in this story (official names) | Source |
| --- | --- | --- |
| T · Trigger and interface | A customer message starts a run with a case id | Our framework (index.html) |
| 1·1 Guardrails: input validation | Relevance classifier; Safety classifier; Moderation; Rules-based protections; Harmlessness screens | OpenAI; Anthropic |
| 1·2 Routing | Classification by an LLM or a more traditional classification model/algorithm | Anthropic |
| 1·3 Instructions | Use existing documents; Prompt agents to break down tasks; Define clear actions; Capture edge cases; system prompt at the right altitude; few-shot prompting | OpenAI; Anthropic |
| 1·4 Context engineering | Attention budget; "just in time" context; tool result clearing; Compaction; Structured note-taking; Sub-agent architectures | Anthropic |
| 1·5 Selecting your models | Set up evals to establish a performance baseline; Focus on meeting your accuracy target with the best models available; Optimize for cost and latency by replacing larger models with smaller ones where possible | OpenAI |
| 1·6 Augmented LLM | An LLM enhanced with retrieval, tools and memory; optimizing single LLM calls with retrieval and in-context examples | Anthropic |
| 1·7 Orchestration | Single-agent systems; Multi-agent systems: Manager pattern, Decentralized pattern; Workflows: Prompt chaining, Routing, Parallelization (sectioning, voting), Orchestrator-workers, Evaluator-optimizer | OpenAI; Anthropic |
| 1·8 Agents | LLMs using tools based on environmental feedback in a loop; "ground truth" from the environment at each step; exits: a final-output tool defined by a specific output type, a response without any tool calls, errors, a maximum number of turns; autonomous agents after extensive testing in sandboxed environments | Anthropic; OpenAI |
| 1·9 Tools | Data, Action, Orchestration tools; Choosing the right tools for agents; Namespacing your tools; Returning meaningful context from your tools; Optimizing tool responses for token efficiency; Prompt-engineering your tool descriptions; Poka-yoke your tools; Tool safeguards | OpenAI; Anthropic |
| 1·10 Retrieval | Embedding-based pre-inference time retrieval (classic RAG); Hybrid strategy; agentic search; "just in time" loading by reference; Chunking; Contextual Retrieval (Contextual Embeddings, Contextual BM25, rank fusion); Reranking; Retrieval evals (recall@20) | Anthropic |
| 1·11 Memory | Memory (an augmentation of the LLM); pause for human feedback at checkpoints; Structured note-taking, or agentic memory; a memory tool | Anthropic |
| 1·12 Evaluator-optimizer | Evaluator feedback loop; Allow Claude to say "I don't know"; Use direct quotes for factual grounding; Verify with citations; Chain-of-thought verification; Best-of-N verification; Iterative refinement; External knowledge restriction | Anthropic |
| 1·13 Guardrails: output validation | Output validation; PII filter; Continuous monitoring; Chain safeguards | OpenAI; Anthropic |
| 1·14 Human intervention | High-risk actions; Exceeding failure thresholds; checkpoints; Human-AI configuration | OpenAI; Anthropic; NIST AI 600-1 |
| X1 Evals | Task, trial, grader, transcript, outcome, evaluation harness; code-based, model-based and human graders; capability evals and regression evals; pass@k and pass^k; 20-50 simple tasks drawn from real failures; production monitoring; A/B testing; user feedback; manual transcript review; systematic human studies | Anthropic |
| X2 Writing effective tools for agents | Building a prototype; Running an evaluation; Collaborating with agents | Anthropic |
| X3 Stopping conditions | Stopping conditions (such as a maximum number of iterations); maximum number of turns | Anthropic; OpenAI |
| X4 OWASP Top 10 for Agentic Applications · MCP Security Best Practices | ASI01 to ASI10; Confused deputy, Token passthrough, Server-Side Request Forgery (SSRF), Session hijacking, Local MCP server compromise, Scope minimization, OAuth authorization URL validation | OWASP; MCP specification |

In a real system you switch on only what the problem needs ("start with the simplest pattern"). This story switches everything on so you can see each concept at work once.

## Sources

Every name in this story is taken from these pages, checked on 29 to 30 Nov 2026.

- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): augmented LLM, the five workflows, agents, stopping conditions, sandboxed environments, three core principles, Poka-yoke your tools
- [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents): attention budget, context rot, right altitude, just in time, hybrid strategy, pre-inference retrieval, Compaction, Structured note-taking, Sub-agent architectures, memory tool
- [Anthropic, Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents): Building a prototype, Running an evaluation, Collaborating with agents, the five tool principles
- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): task, trial, grader, transcript, outcome, harness, pass@k, pass^k
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval): chunking, Contextual Embeddings, Contextual BM25, rank fusion, reranking, recall@20
- [Anthropic, Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations): the seven hallucination techniques
- [Anthropic, Mitigate jailbreaks and prompt injections](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks): Harmlessness screens, Input validation, Continuous monitoring, Chain safeguards
- [OpenAI, A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf): Model, Tools, Instructions; tool types; guardrail types; model selection; Manager and Decentralized patterns; exit conditions; human intervention triggers
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/): ASI01 to ASI10
- [MCP specification, Security best practices](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices)
- [NIST AI 600-1, Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf): Human-AI configuration

Ours, not official: the label "T · Trigger and interface", the 1·1 to 1·14 numbering, the runtime order and the combined labels "Guardrails: input validation" and "Guardrails: output validation". Every concept and option name inside them is official.
