import sys; sys.path.insert(0,'.')
from common import *
N=True
SRC5 = [
 ("R5","Anthropic, Claude availability by model provider","https://code.claude.com/docs/en/feature-availability"),
 ("R1","Anthropic, Building agents with the Claude Agent SDK","https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk"),
 ("R2","OpenAI, Introducing ChatGPT agent","https://openai.com/index/introducing-chatgpt-agent/"),
 ("R3","xAI, Tools overview","https://docs.x.ai/developers/tools/overview"),
 ("L2","LangChain, The best AI agent frameworks (vendor-written list)","https://langchain.com/resources/ai-agent-frameworks"),
 ("MS1","Microsoft, Introducing Microsoft Agent Framework","https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/"),
 ("H1","Hugging Face Hub, models and datasets","https://huggingface.co/models"),
 ("H2","Hugging Face, smolagents documentation","https://huggingface.co/docs/smolagents/index"),
 ("H3","CNCF, HolmesGPT: agentic troubleshooting","https://www.cncf.io/blog/2026/01/07/holmesgpt-agentic-troubleshooting-built-for-the-cloud-native-era/"),
 ("M2","Model Context Protocol, reference servers on GitHub","https://github.com/modelcontextprotocol/servers"),
 ("M3","MCP Registry preview","https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/"),
 ("W1","OWASP Top 10 for Agentic Applications","https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/"),
 ("A4","Anthropic, Demystifying evals for AI agents","https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents"),
 ("N1","NIST AI 600-1","https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf"),
 ("K8","CNCF, K8sGPT project page","https://www.cncf.io/projects/k8sgpt/"),
 ("LF1","Linux Foundation, Agent2Agent Protocol Project launch","https://linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents"),
 ("R8","Anthropic, How we built our multi-agent research system","https://www.anthropic.com/engineering/multi-agent-research-system"),
 ("D1","Dynatrace, Root cause analysis","https://docs.dynatrace.com/docs/dynatrace-intelligence/root-cause-analysis"),
 ("O1","OpenAI, A practical guide to building agents","https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf"),
 ("D3","Dynatrace, Workflows: event triggers","https://docs.dynatrace.com/docs/analyze-explore-automate/workflows/trigger/event-trigger"),
 ("DC","Our design choice, not from a source",""),
]
# (category, options, where to get it, on[(t,tag)], off[(name, why, tag, next?)])
ROWS = [
 ("Frontier models (API)","Claude (Anthropic), GPT (OpenAI), Gemini (Google), Grok (xAI)","Vendor APIs; Claude also on Amazon Bedrock, Claude Platform on AWS, Gemini Enterprise Agent Platform, Microsoft Foundry [R5]",
  [("Best accuracy with no models to run; pick a model size per step","O1")],[("Data leaves your network","check where each route processes data: Amazon Bedrock runs in AWS; Claude Platform on AWS is operated by Anthropic; Foundry offers Azure-hosted or Anthropic-hosted","N1")]),
 ("Open-weight models","Thousands of models on the Hugging Face Hub","huggingface.co/models [H1]; run locally with Ollama",
  [("Data must stay inside; fine-tuning; cost at high volume","H1")],[("You run and scale the GPUs","must match frontier models on your evals first","A4")]),
 ("Agent frameworks and SDKs","LangGraph and Deep Agents (LangChain), OpenAI Agents SDK, Microsoft Agent Framework, Google ADK, CrewAI, LlamaIndex Workflows, Mastra [L2]; Claude Agent SDK [R1]; smolagents [H2]","GitHub and each publisher's docs",
  [("LangGraph: explicit state graph, checkpoints, human pauses","L2"),("Claude Agent SDK: gather, act, verify loop, packaged","R1"),("OpenAI Agents SDK, Google ADK: handoffs and guardrails built in","L2")],[("Microsoft Agent Framework","successor to AutoGen and Semantic Kernel; .NET and Python","MS1"),("smolagents","Python agents that write code","H2"),("CrewAI","role-based multi-agent","L2"),("Any framework","adds a dependency; a hand-written loop is fine for one simple agent","A1")]),
 ("Ready-made agents","Claude apps and Claude Code, ChatGPT agent, Grok","Vendor apps and APIs [R1, R2, R3]",
  [("Common tasks with no custom systems: research, coding, browsing","R1")],[("Business-specific work","cannot reach your own systems or follow your approval rules","A1")]),
 ("Tool connectors (MCP servers)","Official reference servers; vendor servers for Dynatrace, Kubernetes, GitHub, Atlassian; MCP Registry","github.com/modelcontextprotocol/servers [M2]; MCP Registry [M3]",
  [("Vendor and official servers, pinned to a version","W1")],[("Unvetted community servers","supply-chain risk","W1")]),
 ("Agent interoperability","MCP for agent-to-tool; Agent2Agent (A2A) protocol for agent-to-agent, a Linux Foundation project [LF1]","modelcontextprotocol.io; github.com/a2aproject",
  [("MCP: agent-to-tool, for every system the agent reads or acts on","M2"),("A2A: agent-to-agent, for agents built by other teams","LF1")],[("Custom integrations per system","every change breaks something","M2")]),
 ("Open-source agents","HolmesGPT (CNCF Sandbox, October 2025) [H3]; K8sGPT (CNCF Sandbox, December 2023) [K8]","GitHub",
  [("Learn from them, or adopt for Kubernetes and Prometheus incidents","H3")],[("Adopt as is","check they reach your own data and meet your guardrails; run them on your evals first","A4")]),
 ("Datasets and eval assets","Hugging Face datasets; public agent benchmarks","huggingface.co/datasets [H1]",
  [("20 to 50 tasks drawn from real failures","A4"),("Public benchmarks to compare models","H1")],[("Public benchmarks alone","do not reflect your own cases","A4")]),
 ("Code and supply chain","GitHub repositories, npm and PyPI packages","GitHub, npm, PyPI",
  [("Pinned versions and a lockfile","W1")],[("Unpinned dependencies","silent behaviour changes","W1")]),
]

