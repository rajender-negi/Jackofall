import sys; sys.path.insert(0,'.')
from common import *; from concepts import JOURNEY, CROSS, PRINCIPLES; from integ_data import *; from generic import generic
from ops import OPS
LH=17; PAD=12
# extra columns per layer: data and storage, reuse (table 5), operate and govern (table 6)
DATA = {
 'T':[("The customer message, or an event or schedule",ON)],
 '4':[("Redis cache for stable data (session, policy summary)",ON)],
 '9':[("Systems of record: orders, payments, fulfilment",ON)],
 '10':[("Vector index (pgvector, Azure AI Search, AlloyDB AI)",ON),("Full-text index (OpenSearch, Elasticsearch)",ON),("Live reads for current data",ON)],
 '11':[("Case state and checkpoints in a database",ON),("Memory files across sessions",ON),("Redis for session state",ON)],
 '12':[("Each claim linked to its source",ON)],
 '14':[("Case events and the approval record",ON),("Object storage for attachments",ON)],
 'X1':[("Eval tasks from real cases, reports",ON)],
}
REUSE = {
 'T':[("Event triggers (EventBridge, Dynatrace Workflows), schedulers","D3",ON)],
 '1':[("A lightweight model as harmlessness screen","A6",ON),("Prompt-injection defence plus monitoring, as ChatGPT agent","R2",ON)],
 '2':[("A small model as the router","O1",ON)],
 '4':[("Compaction, as in Claude Agent SDK","R1",ON)],
 '5':[("Frontier models (Claude, GPT, Gemini, Grok)","R7",ON),("Open-weight models (Hugging Face) via vLLM or Ollama","H1",ON)],
 '6':[("Vendor SDKs; Claude Agent SDK","R1",ON)],
 '7':[("LangGraph, OpenAI Agents SDK, Google ADK, Microsoft Agent Framework, CrewAI","L2",ON),("Orchestrator-worker with subagents, as Claude Research","R8",ON)],
 '8':[("Gather, act, verify loop (Claude Agent SDK)","R1",ON),("Client-side tool calling: your code runs tools (Grok API pattern)","R3",ON)],
 '9':[("Vendor MCP servers, pinned","M2",ON),("MCP Registry","M3",ON),("HolmesGPT toolsets","H3",ON)],
 '11':[("Framework checkpoints (LangGraph)","L1",ON)],
 '12':[("Claims tied to sources, like Claude Research CitationAgent","R8",ON)],
 '14':[("Framework interrupts (LangGraph)","L1",ON),("Permission before consequential actions, as ChatGPT agent","R2",ON)],
 'X1':[("20 to 50 tasks from real failures","A4",ON),("Public benchmarks","A4",ON)],
 'X4':[("OWASP Top 10 for Agentic Applications","W1",ON),("Pinned versions and lockfile","W1",ON)],
}
OPSN = {
 'T':[("6·1 Trigger and interface: chat, events, schedules",ON)],
 '1':[("6·8 AI regulation: disclose AI-generated output",ON)],
 '3':[("6·6 Prompt and config versioning",ON)],
 '5':[("6·5 Model lifecycle: pinned ids, test before retirement",ON),("6·7 Spend per run, logged per call",ON)],
 '6':[("6·7 Usage recorded per call",ON)],
 '9':[("6·2 Deployment and least privilege: scoped credential per system",ON)],
 '13':[("6·8 AI regulation: output marked AI-generated",ON)],
 '14':[("6·8 AI regulation: a person decides high-risk actions",ON)],
 'X1':[("6·3 Testing",ON),("6·4 Evals as the release gate",ON)],
 'X3':[("6·7 Spend per run",ON)],
 'X4':[("6·2 Least privilege",ON),("6·9 AI management system: NIST AI RMF, ISO/IEC 42001",ON)],
}
TRIGGER=("T","Trigger and interface",'A1 · AWS EventBridge · 6·1',"A user's message, an event or a schedule","A run with an id → 1",
 "Every run needs a clear start and an id",[("A command from, or interactive discussion with, the human user","A1"),("Event-driven architecture style (Azure Architecture Center)","Z2"),("Kubernetes CronJob (Kubernetes)","K1")],[])
