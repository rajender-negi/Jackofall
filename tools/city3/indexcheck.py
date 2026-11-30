# Guard: every item of every index.html table (1, 2, 2B, 4, 5, 6, X rows) is in the atlas data, and
# every official name checked against its primary source is present in both index.html and the atlas.
import sys,json,re,html,os
HERE=os.path.dirname(os.path.abspath(__file__));VIZ=os.path.join(HERE,'..','viz');sys.path.insert(0,VIZ);os.chdir(VIZ)
import sd,sd2,ops,concepts
norm=lambda t:re.sub(r'[^a-z0-9]+',' ',t.lower().replace('&','and')).strip()
B=norm(json.dumps(json.load(open(os.path.join(HERE,'blueprint3.json'))),ensure_ascii=False))
IDX=norm(html.unescape(re.sub(r'<[^>]+>',' ',open('/home/claude/jackofall/index.html').read())))
def part(f,stop):
    s=open(f).read();g={};exec(s[:s.index(stop)],g);return g
g4=part('t4.py','W=2000');g5=part('t5.py','W=2000');allr=[]
for mod in (sd,sd2,ops,concepts):
  for n in dir(mod):
    v=getattr(mod,n)
    if isinstance(v,list) and v and isinstance(v[0],tuple) and len(v[0])>=8 and isinstance(v[0][6],list):
      for r in v: allr+=[(r[0],it[0]) for it in list(r[6])+list(r[7])]+[(r[0],r[1])]
for r in g4['CLOUD']+g4['DBS']: allr+=[(r[0],it[0]) for it in r[5]+r[6]]+[(r[0],x) for x in r[2:5] if x!='—']
for r in g4['LANGS']: allr+=[(r[0],it[0]) for it in r[2]+r[3]]
for r in g5['ROWS']+g5['OTHERS']: allr+=[(r[0],it[0]) for it in r[3]+r[4]]
AGREED=set()
miss=[x for x in allr if norm(x[1]) not in B and x not in AGREED]
OFFICIAL={'Anthropic, Building effective agents':['augmented LLM','Prompt chaining','Routing','Parallelization','Sectioning','Voting','Orchestrator-workers','Evaluator-optimizer','agent-computer interface'],
 'OpenAI, A practical guide to building agents':['Single-agent systems','Manager','Decentralized','Relevance classifier','Safety classifier','PII filter','Moderation','Tool safeguards','Rules-based protections','Output validation','failure thresholds','High-risk actions'],
 'OWASP Top 10 for Agentic Applications':['ASI01 Agent Goal Hijack','ASI02 Tool Misuse','ASI03 Identity & Privilege Abuse','ASI04 Agentic Supply Chain Vulnerabilities','ASI05 Unexpected Code Execution','ASI06 Memory & Context Poisoning','ASI07 Insecure Inter-Agent Communication','ASI08 Cascading Failures','ASI09 Human-Agent Trust Exploitation','ASI10 Rogue Agents'],
 'AWS Well-Architected pillars':['Operational excellence','Security','Reliability','Performance efficiency','Cost optimization','Sustainability'],
 'NIST AI RMF 1.0 core functions':['Govern, Map, Measure, Manage'],
 'OpenAI instructions, models, patterns':['Use existing documents','Prompt agents to break down tasks','Define clear actions','Capture edge cases','Set up evals to establish a performance baseline','Optimize for cost and latency by replacing larger models with smaller ones where possible','Manager pattern','Decentralized pattern','Data tools','Action tools','Orchestration tools','Exceeding failure thresholds'],
 'Anthropic tools, context, hallucinations, evals':['Choosing the right tools for agents','Namespacing your tools','Returning meaningful context from your tools','Optimizing tool responses for token efficiency','Prompt-engineering your tool descriptions','Poka-yoke your tools','Compaction','Structured note-taking','Sub-agent architectures','Tool result clearing','Hybrid strategy','Embedding-based pre-inference time retrieval','Use direct quotes for factual grounding','Verify with citations','Chain-of-thought verification','Best-of-N verification','Iterative refinement','External knowledge restriction','Harmlessness screens','Continuous monitoring','Chain safeguards','Capability evals and regression evals','pass@k','Manual transcript review','Building a prototype','Collaborating with agents'],
 'MCP security best practices':['Confused deputy','Token passthrough','Server-Side Request Forgery','Session hijacking','Local MCP server compromise','Scope minimization','authorization URL validation']}
bad=[(s,t,'index' if norm(t) not in IDX else 'atlas') for s,L in OFFICIAL.items() for t in L if norm(t) not in IDX or norm(t) not in B]
print('index tables: items',len(allr),'missing in atlas',len(miss));[print('  MISSING',m) for m in miss]
print('official names: checked',sum(map(len,OFFICIAL.values())),'missing',len(bad));[print('  MISSING',b) for b in bad]
assert not miss and not bad