# How others build it: (product, how it is built in their own words, maps to our rows, on = we copy, off = we skip)
OTHERS = [
 ("Claude Agent SDK (Anthropic)","Loop: gather context, take action, verify work, repeat. Context: agentic search, semantic search, subagents, compaction. Actions: tools, bash, code generation, MCP. Verify: rules, visual feedback, LLM as judge [R1]","1·8 Agents · 1·4 · 1·9 · 1·12",
  [("Gather, act, verify loop","R1"),("Rule-based verification first","R1"),("MCP for external services","R1"),("Compaction for long runs","R1")],[("Bash and code generation","widens the attack surface; sandbox it","W1")]),
 ("Claude multi-agent Research (Anthropic)","Orchestrator-worker: lead agent plans, spawns subagents in parallel, saves its plan to memory; a CitationAgent ties claims to sources. About 15x the tokens of chats. LLM judge plus human evaluation. Retry logic, checkpoints, rainbow deployments, full production tracing [R8]","1·7 · 1·11 · 1·12 · X1 · 2·12 · 2·14",
  [("Claims tied to sources, like the CitationAgent","R8"),("Retry logic and checkpoints","R8"),("Full trace of every run","R8"),("Rainbow deployments for long-running agents","R8")],[("Orchestrator-workers with parallel subagents","about 15x the tokens: use only when the task is broad","R8")]),
 ("ChatGPT agent (OpenAI)","Own virtual computer with a visual browser, text browser, terminal and direct API access; connectors. Asks permission before actions of consequence; user can interrupt or take over; Watch Mode for critical tasks; trained to resist prompt injection, plus monitoring [R2]","1·14 · X4 · 1·9",
  [("No consequential action without a person","R2"),("Prompt-injection defence plus monitoring","R2")],[("Virtual computer with browser and terminal","bigger attack surface; APIs are enough when they exist","W1")]),
 ("Grok API tools (xAI)","Server-side tools the API runs (web search, X search, code execution, collections search) and client-side function calling that your app runs; the loop repeats until it has enough information, then answers with citations [R3]","1·8 · 1·9",
  [("Client-side tool calling: your code runs every tool, so your checks apply","R3")],[("Server-side tools","the vendor runs them, outside your governance","R3")]),
 ("HolmesGPT (CNCF Sandbox)","Runs Prometheus queries, collects Kubernetes events or logs, inspects pod specs; toolsets exposed through an MCP server; any OpenAI-compatible LLM, local, in-cluster or cloud [H3]","1·9 · 2·11",
  [("Tools grouped per system, over MCP","H3")],[("Adopt as is","fits Kubernetes and Prometheus; check your own systems and guardrails","H3")]),
 ("Dynatrace Davis AI (root cause analysis)","Causal AI root cause analysis evaluates all captured and ingested information; finds the root cause within the causal topology; combines connected anomalies into a single problem and ranks contributing causes [D1]","6·1 · 1·9 · 2·11",
  [("Use an existing analysis as the agent's first evidence","D1"),("Start a run from a problem event (event trigger)","D3")],[("Re-derive causality with an LLM from raw metrics","duplicates the causal analysis","D1")]),
]
W=2000; X0=40; widths=[240,480,330,340,520]; GAP=10
xs=[X0]
for w in widths[:-1]: xs.append(xs[-1]+w+GAP)
LH=18; PAD=13; o=[]; y=150
heads=[('Category','#3C3489'),('What already exists','#633806'),('Where to get it','#0C447C'),('When to use it','#085041'),('Trade-offs · other options','#2C2C2A')]
for i,(h,c) in enumerate(heads): o.append(text(xs[i]+12,y-14,h,13.5,c,bold=True))
def group(title):
    global y
    o.append(text(X0,y+18,title,15.5,'#2C2C2A',bold=True)); o.append(f'<line x1="{X0}" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=40
def rows(R):
  global y
  for cat,opts,where,on,off in R:
      cl=wrap(cat,widths[0],8.9); ol=wrap(opts,widths[1]); wl=wrap(where,widths[2])
      onr=card_lines(on,[],widths[3]); offr=[x for x in card_lines([],off,widths[4]) if x[0]!='offhead']
      n=max(len(cl),len(ol),len(wl),len(onr),len(offr) or 1); h=n*LH+PAD*2-2
      f,s,t,st=C['purple']; o.append(f'<rect x="{xs[0]}" y="{y}" width="{widths[0]}" height="{h}" rx="8" fill="{f}" stroke="{s}"/>')
      for j,l in enumerate(cl): o.append(text(xs[0]+12,y+PAD+11+j*18,l,13.5,t,bold=True))
      for k,(ls,col) in enumerate([(ol,'amber'),(wl,'blue')]):
          c=C[col]; o.append(f'<rect x="{xs[k+1]}" y="{y}" width="{widths[k+1]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}"/>')
          for j,l in enumerate(ls): o.append(text(xs[k+1]+12,y+PAD+10+j*LH,l,12.5,c[2]))
      c=C['teal']; o.append(f'<rect x="{xs[3]}" y="{y}" width="{widths[3]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.3"/>')
      for j,(k,b,tag,bo,nx) in enumerate(onr): o.append(tag_line(xs[3]+12,y+PAD+10+j*LH,b,tag,c[2]))
      o.append(f'<rect x="{xs[4]}" y="{y}" width="{widths[4]}" height="{h}" rx="8" fill="#F6F5F1" stroke="#888780" stroke-dasharray="5 4"/>')
      for j,(k,b,tag,bo,nx) in enumerate(offr): o.append(tag_line(xs[4]+12,y+PAD+10+j*LH,b,tag,'#4A4945',bold_prefix=bo,nxt=nx))
      y+=h+10
group('Reuse: what already exists')
rows(ROWS)
hy=y
for i,(h,c) in enumerate([('Product','#3C3489'),('How it is built (their own words)','#633806'),('Maps to rows','#0C447C'),('Worth copying','#085041'),('Trade-offs','#2C2C2A')]): o.append(text(xs[i]+12,hy+64,h,13.5,c,bold=True))
group('How others build it: Anthropic, OpenAI, xAI, open-source agents, Dynatrace')
y+=34
rows(OTHERS)
o.append(text(X0,y+16,'Common to all of them: tools in a loop, grounded in tool results, with a person or a hard rule before anything consequential.',13,'#3C3489',italic=True)); y+=36
y+=14; o.append(text(X0,y,'Sources',14,'#2C2C2A',bold=True))
for i,(k,t,u) in enumerate(SRC5):
    o.append(f'<text x="{X0+(i%3)*640}" y="{y+22+(i//3)*20}" font-size="12.5"><tspan font-weight="bold" fill="#2C2C2A">{k}</tspan><tspan fill="#5F5E5A" dx="8">{e(t)}</tspan></text>')
H=y+22+((len(SRC5)+2)//3)*20+20
hdr=(text(X0,40,'5 · Models, agents and building blocks that already exist',22,'#2C2C2A',bold=True)
     +text(X0,66,'Reuse before you build: models, agent frameworks, ready-made agents, MCP servers, open-source agents and eval assets, with when to use each and the trade-offs.',13.5,'#5F5E5A')
     +text(X0,88,'Sources include Hugging Face and GitHub. L2 is a vendor-written list, used only for framework names.',13.5,'#5F5E5A')
     +f'<text x="{W-40}" y="112" font-size="12.5" text-anchor="end"><tspan fill="{NEXT}" font-weight="bold">next</tspan><tspan fill="#5F5E5A" dx="6">= worth adding later</tspan><tspan fill="{MUTED}" dx="16">[tag] = source</tspan></text>')
open('/home/claude/out/v2/5-models-agents.svg','w').write(svg_doc(W,H,hdr+''.join(o),defs=False)); print(H)
