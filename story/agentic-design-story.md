# The Agentic Design Story

Nov 29, 2026 · @Rajender

One business problem travels through every agentic concept. Chapters follow index.html numbering; the runtime order is in the diagram at the end. Each chapter gives the official name, what it does in the story, why it is needed, the option chosen here and the other official options.

## Prologue: the problem and the rules of the game

At 2 a.m., checkout errors spike in production. Dynatrace opens a problem. The on-call engineer needs the likely cause, with evidence, fast. That problem is the **trigger (T · Trigger and interface)**: an event the business already sees, turned into a run with the problem id.

Before building anything, the team agrees on four rules from the sources:

- **Maintain simplicity in your agent's design.** (Anthropic, Building effective agents)
- **Prioritize transparency by explicitly showing the agent's planning steps.** (Anthropic)
- **Carefully craft your agent-computer interface (ACI)** through thorough tool documentation and testing. (Anthropic)
- **Agent design foundations: Model, Tools, Instructions.** (OpenAI, A practical guide to building agents)

Every chapter below follows the same shape: what happens in the story, the official concept, why it is needed, what we chose, and the other options.

## 1·1 Guardrails: input validation

**Story:** the request reaches the gate first. Is it really about an incident? Is something hidden in it trying to steer the agent? Only a clean request goes on.

- **In → out:** the request → an allowed request, or a refusal → 1·2.
- **Why:** catch unsafe or manipulative input before the agent acts.
- **Chosen here:** Rules-based protections; Safety classifier; Relevance classifier: off-topic asks refused; Harmlessness screens: a lightweight model pre-screens input.
- **Other options:** Moderation (for public-facing content).
- **Sources:** OpenAI, Guardrails; Anthropic, Input validation.

## 1·2 Routing

**Story:** a rules-based classifier reads the request and decides which kind of incident this is, for example "errors after a deployment". When the rules cannot decide, a small model classifies it instead. It sends the request down the path built for that kind.

- **In → out:** screened request → request on a specialized path → 1·8.
- **Why:** distinct input types are handled better by separate, specialized follow-ups.
- **Chosen here:** Routing classifies an input and directs it to a specialized followup task; Classification by a more traditional classification model/algorithm; Classification by an LLM: only when the rules cannot decide.
- **Other options:** Without routing: optimizing for one kind of input can hurt performance on other inputs (the risk Routing avoids).
- **Source:** Anthropic, Workflow: Routing.

## 1·3 Instructions

**Story:** the path comes with its playbook, written from the team's real runbooks: "Find what changed before the errors rose. Check the last deployment. Cite every claim."

- **In → out:** route → system prompt for the step → used inside every 1·8 turn.
- **Why:** clear routines with a defined action per step reduce ambiguity and errors.
- **Chosen here:** Use existing documents; Prompt agents to break down tasks; Define clear actions; Capture edge cases; System prompt at the right altitude.
- **Other options:** Few-shot prompting: diverse, canonical examples (next: add once real cases exist); Hardcode complex, brittle logic in their prompts (one failure mode at the wrong altitude); Vague, high-level guidance (the other failure mode at the wrong altitude).
- **Sources:** OpenAI, Configuring instructions; Anthropic, Effective context engineering.

## 1·4 Context engineering

**Story:** the agent could pull in every log line from the night. It doesn't. It loads only what matters for this step and fetches more only when needed.

- **In → out:** instructions, history, tool results → the smallest high-signal context → used inside every 1·8 turn.
- **Why:** context is a finite attention budget; extra tokens can degrade results (context rot).
- **Chosen here:** The smallest possible set of high-signal tokens; "Just in time" context: dynamically load data into context at runtime using tools; Tool result clearing.
- **Other options:** Compaction (next: for long-horizon tasks); Structured note-taking (for long tasks); Sub-agent architectures (clean window per sub-task).
- **Source:** Anthropic, Effective context engineering for AI agents.

## 1·5 Selecting your models

**Story:** deep reasoning about the cause gets the most capable model. Quick checks get a smaller, faster one. The evals decide where the small one is good enough.

