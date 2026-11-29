# The Atlas Story: Business Problem to Decision

Nov 29, 2026 · @Rajender

## Chapter 0: The ground every building stands on

Before any business problem arrives, the city needs land and the same floor plan in every building.

**The example used in every chapter.** Checkout errors spike in production. The on-call team takes hours to find the cause, and every hour costs sales. That is the business problem at START. The decision a person makes at END is the way out.

**The runtime platform (under every building)**

- What it is: where the code runs, scales, is secured and is watched.
- Concepts on it: the AWS Well-Architected pillars (Operational excellence, Security, Reliability, Performance efficiency, Cost optimization, Sustainability) and Twelve-Factor App rules (Config, Build, release, run).
- In → out: code, configuration and infrastructure definitions → running, scaled, secured and monitored processes.
- Why it is needed: without it, nothing runs reliably, however smart the agent is.

**The floors inside every building, bottom to top**

1. **Cloud:** where it runs (for example Amazon EKS, Azure Kubernetes Service (AKS), Google Kubernetes Engine (GKE)).
2. **Components and tools:** the products it uses (Dynatrace, Redis, an MCP server).
3. **Code and languages:** what it is written in (Node.js, Python).
4. **System design:** the patterns that hold it together (Gatekeeper, Circuit Breaker, Retry, Cache-Aside).
5. **Integration:** how this building connects to its neighbours, outside calls and returns.
6. **The agentic floor:** the one official agentic concept this building exists for.
7. **Operate and govern:** controls that keep it safe, cheap and lawful in production.

The layering is our framework, mapped to official sources. Every name on the floors is official.

## Chapter 1: The trigger

**Building: T · Trigger and interface**

- **What happens:** Dynatrace Davis opens a problem for the checkout errors, or an engineer asks a question. A run starts with the problem id.
- **In → out:** a Davis problem or an engineer's ask → a run with the problem id → 1·1.
- **Why it is needed:** start where the incident already is. No one should copy details by hand into a new tool.
- **Concepts on its floors:** 2·1 Client, 2·2 Load balancing, 2·3 API gateway, 2·4 Identity and access management, and 6·1 Trigger and interface.
- **Interview line:** "The agent starts from the event the business already sees, with who started it recorded for audit."

## Chapter 2: Guardrails, first pass

**Building: 1·1 · 1·13 Guardrails** (floor 1·1 Guardrails: input validation)

- **What happens:** the request is screened before the agent acts. Is it about an incident? Is it trying to steer the agent somewhere else?
- **In → out:** the request → an allowed request, or a refusal → 1·2.
- **Why it is needed:** catch unsafe or manipulative input before the agent acts.
- **Official concepts:** Relevance classifier, Safety classifier, Moderation, Rules-based protections (OpenAI, A practical guide to building agents); ASI01 Agent Goal Hijack (OWASP).
- **System design on its floors:** 2B·24 Delegated authorization; on the Cloud floor, Web application firewall, API gateway, Identity and access; on Operate and govern, 6·8 AI regulation.
- **Interview line:** "Guardrails run twice: once on the way in, once on the way out."

## Chapter 3: Routing

**Building: 1·2 Routing**

- **What happens:** a small, fast model reads the screened request and sends it down the right path, for example "error spike after a deployment" or "slow database".
- **In → out:** screened request → request on a specialized path → 1·8.
- **Why it is needed:** distinct input types are handled better by separate, specialized follow-ups (Anthropic, Building effective agents, Workflow: Routing). On its floors: 2B·2 Synchronous vs asynchronous, 2B·5 Message queue.
- **Interview line:** "Routing lets a cheap model pick the path so the expensive model only does the hard part."

## Chapter 4: The agent loop and the augmented LLM

**Building: 1·8 Agents**, with **1·6 Augmented LLM** beside it. This is where the investigation happens, floor by floor.

1. **1·3 Instructions:** route → system prompt for the step. Clear routines reduce ambiguity and errors. In the story: "Find what changed before checkout errors rose, cite every claim."
2. **1·4 Context engineering:** instructions, history, tool results → the smallest high-signal context. Context is a finite attention budget; extra tokens degrade results (context rot).
3. **1·5 Selecting your models:** context and task type → a model call sized to the task. Balance accuracy against cost and latency.
4. **1·6 Augmented LLM** (its own building): model call → a model that can retrieve, call tools and keep memory. The base unit every workflow and agent is built from; every model call in the run goes through it.
5. **1·8 Agents:** context and tools → tool calls, then a final output. Each turn picks the next step from ground truth.
6. **1·9 Tools:** tool call → high-signal results or actionable errors. In the story: read-only Dynatrace queries for the errors, the traces and the last deployment.
7. **1·10 Retrieval:** query → context loaded at runtime, so answers rest on current data, not model memory.
8. **1·11 Memory:** results, plans, decisions → state carried to the next step, so the work stays coherent.

**How it loops:** 1·9 Tools returns to 1·8, 1·10 Retrieval feeds 1·4, 1·11 Memory returns to 1·8. The loop runs until the evidence is enough, or a stopping condition ends it.

**1·7 Orchestration** sets this control flow: start with the simplest pattern, and add complexity only when it improves results. Here, one agent loop is enough.

**System design on its floors:** 2·6 Gatekeeper (tool arguments checked), 2·12 Resilience patterns, 2B·21 Timeouts, retries, backoff with jitter, 2·9 Caching, 2B·8 Delivery semantics and idempotency.