SDN['T']=[("2·1 Client: web app, mobile app, CLI",ON),("2B·2 Synchronous vs asynchronous: event-driven start",ON),("2B·6 Publish-subscribe: event fan-out",ON)]
CLN['T']=[('gw',ON)]; APPN['T']="The chat widget starts a run with a case id"
ROWS=[('Trigger',[TRIGGER]),('Agent journey: request to result',generic(JOURNEY)),('Across every step',generic(CROSS))]
W=2900; X0=40; GAP=8
cols=[('Layer · source',190,'#3C3489'),('Input → output · why',230,'#27500A'),('Agentic: official options (table 1)',360,'#085041'),('System design (tables 2, 2B)',360,'#712B13'),
      ('Cloud: AWS · Azure · GCP (table 4)',380,'#633806'),('Data and storage',230,'#0C447C'),('Reuse: models, frameworks, products (table 5)',330,'#3C3489'),('Operate and govern (table 6)',260,'#27500A'),('In the Everything On case',170,'#0C447C')]
xs=[X0]
for c in cols[:-1]: xs.append(xs[-1]+c[1]+GAP)
o=[]; y=190
for i,(h,w,c) in enumerate(cols):
    for j,l in enumerate(wrap(h,w,7.6)): o.append(text(xs[i]+10,y-30+j*16,l,13,c,bold=True))
MARKS={ON:'✓',OFF:'○',NX:'○'}
def L(t,col='#2C2C2A',nx=False,b=False,tag=None): return (t,col,nx,b,tag)
def stat(items,w,oncol):
    out=[]
    for it in items:
        t,st=it[0],it[-1]; tag=it[1] if len(it)==3 else None
        ls=wrap(t,w-24,6.8)
        for j,l in enumerate(ls):
            last=j==len(ls)-1
            out.append(L((MARKS[st]+' ' if j==0 else '   ')+l, oncol if st==ON else '#4A4945', last and st==NX, False, tag if last else None))
    return out
def agentic(on,off,w):
    out=[]
    for t,tag in on:
        ls=wrap(t,w-24,6.8)
        for j,l in enumerate(ls): out.append(L(('✓ ' if j==0 else '   ')+l,'#085041',False,False,tag if j==len(ls)-1 else None))
    for it in off:
        nm,why,tag=it[0],it[1],it[2]; nx=len(it)>3 and it[3]
        ls=wrap(f'{nm}: {why}',w-24,6.8)
        for j,l in enumerate(ls): out.append(L(('○ ' if j==0 else '   ')+l,'#4A4945',nx and j==len(ls)-1,False,tag if j==len(ls)-1 else None))
    return out
def cloud(items,w):
    out=[]
    for key,st in items:
        name,a,z,g=CL[key]
        out.append(L(f'{MARKS[st]} {name}','#633806' if st==ON else '#4A4945',st==NX,True))
        for l in wrap(f'{a} · {z} · {g}',w-24,6.7): out.append(L('   '+l,'#854F0B'))
    return out
def draw(x,y,lines):
    for j,(t,col,nx,b,tag) in enumerate(lines):
        p=f'<tspan{" font-weight=\"bold\"" if b else ""}>{e(t)}</tspan>'
        if tag: p+=f'<tspan fill="{MUTED}" dx="5">[{e(tag)}]</tspan>'
        if nx: p+=f'<tspan fill="{NEXT}" font-weight="bold" dx="5">next</tspan>'
        o.append(f'<text x="{x}" y="{y+PAD+10+j*LH}" font-size="12" fill="{col}" xml:space="preserve">{p}</text>')
