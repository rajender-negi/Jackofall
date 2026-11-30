import sys; sys.path.insert(0,'.')
from table import render; from concepts import *
MAP = {
 '1':["guards.mjs, policy.mjs","RCA: before any read"],
 '2':["agent/router.mjs","RCA: Problem report"],
 '3':["prompts/*.md: loop, critic-v1, story-v2, remediation, router"],
 '4':["agent/context.mjs: evidence ledger, fresh per turn"],
 '5':["llm.mjs: Haiku and Sonnet per step"],
 '6':["llm.mjs + tools.mjs + run state"],
 '7':["loop.mjs graph: guard → router → read → check → story → fix → human"],
 '8':["loop.mjs read node: 6 turns, 12 calls, 180 s","RCA: Examine, Diagnose"],
 '9':["Plan text carried each turn; plan events in trace"],
 '10':["tools.mjs: 10 read tools","stores/mcp: Dynatrace, K8s, GitHub, Jira"],
 '11':["search_docs: docs.dynatrace.com live","search_past_work: closed Jira items"],
 '12':["LangGraph state and checkpoints per run"],
 '13':["finish tool: claims with evidence ids, root cause"],
 '14':["critic.mjs: code check, then Haiku; max 2 returns","RCA: Test and treat"],
 '15':["Story grounding check; secrets masked","RCA: Cure"],
 '16':["LangGraph interrupt; npm run decide","RCA: Triage stays with on-call"],
 'X1':["eval.mjs: 22 tasks, baseline agent, pass^k"],
 'X2':["Contract tests against real MCP servers"],
 'X3':["Run budgets in config.mjs"],
 'X4':["llm.mjs retry policy; RunBudgetExceeded"],
 'X5':["products.json scope; per-server env; allow-lists; docs SSRF guard"],
 'X6':["trace.mjs: OTel GenAI names; runs/<id>/"],
 'X7':["Vendor data policy; pinned MCP servers"],
}
J=[r+(MAP[r[0]],) for r in JOURNEY]; X=[r+(MAP[r[0]],) for r in CROSS]
H=render('3 · Integrated: our RCA app inside the agentic architecture',
 '{nl} agentic concepts, each with the part of our app that implements it · {non} on · {noff} off · {nnext} marked next.',
 'Step 1 to 16 in run order, then cross-cutting X1 to X7. RCA stages from Google SRE troubleshooting [S1] shown where they apply.',
 [('Journey: request to result',J),('Cross-cutting: applies to every layer',X)],
 ['Agentic concept · source','In our app','Input','Output → next','Why required','On: pattern we follow','Off: other options · why off'],
 '/home/claude/out/v2/3-integrated.svg', SOURCES, footer=('System concerns, not agentic concepts', 'Runner (src/run.mjs), run files, config. Needed by the app, not defined as agentic concepts in these sources.'),
 W=2120, widths=(200,250,180,200,220,390,450), app=True)
print(H)
