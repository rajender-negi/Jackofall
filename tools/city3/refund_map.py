# Agent: Refund. Which rooms of the Agentic + App city the refund agent (Journey repo, refund-agent/) really uses.
# Key: (floor id, start of room name) -> (state, why for this agent, evidence in the code).
# States: on = lit, it has it; risk = it has it but there is a known gap; next = recommended, it lacks it;
# anything not listed = off (not needed for this agent today). Evidence paths are inside refund-agent/.
ON, RISK, NEXT = 'on', 'risk', 'next'
TITLE = 'Agent: Refund'
SUB = ('The refund agent we built, room by room. Lit = it has it (with the file). Red = it has it, with a known gap. '
       'Amber = recommended before going live. Dark = not needed for this agent today. Press Play to walk one request.')
M = {
 # ---------- agentic ----------
 ('T', 'A command from'): (ON, 'Customer chat with live replies', 'refund_agent/api.py: POST /api/chat, ui/index.html'),
 ('T', 'Event-driven'): (ON, 'A dispute webhook starts a case with no one typing', 'refund_agent/api.py: POST /api/webhook/dispute'),
 ('1·1', 'Rules-based'): (ON, 'Length, blocklist and card-number masking before any model call', 'refund_agent/guardrails.py'),
 ('1·1', 'Safety classifier'): (ON, 'A small model flags prompt injection', 'refund_agent/guardrails.py + MODEL_SMALL'),
 ('1·1', 'Relevance classifier'): (ON, 'The same screen refuses off-topic messages', 'refund_agent/guardrails.py'),
 ('1·2', 'Classification by a more traditional'): (ON, 'Keyword rules route "charged twice" with no model call', 'refund_agent/graph.py: router, RULES'),
 ('1·2', 'Classification by an LLM'): (ON, 'A small model classifies what the rules miss', 'refund_agent/graph.py: llm.classify'),
 ('1·3', 'System prompt'): (ON, 'One playbook: look up, check, act, cite', 'refund_agent/prompts.py: AGENT'),
 ('1·4', 'The smallest possible'): (ON, 'Only this customer, this case, the tools it needs', 'refund_agent/prompts.py, tools.py'),
 ('1·4', 'Tool result clearing'): (ON, 'Old tool results are cleared from the history', 'refund_agent/graph.py: _clear_old_tool_results'),
 ('1·5', 'Optimize for cost'): (ON, 'Claude Haiku screens, Claude Opus runs the agent', 'refund_agent/config.py: MODEL_MAIN, MODEL_SMALL'),
 ('1·8', 'LLMs using tools'): (ON, 'Agent loop: model, tools, repeat', 'refund_agent/graph.py: agent'),
 ('1·8', 'Gain "ground truth"'): (ON, 'Every claim comes from a tool result', 'refund_agent/graph.py: evidence'),
 ('1·8', 'Errors, or reaching'): (ON, 'Turn, tool-call, time and token limits hand the case to the lead', 'refund_agent/config.py: MAX_TURNS, MAX_SECONDS'),
 ('1·8', 'A final-output tool'): (ON, 'submit_resolution ends the run', 'refund_agent/tools.py: FINAL'),
 ('1·8', 'The model returns'): (ON, 'A text-only answer is treated as the draft and still checked', 'refund_agent/graph.py: agent'),
 ('1·9', 'Tool safeguards'): (ON, 'refund_issue rechecks owner, amount, one refund per charge, approval', 'refund_agent/mcp_servers/payments.py'),
 ('1·9', 'Poka-yoke'): (ON, 'customer_id comes from the session, never from the model; idempotency keys', 'refund_agent/tools.py: Hub.call'),
 ('1·9', 'Data tools'): (ON, 'orders_get, orders_list, payments_list, policy_search', 'refund_agent/mcp_servers/'),
 ('1·9', 'Action tools'): (ON, 'refund_issue, replacement_create', 'refund_agent/mcp_servers/'),
 ('1·10', 'Hybrid strategy'): (ON, 'pgvector plus full-text search, fused with RRF', 'refund_agent/retrieval/search.py'),
 ('1·10', 'Generating their own'): (ON, 'The agent writes its own policy_search query', 'refund_agent/mcp_servers/policy.py'),
 ('1·10', 'Chunking'): (ON, 'Policies split by section', 'refund_agent/retrieval/ingest.py'),
 ('1·10', 'Contextual Retrieval'): (ON, 'Each chunk carries where it sits in the policy', 'refund_agent/retrieval/ingest.py'),
 ('1·10', 'Reranking'): (ON, 'Top chunks are reranked', 'refund_agent/retrieval/embed.py: rerank'),
 ('1·10', 'Retrieval evals'): (NEXT, 'No recall@k check on policy search yet', 'evals/ has end-to-end cases only'),
 ('1·11', 'Memory'): (ON, 'Case notes from earlier cases, read at the start', 'refund_agent/graph.py: case_notes, orders.case_history'),
 ('1·6', 'An LLM enhanced'): (ON, 'Claude with tools, retrieval and memory', 'refund_agent/llm.py'),
 ('api', 'Prompt caching'): (ON, 'System prompt and tool list are cached', 'refund_agent/llm.py: cache_control'),
 ('1·12', 'One LLM call generates'): (ON, 'An evaluator checks each draft, up to MAX_EVAL_LOOPS', 'refund_agent/graph.py: evaluator'),
 ('1·12', 'Verify with citations'): (ON, 'Every reply carries the tool facts and policy sections it rests on', 'refund_agent/tools.py: citations'),
 ('1·12', 'Allow Claude to say'): (ON, '"Never guess": an order it cannot find is said plainly', 'refund_agent/prompts.py'),
 ('1·13', 'Output validation'): (ON, 'Blocks promises the policy does not allow', 'refund_agent/guardrails.py'),
 ('1·13', 'PII filter'): (ON, 'Card numbers masked in replies', 'refund_agent/guardrails.py: mask_pii'),
 ('1·14', 'High-risk actions'): (RISK, 'Refunds above INR 5,000 wait for a person. Gap: the gate is matched by the tool name refund_issue, not by risk class', 'refund_agent/graph.py: agent, config.AUTO_REFUND_LIMIT'),
 ('1·14', 'Pause for human'): (RISK, 'LangGraph interrupt + Postgres checkpointer. Gap: two chats waiting on one payment share one approval; only the first resumes', 'refund_agent/graph.py: human'),
 ('1·14', 'Exceeding failure'): (ON, 'Limits reached: the case goes to the support lead, nothing moves', 'refund_agent/graph.py: _stop_reason'),
 # ---------- app ----------
 ('client', 'Web app'): (ON, 'One-page web chat', 'refund_agent/ui/index.html'),
 ('goff', 'TLS termination'): (NEXT, 'Runs on plain HTTP locally; needed before any public link', 'docker-compose.yml'),
 ('goff', 'Authentication'): (NEXT, 'Customers pick a demo account; real sign-in needed before going public', 'refund_agent/api.py: /api/customers'),
 ('goff', 'Throttling'): (NEXT, 'No request rate limit on the chat', 'refund_agent/api.py'),
 ('aigw', 'Token rate limiting'): (NEXT, 'No daily token cap per user; only the run limit', 'refund_agent/config.py: MAX_RUN_TOKENS'),
 ('authz', 'OAuth 2.0'): (RISK, 'Least privilege: each tool call is scoped to the session customer. Gap: the support-lead check is one shared ADMIN_TOKEN, not per-person sign-in', 'refund_agent/api.py: lead_only'),
 ('stateless', 'Processes'): (ON, 'State lives in Postgres, so the process can restart', 'refund_agent/run.py: checkpointer'),
 ('resil', 'Timeouts'): (ON, 'MAX_SECONDS per run; HTTP timeouts on API calls', 'refund_agent/config.py'),
 ('resil', 'Retry'): (ON, 'The Anthropic SDK retries with backoff', 'refund_agent/llm.py: AsyncAnthropic'),
 ('resil', 'Idempotency'): (ON, 'Idempotency keys on refunds and replacements', 'refund_agent/mcp_servers/payments.py'),
 ('resil', 'Graceful degradation'): (ON, 'On any limit, a polite hand-off instead of an error', 'refund_agent/graph.py: agent'),
 ('resp', 'Streaming'): (ON, 'Replies stream with Server-Sent Events', 'refund_agent/api.py: EventSourceResponse'),
 ('model', 'Relational'): (ON, 'Postgres 16: orders, payments, refunds, approvals', 'refund_agent/seed.py'),
 ('index', 'Inverted index'): (ON, 'Postgres full-text index on policy chunks', 'refund_agent/retrieval/'),
 ('query', 'Full-text search'): (ON, 'Full-text plus pgvector', 'refund_agent/retrieval/search.py'),
 ('signals', 'Traces'): (ON, 'OpenTelemetry traces for every model and tool call', 'refund_agent/telemetry.py'),
 ('signals', 'OpenTelemetry GenAI'): (ON, 'gen_ai.* span names and attributes', 'refund_agent/telemetry.py'),
 ('health', 'Health Endpoint'): (ON, '/api/health', 'refund_agent/api.py'),
 ('cost', 'Spend per run'): (NEXT, 'Tokens are counted per run, but no cost per case is reported yet', 'refund_agent/graph.py: tokens'),
 ('brr', 'Build, release, run'): (ON, 'One Docker image', 'Dockerfile'),
 ('brr', 'Config'): (ON, 'All settings from environment variables; secrets never in code', 'refund_agent/config.py, .env.example'),
 ('brr', 'Code and supply chain'): (ON, 'GitHub Actions pinned to commit SHAs', '.github/workflows/refund-agent.yml'),
 ('brr', 'Dev/prod parity'): (ON, 'The same Docker Compose locally and in CI', 'docker-compose.yml'),
 ('deploy', 'Least privilege'): (ON, 'CI token is read-only; tools see only the session customer', '.github/workflows/refund-agent.yml'),
 ('test', 'Unit'): (ON, '20 offline tests with a scripted model', 'tests/'),
 ('evalgate', 'Capability and regression'): (RISK, '50 cases with pass^k bars exist. Gap: never run with a real model yet', 'evals/run_evals.py'),
 ('evalgate', 'Datasets'): (ON, '50 scenarios with database graders', 'refund_agent/scenarios.py'),
 ('lifecycle', 'Pinned models'): (ON, 'Model ids set in config', 'refund_agent/config.py'),
 ('versioning', 'Prompts versioned'): (ON, 'Prompts live in git with the code', 'refund_agent/prompts.py'),
}


def apply(city: dict, errors: list) -> dict:
    used = set()
    for b in city['buildings']:
        for f in b['floors']:
            for r in f['rooms']:
                hit = [k for k in M if k[0] == f['id'] and r['n'].startswith(k[1])]
                if hit:
                    s, why, ev = M[hit[0]]
                    used.add(hit[0])
                    r.update(s=s, uw=why, ux=ev)
                else:
                    r.update(s='off', uw='Not used by this agent today', ux='')
    for k in M:
        if k not in used:
            errors.append(f'refund map: no room for {k}')
    city.update(key='refund', file='agent-refund.html', title=TITLE, sub=SUB, usecase=True)
    return city