- **In → out:** context and task type → a model call sized to the task → used inside every 1·8 turn.
- **Why:** balance accuracy against cost and latency for each task.
- **Chosen here:** Set up evals to establish a performance baseline; Focus on meeting your accuracy target with the best models available; Optimize for cost and latency by replacing larger models with smaller ones where possible.
- **Source:** OpenAI, Selecting your models.

## 1·6 Augmented LLM

**Story:** the model is not working alone. It can search, call tools and remember what it found. It decides which query to run, which tool to call and what to keep.

- **In → out:** model call → a model that can retrieve, call tools and keep memory → used by every model call.
- **Why:** this is the base unit that every workflow and agent is built from.
- **Chosen here:** An LLM enhanced with augmentations such as retrieval, tools, and memory; Generating their own search queries, selecting appropriate tools, and determining what information to retain.
- **Other option:** Optimizing single LLM calls with retrieval and in-context examples (usually enough for simple tasks).
- **Source:** Anthropic, Building block: The augmented LLM.

## 1·7 Orchestration

**Story:** now the team picks the shape of the run. The incident needs open-ended digging, so one agent in a loop is enough. Nothing more complex is added.

- **In → out:** the task → control flow around every step.
- **Why:** start with the simplest pattern; add complexity only when it improves results.
- **Chosen here:** Single-agent systems; Simple, composable patterns.

**Every official option, and when to use it**

| Pattern | Kind | What it does | Use it when |
| --- | --- | --- | --- |
| Prompt chaining | Workflow (Anthropic) | A fixed sequence of LLM calls; each uses the previous output, with gates between | The task splits cleanly into fixed subtasks |
| Routing | Workflow (Anthropic) | Classifies the input and sends it to a specialized path | Distinct input types need different handling |
| Parallelization: sectioning, voting | Workflow (Anthropic) | Runs independent subtasks at once, or the same task several times | Subtasks are independent, or several attempts give more confidence |
| Orchestrator-workers | Workflow (Anthropic) | A central LLM breaks the task down at runtime and combines the workers' results | The subtasks cannot be predicted in advance |
| Evaluator-optimizer | Workflow (Anthropic) | One LLM drafts, another evaluates and gives feedback in a loop | Clear criteria exist and feedback improves the result |
| Agents / Single-agent systems | Agent (Anthropic, OpenAI) | One model uses tools in a loop on environment feedback | Open-ended problems where the steps cannot be fixed |
| Manager (agents as tools) | Multi-agent system (OpenAI) | A central agent calls specialized agents as tools and keeps control | One agent should control the workflow and talk to the user |
| Decentralized (agents handing off to agents) | Multi-agent system (OpenAI) | Peer agents hand the task to one another | No single agent needs to keep control |

**Sources:** OpenAI, Orchestration; Anthropic, Building effective agents.

## 1·8 Agents

**Story:** the investigation starts. Each turn, the agent looks at what the last tool returned and decides the next step: errors, then traces, then the last deployment. It stops when it calls a final-output tool with a structured answer, or when it hits an error or the maximum number of turns.

- **In → out:** context and tools → tool calls, then a final output → 1·12.
- **Why:** open-ended tasks need the next step chosen from ground truth each turn.
- **Chosen here:** LLMs using tools based on environmental feedback in a loop; Gain "ground truth" from the environment at each step; A final-output tool is invoked, defined by a specific output type; Errors, or reaching a maximum number of turns.
- **Other options:** Autonomous agents, after extensive testing in sandboxed environments, along with the appropriate guardrails (higher costs and the potential for compounding errors); The model returns a response without any tool calls (free-text end, harder to check).
- **Sources:** Anthropic, Agents; OpenAI, run and exit conditions.

## 1·9 Tools

**Story:** the agent's hands are a few read-only tools, such as one Dynatrace query tool. Each returns only the useful part, and when a call fails, the error says how to fix it.

