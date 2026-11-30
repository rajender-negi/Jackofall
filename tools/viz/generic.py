# Generic view of the index tables: the RCA worked example is removed; every official option is listed,
# anti-patterns go in their own column. Names are kept verbatim except RCA-only suffixes.
RCA = ['this app', 'per run', 'run files', 'dynatrace', 'davis', 'jira', 'products.json', 'mcp server', 'our app', 'one user', 'engineer',
       'node process', 'agent writes nothing', 'read-only', 'none:', 'ours ', ' our ', 'evidence', 'langgraph', 'stdio', 'child process',
       'one team', 'today', 'a person approves today', 'not done yet', 'the optional', 'cli client', 'single instance', 'no cache',
       'no own database', 'run deadline', 'retry once', 'mock or live', 'fixed rules', 'one folder', 'the agent runs no code', 'within one run', 'within the run',
       'parked', 'shared use', 'start runs', 'npm', 'critic', 'fixtures', 'story.md', 'cli say', 'this agent', '--judge', 'wait for root cause', 'used now', '6 turns', 'scan cap', 'separate gatekeeper host', 'microservices split', 'rca']
AVOID = ('Hardcode complex, brittle logic', 'Vague, high-level guidance', 'Too many tools or overlapping tools', 'Without routing', 'Retry every error', 'Always-on cluster',
         'Direct point-to-point clients')
CLEAN = {'Tool safeguards: each tool rated low risk (read-only)': 'Tool safeguards: each tool rated by risk',
         'Memory (an augmentation of the LLM): within the run': 'Memory (an augmentation of the LLM)',
         'ASI02 Tool Misuse: few read-only tools, arguments checked': 'ASI02 Tool Misuse', 'ASI03 Identity & Privilege Abuse: read-only credential per store': 'ASI03 Identity & Privilege Abuse',
         'ASI05 Unexpected Code Execution: the agent runs no code': 'ASI05 Unexpected Code Execution', 'ASI06 Memory & Context Poisoning: memory lives only within one run': 'ASI06 Memory & Context Poisoning',
         'ASI10 Rogue Agents: read-only, budgeted, a person decides': 'ASI10 Rogue Agents', 'Anti-Corruption Layer: adapters map each store to evidence items': 'Anti-Corruption Layer',
         'Backing services attached by config: Dynatrace, Kubernetes, GitHub, Jira over MCP': 'Backing services attached by config (Twelve-Factor IV)',
         'Runs on demand; nothing idle between runs': 'Run on demand; nothing idle'}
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
            if t.startswith(AVOID): avoid.append((t, 'anti-pattern named by the source', g))
            elif cl or (not rca(t) and g != 'DC'): opts.append((t, g))
        out.append(tuple(r[:6]) + (head + opts, avoid) + tuple(r[8:]))
    return out
