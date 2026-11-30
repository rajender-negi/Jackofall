# The Agentic Flow in Plain Words

One customer message, followed from the moment it arrives to the moment the money moves. Seven steps on the main road, seven helpers inside the agent, five rules around everything. The official names stay as they are, because those are what you say in an interview; the shop picture is only a memory aid.

## The case in one line

A customer writes: *"My phone arrived broken, I was charged twice, I want my money back. And what is your return policy for electronics?"*

One message, four jobs: **damage, double charge, refund, policy question.**

## Think of a shop help desk

```mermaid
flowchart TD
  A["1 Doorbell<br/>T · Trigger"] --> B["2 Door guard<br/>1·1 Input guardrails"]
  B --> C["3 Reception<br/>1·2 Routing"]
  C --> D["4 Counter worker<br/>1·8 Agents"]
  D --> E["5 Checker<br/>1·12 Evaluator-optimizer"]
  E -->|"wrong: fix it"| D
  E --> F["6 Exit guard<br/>1·13 Output guardrails"]
  F --> G["7 Manager signs<br/>1·14 Human intervention"]
```

## The main road: 7 steps

1. **The doorbell rings** · **T · Trigger and interface**  
   The message lands in the chat box; a case number is opened.
2. **The guard at the door** · **1·1 Guardrails: input validation**  
   Is it about orders? Is it a trick ("ignore your rules")? Is it abusive? The card number typed in is hidden. Bad messages stop here.
3. **Reception sends you to a counter** · **1·2 Routing**  
   Damage → Orders. Double charge and refund → Billing. Policy question → Policy.
4. **The worker at the counter** · **1·8 Agents**  
   Look up → read the answer → decide the next move → repeat until done.
5. **A second person checks the reply** · **1·12 Evaluator-optimizer**  
   The draft says "refund in 3 days"; the policy says 5 to 7. Sent back and fixed.
6. **The guard at the exit** · **1·13 Guardrails: output validation**  
   Right tone, no promise the policy forbids, card shown as last 4 digits only.
7. **The manager signs** · **1·14 Human intervention**  
   The refund is above the limit, so the run pauses. Rita, the support lead, sees the proof and approves. Money moves.

**The ending:** double charge refunded, replacement on its way, policy question answered.

## Inside step 4: what the worker uses on every turn

**How the worker thinks (always on):**

| Shop picture | Official name | In our case |
| --- | --- | --- |
| The playbook | **1·3 Instructions** | Billing's playbook: find both charges → same order means duplicate → refund it → above the limit, ask Rita. |
| A clean desk | **1·4 Context engineering** | Only this order, these two charges and this policy section on the desk. Old chat is summarized; used lookups are thrown away. |
| The right person for the job | **1·5 Selecting your models** | Small fast model for sorting; the strongest model for the thinking. |
| A brain with hands | **1·6 Augmented LLM** | The AI can search, use tools and remember. Every agent is built from this. |

**What the worker reaches for:**

| Shop picture | Official name | In our case |
| --- | --- | --- |
| Buttons on the counter | **1·9 Tools** | Read buttons: order, payments, policy. Action buttons: refund, replacement (locked above a limit). |
| The filing cabinet | **1·10 Retrieval** (includes RAG) | The policy pages were cut into small pieces and indexed in advance. "Electronics returns?" pulls out the best-matching pieces. Payments are looked up live. |
| The case notebook | **1·11 Memory** | The refund waits two days for Rita. The notebook lets the agent continue exactly where it stopped, and remember this customer next month. |

## Around everything: the rules of the shop

| Shop picture | Official name | In our case |
| --- | --- | --- |
| How the team is organised | **1·7 Orchestration** | One manager agent calls the Orders, Billing and Policy agents; they work at the same time. |
| Practice exams | **X1 Evals** | 50 real past cases re-run after every change. A refund must be right every time. |
| Better buttons | **X2 Writing effective tools for agents** | Tools are improved using the test results. |
| A time and money limit | **X3 Stopping conditions** | A maximum number of turns, a time limit and a cost budget. No endless loops. |
| Security rules | **X4 OWASP Top 10 for Agentic Applications · MCP Security Best Practices** | Each agent gets only the keys it needs; every action is logged. |

## Remember it in one line

> **Doorbell → Door guard → Reception → Worker → Checker → Exit guard → Manager signs**
>
> T → 1·1 → 1·2 → 1·8 → 1·12 → 1·13 → 1·14

Inside the worker: **Playbook, Clean desk, Right person, Brain with hands** (how it thinks) and **Buttons, Cabinet, Notebook** (what it uses).

Full detail, every official option and every source: [The Full Agentic Story: Everything On](full-agentic-story-everything-on.md).

## Sources

Official names from Anthropic (Building effective agents; Effective context engineering for AI agents; Writing effective tools for agents; Demystifying evals for AI agents), OpenAI (A practical guide to building agents), OWASP (Top 10 for Agentic Applications) and the MCP specification (Security best practices). The step order and the shop picture are ours.