- **In → out:** tool call → high-signal results or actionable errors → back to 1·8.
- **Why:** tools are how the agent sees and acts; the interface needs the care of a UI.
- **Chosen here:** Data tools; Choosing the right tools for agents; Namespacing your tools; Returning meaningful context from your tools; Optimizing tool responses for token efficiency: pagination, filtering, truncation; Error responses with specific and actionable improvements; Prompt-engineering your tool descriptions; Poka-yoke your tools; Tool safeguards: each tool rated low risk (read-only).
- **Other options:** Action tools (high-risk; gate behind human approval); Orchestration tools (only for the manager pattern); Too many tools or overlapping tools (can distract agents from efficient strategies).
- **Sources:** OpenAI, Defining tools; Anthropic, Writing effective tools for agents.

## 1·10 Retrieval

**Story:** the agent needs the runbook for the payment service. It writes its own search, loads only that page and leaves the rest where it is.

- **In → out:** query from the agent → context loaded at runtime → back to 1·4.
- **Why:** ground answers in current data instead of model memory.
- **Chosen here:** Generating their own search queries (agentic search); "Just in time": lightweight identifiers (file paths, stored queries, web links).
- **Other options:** Embedding-based pre-inference time retrieval (classic RAG) (context up front, can go stale); Hybrid strategy (some data up front, then explore); Chunking, Contextual Retrieval (Contextual Embeddings and Contextual BM25, combined by rank fusion), Reranking and Retrieval evals (recall@20) (all off: needed only for a document corpus; this agent reads live systems).
- **Sources:** Anthropic, the augmented LLM (retrieval); Effective context engineering; Introducing Contextual Retrieval.

## 1·11 Memory

**Story:** after each step, the agent keeps what it learned ("the errors started 4 minutes after deploy v2.3") so the next step builds on it. If the run pauses, it resumes from a checkpoint.

- **In → out:** results, plans, decisions → state carried to the next step → back to 1·8.
- **Why:** the agent decides what to retain so the work stays coherent.
- **Chosen here:** Memory (an augmentation of the LLM): within the run; Pause for human feedback at checkpoints: the run resumes where it stopped.
- **Other options:** Structured note-taking, or agentic memory (next: notes outside the window); Memory tool: across sessions (for long-running projects).
- **Sources:** Anthropic, the augmented LLM (memory); Effective context engineering.

## 1·12 Evaluator-optimizer

**Story:** the draft says "deploy v2.3 caused the errors". A second model checks every claim against its quoted evidence. Claims without evidence are retracted, and if the draft is weak it goes back to 1·8 for another loop.

- **In → out:** draft output and its evidence → kept claims, or feedback for another loop → 1·13.
- **Why:** a second evaluation with clear criteria improves output; unsupported claims are retracted.
- **Chosen here:** One LLM call generates a response while another provides evaluation and feedback in a loop; Verify with citations: retract claims without a supporting quote; Allow Claude to say "I don't know".
- **Other options:** Use direct quotes for factual grounding (claims cite evidence ids and exact numbers, not quotes); Best-of-N verification (N runs, compare); Chain-of-thought verification (explain, then check); Iterative refinement (output fed back as input); External knowledge restriction (only the given documents).
- **Sources:** Anthropic, Workflow: Evaluator-optimizer; Reduce hallucinations.

## 1·13 Guardrails: output validation

**Story:** the final story passes the gate again on its way out. The checks confirm it follows the expected format and policy, and remove any personal data or secrets before anyone reads it.

- **In → out:** final output → output safe to show → 1·14.
- **Why:** validate the output against policy before anyone relies on it.
- **Chosen here:** Output validation; PII filter.
- **Other options:** Continuous monitoring (next: review outputs over time); Chain safeguards (combine several safeguards).
- **Source:** OpenAI, Output validation, PII filter.

## 1·14 Human intervention

**Story:** the on-call engineer reads the cited story and the proposed fix, rolling back v2.3. She approves it. The agent never touched production; a person decided. That decision is the END of the story.

- **In → out:** output and any proposed action → approve or reject.
- **Why:** high-risk actions need a person; the agent pauses when it is blocked.
- **Chosen here:** High-risk actions: a person approves; Pause for human feedback at checkpoints; Human-AI configuration (a NIST AI 600-1 risk).
- **Other options:** Exceeding failure thresholds: hand over (next: after repeated failure); Autonomous agents: only after extensive testing in sandboxed environments, with the appropriate guardrails (a person approves today).
- **Sources:** OpenAI, Plan for human intervention; Anthropic; NIST AI 600-1.