fills=[C['purple'],C['green'],C['teal'],C['coral'],C['amber'],C['blue'],C['core'],C['green'],C['blue']]
def row(r,y):
    ident,name,srcl,inp,outp,why,on,off=r
    c0=[L(ident,'#534AB7')]+[L(l,'#3C3489',b=True) for l in wrap(name,cols[0][1],8.4)]+[L(l,MUTED) for l in wrap(srcl,cols[0][1],6.4)]
    c1=[L(l,'#27500A') for l in wrap(f'{inp} → {outp}',cols[1][1],6.8)]+[L('')]+[L(l,'#633806') for l in wrap('Why: '+why,cols[1][1],6.8)]
    c2=agentic(on,off,cols[2][1]); c3=stat(SDN.get(ident,[]),cols[3][1],'#712B13'); c4=cloud(CLN.get(ident,[]),cols[4][1])
    c5=stat(DATA.get(ident,[]),cols[5][1],'#0C447C'); c6=stat([(t,tag,st) for t,tag,st in REUSE.get(ident,[])],cols[6][1],'#3C3489')
    c7=stat(OPSN.get(ident,[]),cols[7][1],'#27500A'); c8=[L(l,'#0C447C') for l in wrap(APPN.get(ident,''),cols[8][1],6.8)]
    cs=[c0,c1,c2,c3,c4,c5,c6,c7,c8]
    h=max(len(c) for c in cs)*LH+PAD*2
    for i,c in enumerate(cs):
        f,s=fills[i][0],fills[i][1]
        if i in (2,): f='#F4FBF8'
        o.append(f'<rect x="{xs[i]}" y="{y}" width="{cols[i][1]}" height="{h}" rx="7" fill="{f}" stroke="{s}"/>')
        if c: draw(xs[i]+10,y,c)
        else: o.append(text(xs[i]+10,y+PAD+10,'—',12,MUTED))
    return h
for g,rows in ROWS:
    o.append(text(X0,y+18,g,15.5,'#2C2C2A',bold=True)); o.append(f'<line x1="{X0}" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=40
    for r in rows: y+=row(r,y)+8
# platform outside the loop
o.append(text(X0,y+18,'Platform: outside the agent loop',15.5,'#2C2C2A',bold=True)); o.append(f'<line x1="{X0}" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=40
pw=(W-80-3*16)//4; cells=[]
for name,items,key in PLATFORM:
    ls=[L(name,'#712B13',b=True)]+stat(items,pw,'#085041')
    if key: ls+=cloud([(key,NX if any(s==NX for _,s in items) else OFF)],pw)
    cells.append(ls)
for i in range(0,len(cells),4):
    hh=max(len(c) for c in cells[i:i+4])*LH+PAD*2
    for k,ls in enumerate(cells[i:i+4]):
        x=X0+k*(pw+16); o.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{hh}" rx="7" fill="#FFFFFF" stroke="#993C1D"/>'); draw(x+10,y,ls)
    y+=hh+8
# principles and how to reuse
y+=10; o.append(f'<rect x="{X0}" y="{y}" width="{W-80}" height="{40+len(PRINCIPLES)*20}" rx="10" fill="#EEEDFE" stroke="#534AB7"/>')
o.append(text(X0+16,y+24,'Principles behind every row (verbatim)',14,'#3C3489',bold=True))
for j,(t,tag) in enumerate(PRINCIPLES): o.append(tag_line(X0+16,y+46+j*20,'• '+t,tag,'#3C3489',size=12.5))
y+=40+len(PRINCIPLES)*20+16
o.append(text(X0,y+4,'Read one row left to right: the agentic concept, then the system design that carries it, the cloud service that hosts it, the data it touches, what to reuse, how to run it, and the example. Tags point to the references page; [DC] = our design choice.',12.5,'#5F5E5A',italic=True))
H=y+30
hdr=(text(X0,40,'7 · Master flow: every layer, every option, one row each',24,'#2C2C2A',bold=True)
     +text(X0,68,'Trigger to human decision in one pass. Each row joins tables 1 to 6: agentic pattern, system design, cloud, data, reuse, operations and code.',13.5,'#5F5E5A')
     +text(X0,90,'Generic: every option is on. The example in the last column is the Everything On story.',13.5,'#5F5E5A')
     +f'<text x="{W-40}" y="90" font-size="12.5" text-anchor="end"><tspan fill="{NEXT}" font-weight="bold">next</tspan><tspan fill="#5F5E5A" dx="6">= worth adding later</tspan><tspan fill="{MUTED}" dx="16">[tag] = source on the references page</tspan></text>')
open('/home/claude/out/v2/6m-master-flow.svg','w').write(svg_doc(W,H,hdr+''.join(o),defs=False)); print(H)