**Interview line:** "The agent is an augmented LLM in a loop, choosing tools from ground truth, with context kept small and memory kept deliberate."

## Chapter 5: Evaluator-optimizer

**Building: 1·12 Evaluator-optimizer**

- **What happens:** a second model checks the draft against its evidence. A claim with no evidence is retracted or sent back for another loop.
- **In → out:** draft output and its evidence → kept claims, or feedback for another loop → 1·13.
- **The loop back:** feedback returns to 1·8 Agents when the draft is not good enough.
- **Why it is needed:** a second evaluation with clear criteria improves output (Anthropic, Building effective agents, Workflow: Evaluator-optimizer).
- **On its floors:** 6·3 Testing, 6·4 Evals as the release gate, Datasets and eval assets.
- **Interview line:** "Nothing reaches a person unless a second check found evidence for it."

## Chapter 6: Guardrails, second pass

**Building: 1·1 · 1·13 Guardrails** (floor 1·13 Guardrails: output validation). The same building as Chapter 2: the road comes back to it.

- **What happens:** the final story is checked before anyone sees it. Secrets and personal data are removed, and the output is marked as AI-generated.
- **In → out:** final output → output safe to show → 1·14.
- **Why it is needed:** validate the output against policy before anyone relies on it.
- **Official concepts:** Output validation, PII filter (OpenAI, A practical guide to building agents); ASI09 Human-Agent Trust Exploitation (OWASP).
- **Interview line:** "Input guardrails protect the agent; output guardrails protect the people who read it."

## Chapter 7: Human intervention and the decision

**Building: 1·14 Human intervention**, then **END: a person decides**.

- **What happens:** the on-call engineer reads the cited story and any proposed fix, then approves or rejects it. The agent never changes production itself.
- **In → out:** output and any proposed action → approve or reject.
- **Why it is needed:** high-risk actions need a person; the agent pauses when it is blocked. OpenAI names two triggers: exceeding failure thresholds and high-risk actions.
- **System design on its floors:** 2B·6 Publish-subscribe, 2B·10 Transactional Outbox and Saga.
- **The business result:** the team gets the likely cause with evidence in minutes, and a person stays accountable for the fix.
- **Interview line:** "The agent investigates; a person decides."

## Rules that apply everywhere

Some index.html rows are not one building: they apply across many. In the atlas they are cross-cutting rows you can light up on the map.

| Row | What it does | In → out | Why it is needed |
| --- | --- | --- | --- |
| Principles | Maintain simplicity; show the agent's planning steps; craft the agent-computer interface; Model, Tools, Instructions | Applies to every building | The rules every building follows (Anthropic; OpenAI) |
| 1·7 Orchestration | Sets the control flow for the run | The task → control flow → 1·8 | Start with the simplest pattern; add complexity only when it improves results |
| X1 Evals | Tasks, trials and graders score the agent | Tasks, trials, transcripts → scores, regressions | Catch problems before users do; set a baseline for new models |
| X2 Writing effective tools for agents | Measures the agent using each tool | Tool eval transcripts → refined tools and descriptions → 1·9 | Tools improve by measuring agents that use them |
| X3 Stopping conditions | Maximum number of turns, calls and time | Turns, calls, time → continue or stop → 1·8 | Autonomy raises cost and the risk of compounding errors |
| X4 OWASP Top 10 for Agentic Applications · MCP Security Best Practices | OWASP ASI01 to ASI10 and MCP security best practices | Credentials, requests, tool output → least-scope access; untrusted data contained | Agents widen the attack surface |
| 6 Operate and govern | Lives on the Operate and govern floor of each building | Production use → audited, budgeted, compliant runs | Run it safely, cheaply and lawfully: NIST AI RMF (Govern, Map, Measure, Manage), ISO/IEC 42001, EU AI Act |

## Switched off, ready for the next problem

The city is generic: every official concept stands in it. What this problem does not need is off, with the reason and when to switch it on.

| Pattern | Source | Switch it on when |
| --- | --- | --- |
| Prompt chaining | Anthropic, Building effective agents | The task splits cleanly into fixed subtasks |
| Parallelization: sectioning, voting | Anthropic, Building effective agents | Subtasks are independent, or several attempts give more confidence |
| Orchestrator-workers | Anthropic, Building effective agents | The subtasks cannot be predicted in advance |
| Manager (agents as tools) | OpenAI, A practical guide to building agents | One agent should control the workflow and talk to the user |
| Decentralized (agents handing off to agents) | OpenAI, A practical guide to building agents | No single agent needs to keep control |

The same rule holds on every floor: an item is on, next or off. A different business problem, say a customer-support agent, lights a different set. The city stays the same.

## The one-minute interview version

> A business problem arrives as an event, the T trigger. 1·1 Guardrails screen it. 1·2 Routing sends it down the right path. Inside 1·8 Agents, 1·3 Instructions, 1·4 Context engineering and 1·5 Selecting your models prepare each step. Every model call goes through the 1·6 Augmented LLM, and the loop uses 1·9 Tools, 1·10 Retrieval and 1·11 Memory until the evidence is enough. 1·12 Evaluator-optimizer keeps only claims with evidence. 1·13 Guardrails check the output. At 1·14 Human intervention, a person decides. X1 to X4 and Operate and govern apply everywhere, and every building stands on the same floors: cloud, components, code, system design, integration, the agentic concept, then governance.

Say it once in order, then go deep on whichever building the interviewer picks.
