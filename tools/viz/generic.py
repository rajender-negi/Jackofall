# Generic view of the index tables: the RCA worked example is removed; every official option is listed,
# anti-patterns go in their own column. Names are kept verbatim except RCA-only suffixes.
RCA = ['this app', 'per run', 'run files', 'dynatrace', 'davis', 'jira', 'products.json', 'our app', 'one user', 'engineer',
       'node process', 'agent writes nothing', 'read-only', 'none:', 'ours ', ' our ', 'evidence', 'langgraph', 'stdio', 'child process',
       'one team', 'today', 'a person approves today', 'not done yet', 'the optional', 'cli client', 'single instance', 'no cache',
       'no own database', 'run deadline', 'retry once', 'mock or live', 'fixed rules', 'one folder', 'the agent runs no code', 'within one run', 'within the run',
       'parked', 'shared use', 'crashed run', 'simply run again', 'start runs', 'telemetry as proof', 'bursts of runs', 'run index', 'we do not have', 'not needed yet', 'we store none', 'copy of the proof', 'second tool to watch', 'git-ignored', 'stale telemetry', 'proof', 'npm', 'critic', 'fixtures', 'story.md', 'cli say', 'this agent', '--judge', 'wait for root cause', 'used now', '6 turns', 'scan cap', 'separate gatekeeper host', 'microservices split', 'rca']
AVOID = ('Hardcode complex, brittle logic', 'Vague, high-level guidance', 'Too many tools or overlapping tools', 'Without routing', 'Retry every error',
         'Cluster-admin or wildcard roles', 'Ship without evals', 'Floating to whatever is newest', 'Prompts edited in a vendor console', 'Unvetted community servers', 'Unpinned dependencies')
CLEAN = {'Tool safeguards: each tool rated low risk (read-only)': 'Tool safeguards: each tool rated by risk',
         'Memory (an augmentation of the LLM): within the run': 'Memory (an augmentation of the LLM)',
         'ASI02 Tool Misuse: few read-only tools, arguments checked': 'ASI02 Tool Misuse', 'ASI03 Identity & Privilege Abuse: read-only credential per store': 'ASI03 Identity & Privilege Abuse',
         'ASI05 Unexpected Code Execution: the agent runs no code': 'ASI05 Unexpected Code Execution', 'ASI06 Memory & Context Poisoning: memory lives only within one run': 'ASI06 Memory & Context Poisoning',
         'ASI10 Rogue Agents: read-only, budgeted, a person decides': 'ASI10 Rogue Agents', 'Anti-Corruption Layer: adapters map each store to evidence items': 'Anti-Corruption Layer',
         'Backing services attached by config: Dynatrace, Kubernetes, GitHub, Jira over MCP': 'Backing services attached by config (Twelve-Factor IV)',
         'Ask screened; tool arguments checked by schema': 'Request and tool arguments checked against a schema',
         'Query values validated before templating': 'Input values validated before use in queries',
         'On a partition, choose consistency: report the store unreachable': 'On a partition, choose consistency: return an error rather than stale data',
         'Egress allow-list for docs fetch (SSRF guard)': 'Egress allow-list (SSRF guard)',
         'AI risks mapped: Govern, Map, Measure, Manage': 'NIST AI RMF functions: Govern, Map, Measure, Manage',
         'Pinned supply chain (MCP server versions)': 'Pinned supply chain (dependency and MCP server versions)',
         'Event and scheduled triggers (our label; for example Amazon EventBridge rules and schedules, Dynatrace Workflows)': 'Event and scheduled triggers (our label; for example Amazon EventBridge rules and schedules, Dynatrace Workflows)'}
def rca(s): s = ' ' + (s or '').lower() + ' '; return any(t in s for t in RCA)
def generic(rows, keep_first=0):
    out = []
    for r in rows:
        head = list(r[6][:keep_first])
        items = [(t, g) for t, g in r[6][keep_first:]] + [(x[0], x[2]) for x in r[7]]
        opts, avoid, seen = [], [], set()
        for t, g in items:
            cl = t in CLEAN; t = CLEAN.get(t, t)
            if t in seen: continue
            seen.add(t)
            if g in ('D1', 'D3') and not cl: continue
            if t.startswith(AVOID):
                if g != 'DC': avoid.append((t, 'anti-pattern named by the source', g))
            elif cl or (not rca(t) and g != 'DC'): opts.append((t, g))
        out.append(tuple(r[:6]) + (head + opts, avoid) + tuple(r[8:]))
    return out
