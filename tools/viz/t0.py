import sys; sys.path.insert(0,'.')
from common import *
W=2000; o=[]
def box(x,y,w,h,title,lines=(),col='purple',dash=False,ts=14,ls=12.5,rx=8):
    f,s,t,st=C[col]
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="1.3"{" stroke-dasharray=\"6 4\"" if dash else ""}/>')
    yy=y+22
    for l in wrap(title,w,ts*0.62): o.append(text(x+12,yy,l,ts,t,bold=True)); yy+=ts+4
    for ln in lines:
        for l in wrap(ln,w,ls*0.57): o.append(text(x+12,yy,l,ls,st)); yy+=ls+5
def zone(x,y,w,h,label,color='#888780',fill='#FFFFFF',dash='8 5'):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{color}" stroke-width="1.6" stroke-dasharray="{dash}"/>')
    o.append(text(x+16,y+26,label,15,'#2C2C2A',bold=True))
def arrow(pts,label=None,lx=None,ly=None):
    o.append(path(pts))
    if label: o.append(text(lx,ly,label,12,'#5F5E5A',italic=True))
RED='#A32D2D'
o.append(text(40,40,'0 · Big picture: an agentic system end to end (generic; example: the Everything On story)',24,'#2C2C2A',bold=True))
o.append(text(40,68,'One page that ties the pack together. Boxes carry the row numbers used in the tables: 1·N = table 1 (agentic), 2·N = table 2 (system design), 6·N = table 6 (operate and govern).',13.5,'#5F5E5A'))
o.append(text(40,90,'Red dashed lines are trust boundaries: data crossing them is either leaving our process or untrusted coming in.',13.5,'#5F5E5A'))
# Zone A trigger
zone(40,120,270,430,'Trigger and interface  6·1')
box(56,165,238,110,'A customer writes in the chat widget',['"Broken order, charged twice, money back, and the electronics return policy?"'],'blue')
box(56,295,238,140,'Event or scheduled trigger',['A webhook or event (e.g. a payment dispute) or a schedule starts a run'],'blue')
box(56,455,238,80,'Reply channel',['The chat widget streams the reply (SSE)'],'blue')
# Zone B agent
zone(340,120,1000,875,'Agentic system: stateless service  2·7   ·   containers on Kubernetes  6·2')
y1=165
box(360,y1,300,92,'1·1 Guardrails: input validation',['Rules, classifiers, moderation'],'purple')
box(690,y1,300,92,'1·2 Routing',['Damage → Orders · charge and refund → Billing · policy → Policy'],'purple')
box(1020,y1,300,92,'1·7 Orchestration',['Manager pattern: Orders, Billing, Policy agents as tools'],'purple')
arrow([(660,y1+46),(688,y1+46)]); arrow([(990,y1+46),(1018,y1+46)])
# run loop
o.append(f'<rect x="360" y="290" width="960" height="400" rx="12" fill="#F7F6FE" stroke="#534AB7" stroke-width="2"/>')
o.append(text(378,316,'1·8 Agents   ·   X3 Stopping conditions: maximum turns, a time limit and a cost budget per case',15,'#3C3489',bold=True))
o.append(text(378,338,'Each turn: build context → call model → run tools → gain ground truth → next step · exit: final-output tool, a reply with no tool call, an error or the limit',12.5,'#534AB7'))
bx=[(378,'1·3 Instructions',['A playbook per agent, from real SOPs']),(612,'1·4 Context engineering',['Smallest high-signal context; compaction; notes']),(846,'1·5 Selecting your models',['Small model to route and screen; capable model for the Manager']),(1080,'1·6 Augmented LLM',['Model + retrieval + tools + memory'])]
for x,t,l in bx: box(x,355,222,110,t,l,'core')
bx=[(378,'1·9 Tools',['Data, Action and Orchestration tools; risk-rated']),(612,'1·10 Retrieval',['Classic RAG for policy; agentic search for live data; reranking']),(846,'1·11 Memory',['Within the run; checkpoints; a memory tool across sessions']),(1080,'Planning shown',['Plan events in the trace (principle: transparency)'])]
for x,t,l in bx: box(x,480,222,110,t,l,'core')
o.append(text(378,620,'Every tool call: risk rating → schema check (poka-yoke) → timeout → result trimmed. Action tools wait for a person.',12.5,'#3C3489'))
o.append(text(378,642,'Tool output is wrapped as untrusted data (X4, ASI01 Agent Goal Hijack) before it reaches the model.',12.5,RED))
o.append(text(378,664,'A dependency down → a reduced but useful answer (2·12 graceful degradation).',12.5,'#3C3489'))
arrow([(1170,y1+92),(1170,288)])
y3=715
box(360,y3,300,120,'1·12 Evaluator-optimizer',['Checks every claim against the cited charges and policy; drops unsupported claims; sends feedback to the loop'],'purple')
box(690,y3,300,120,'1·13 Guardrails: output validation',['Policy and brand rules; PII filter: card shows last four digits'],'purple')
box(1020,y3,300,120,'1·14 Human intervention',['Rita approves the refund above the limit; the run pauses and resumes'],'amber')
arrow([(510,690),(510,713)]); arrow([(660,y3+60),(688,y3+60)]); arrow([(990,y3+60),(1018,y3+60)])
o.append(text(360,870,'Around every step: X1 Evals  ·  X2 Writing effective tools  ·  X4 OWASP Agentic Top 10 · MCP Security  ·  Principles: simplicity, transparency, careful ACI',12.5,'#3C3489'))
o.append(text(360,892,'System design inside: 2·5 Rate Limiting and Throttling  ·  2·6 Gatekeeper = schema checks  ·  2·3 API gateway and AI gateway',12.5,'#712B13'))
o.append(text(360,914,'2·10 CAP: payments read strongly consistent  ·  2·9 Cache-Aside  ·  2·12 Resilience patterns: retry, timeouts, idempotency on refunds',12.5,'#712B13'))
o.append(text(360,936,'Config and secrets in the environment (2·15)  ·  one trace per case with gen_ai.* names (2·14)  ·  least-privilege credential per backing service (6·2)',12.5,'#712B13'))
o.append(text(360,958,'In front: Client → Edge → Load balancer → API gateway → Service (table 2); the agent runs inside the Service.',12.5,'#5F5E5A',italic=True))
# arrows trigger -> agent
arrow([(294,220),(358,y1+46)]); arrow([(294,365),(330,365),(330,y1+70),(358,y1+70)])
# Zone C model provider
zone(1380,120,580,300,'Model provider: approved vendor  2·11',RED,'#FCF3F3')
box(1400,165,540,96,'Frontier model via vendor API',['Small model: routing, screening · capable model: Manager agent, Evaluator','Retries with backoff on 429 and 5xx'],'teal')
box(1400,275,540,70,'Same models through your cloud (table 4)',["Amazon Bedrock · Microsoft Foundry · Gemini Enterprise Agent Platform (check where each processes data)"],'teal')
box(1400,355,540,52,'Open-weight models self-hosted (vLLM, Ollama) where data must stay inside',[],'teal',ts=12.5)
arrow([(1320,420),(1378,260)])
# Zone D systems of record
zone(1380,450,580,500,'Systems of record over MCP (Environment)  2·11',RED,'#FCF3F3')
for i,(t,l) in enumerate([('Orders system',['orders_get: ORD-123456, items, delivery']),('Payments system',['payments_list: both charges · refund_issue after approval']),('Policy documents',['Chunked, embedded, reranked; 30-day electronics rule']),('Fulfilment',['replacement_create after approval']),('Case history',['Past cases and customer notes (memory tool)'])]):
    box(1400,495+i*72,540,64,t,l,'blue',ts=13,ls=12)