## The rules around the whole story

Four rows are not one step: they watch over every chapter.

**X3 Stopping conditions.** The loop cannot run forever. Autonomy raises cost and the risk of compounding errors.

- Chosen: Maximum number of iterations or turns; Trade latency and cost for better task performance: only where it pays.
- Sources: Anthropic, stopping conditions; OpenAI, maximum number of turns.

**X1 Evals.** Before release and after every change, the agent is tested on real tasks. Evals catch problems before users do and set a baseline for new models.

- Chosen: Tasks, trials, graders, transcripts, outcomes, evaluation harness; Code-based graders: first, where possible; Capability evals and regression evals; pass@k and pass^k (consistency); 20-50 simple tasks drawn from real failures.
- Other options: Model-based graders, calibrated by human graders (next: the optional model grader exists; calibrating it against a person is not done yet); Production monitoring (next: real behaviour at scale); A/B testing (needs real traffic); User feedback (sparse, self-selected); Manual transcript review (builds intuition, slow); Systematic human studies (gold standard, slow).
- Source: Anthropic, Demystifying evals for AI agents.

**X2 Writing effective tools for agents.** Tools get better by measuring agents that use them.

- Chosen: Building a prototype; Running an evaluation on realistic tasks.
- Other options: Collaborating with agents: agents analyse transcripts and improve the tools (next: faster iteration).
- Source: Anthropic, Writing effective tools for agents.

**X4 OWASP Top 10 for Agentic Applications · MCP Security Best Practices.** Agents widen the attack surface.

- OWASP Top 10 for Agentic Applications: ASI01 Agent Goal Hijack, ASI02 Tool Misuse, ASI03 Identity & Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution, ASI06 Memory & Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI09 Human-Agent Trust Exploitation, ASI10 Rogue Agents.
- MCP specification, Security best practices: Confused deputy, Token passthrough, Server-Side Request Forgery (SSRF), Session hijacking, Local MCP server compromise, Scope minimization.
- In the story: tool output is wrapped as untrusted data, tools are read-only, MCP servers are pinned, and a person decides.

## Also in the atlas now

The options added after this story was written (for example event and scheduled triggers, prompt caching, structured outputs, sub-agent architectures, structured note-taking, orchestration tools, a memory tool, Best-of-N and chain-of-thought verification, continuous monitoring, chain safeguards and Human-AI configuration) are told in the Everything On story, chapter "Around the agent", and each is a room in the 3D atlas.

## The whole story on one page

```mermaid
flowchart LR
  S([IN: business problem]) -- the request --> T[T · Trigger and interface] -- a run with the problem id --> G1[1·1 Guardrails: input validation] -- allowed request --> R[1·2 Routing] -- request on a specialized path --> AG[1·8 Agents]
  I[1·3 Instructions] -. used inside every turn .-> AG
  C[1·4 Context engineering] -. used inside every turn .-> AG
  M[1·5 Selecting your models] -. used inside every turn .-> AG
  A[1·6 Augmented LLM] -. used inside every turn .-> AG
  AG -- tool call --> TO[1·9 Tools] -- results or actionable errors --> AG
  AG -- query --> RE[1·10 Retrieval] -- context loaded at runtime --> C
  AG -- results, plans, decisions --> ME[1·11 Memory] -- state for the next step --> AG
  AG -- draft output and evidence --> E[1·12 Evaluator-optimizer]
  E -- feedback for another loop --> AG
  E -- kept claims --> G2[1·13 Guardrails: output validation] -- output safe to show --> H[1·14 Human intervention] -- approve or reject --> END([OUT: a person decides])
```

1·7 Orchestration shapes the flow around every step. Across every step: X1 Evals, X2 Writing effective tools for agents, X3 Stopping conditions, X4 OWASP Top 10 for Agentic Applications · MCP Security Best Practices.

The runtime order is our framework; each link rests on a source (see index.html, What is official). 1·8 is the heart: it loops with 1·9 Tools, 1·10 Retrieval and 1·11 Memory every turn, and 1·12 sends weak drafts back for another loop.