arrow([(1320,535),(1378,600)])
o.append(text(1396,880,'Anti-Corruption Layer: each adapter maps its system to the retailer\'s own model.',12.5,'#712B13'))
o.append(text(1396,902,'MCP servers pinned; each read scoped to this customer.',12.5,'#712B13'))
o.append(text(1396,924,'Credentials stay in each server\'s own env; no token passthrough (M1).',12.5,RED))
# Zone E outputs
zone(40,600,270,380,'Outputs  2·17')
box(56,645,238,190,'The resolution',['submit_resolution: refund, replacement, answer','Every claim cited','Trace with tokens and cost','Case events recorded'],'green')
box(56,850,238,110,'Rita decides',['Approves or rejects the refund; Action tools run only after approval'],'amber')
arrow([(1170,835),(1170,850),(1330,850),(1330,972),(320,972),(320,905),(296,905)])
# bottom strip
y=1030
o.append(f'<line x1="40" y1="{y}" x2="{W-40}" y2="{y}" stroke="#B4B2A9"/>')
o.append(text(40,y+30,'Operate and govern (table 6)',15,'#2C2C2A',bold=True))
items=['6·3 Testing: unit, integration, end to end','6·4 Evals as the release gate','6·5 Model lifecycle: pinned ids, test before retirement','6·6 Prompts versioned in the repo','6·7 Cost: spend per case, logged per call','6·8 AI regulation: classify risk, disclose AI','6·9 AI management system: NIST AI RMF, ISO/IEC 42001']
x=40; yy=y+46
for t in items:
    w=len(t)*6.7+28
    if x+w>W-40: x=40; yy+=44
    o.append(f'<rect x="{x}" y="{yy}" width="{w}" height="32" rx="16" fill="#EAF3DE" stroke="#3B6D11"/>'); o.append(text(x+14,yy+21,t,12.5,'#27500A')); x+=w+12
yy+=60
o.append(text(40,yy,'How the pack reads',15,'#2C2C2A',bold=True))
steps=['1 Agentic design','2 App system design','2B Catalogue','3 Integration','4 Cloud, databases, languages','5 Models and agents','6 Operate and govern','7 Master flow','Glossary','References']
x=40; yy+=16
for i,t in enumerate(steps):
    w=len(t)*6.7+28
    o.append(f'<rect x="{x}" y="{yy}" width="{w}" height="32" rx="16" fill="#EEEDFE" stroke="#534AB7"/>'); o.append(text(x+14,yy+21,t,12.5,'#3C3489')); x+=w
    if i<len(steps)-1: o.append(line(x+4,yy+16,x+26,yy+16)); x+=24
H=yy+60
open('/home/claude/out/v2/0-big-picture.svg','w').write(svg_doc(W,H,''.join(o)))
print(H)
