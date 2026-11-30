# 6 buildings (components that run), every index.html row present once with its exact name, no duplicate items.
import json,re,copy
d=json.load(open('../towers/data.json'))
ROW={t['id']:t for t in d['towers']}
SRC=d['sources']
def floor(row,kind): return next((f['items'] for f in ROW[row]['floors'] if f['kind']==kind),[])
clean=lambda s:re.sub(r'\s*\[[A-Z]\d+\]','',re.sub(r'^(2B?|6)·\d+ ','',s))
def item(i): return [clean(i[0]),i[1],i[3] if len(i)>3 else '','',i[2] if len(i)>2 else '']
# content fixes agreed earlier: no invented agentic name on T; NIST item belongs to operate; no duplicate X4 line
TFIX=[["Agents begin with a command from, or a discussion with, a person",'on','','','A1']]
BUILD=[
 dict(key='T',rows=['T'],name='T · Trigger and interface',input=ROW['T']['input'],output='A run with the problem id',note='Pack label. Source wording: agents begin their work with either a command from, or interactive discussion with, the human user (Anthropic, Building effective agents).'),
 dict(key='guard',rows=['1·1','1·13'],name='1·1 · 1·13 Guardrails',input='Raw request in · draft story out',output='Validated request · safe, cited story'),
 dict(key='route',rows=['1·2'],name='1·2 Routing'),
 dict(key='agent',rows=['1·8','1·3','1·4','1·5','1·9','1·10','1·11'],name='1·8 Agents'),
 dict(key='llm',rows=['1·6'],name='1·6 Augmented LLM',note='Building block: the augmented LLM. Every model call in the run goes through it: Guardrails, Routing, Agents and Evaluator-optimizer (Anthropic, Building effective agents).'),
 dict(key='eval',rows=['1·12'],name='1·12 Evaluator-optimizer'),
 dict(key='human',rows=['1·14'],name='1·14 Human intervention'),
]
LENSES=[ # cross-cutting rows: they apply to buildings, they are not buildings
 dict(key='1·7',name='1·7 Orchestration',applies=['T','guard','route','agent','eval','human']),
 dict(key='X1',name='X1 Evals',applies=['T','guard','route','agent','eval','human']),
 dict(key='X2',name='X2 Writing effective tools for agents',applies=['agent']),
 dict(key='X3',name='X3 Stopping conditions',applies=['agent','eval']),
 dict(key='X4',name='X4 OWASP Top 10 for Agentic Applications · MCP Security Best Practices',applies=['T','guard','agent']),
]
APP=[('cloud','Cloud','Where it runs: AWS · Azure · GCP'),('components','Components and tools','What does the work'),('code','Code and languages','How it is built'),('sd','System design','Patterns that keep it reliable and scalable')]
seen=set();home={}
def take(lst,bkey):
    out=[]
    for i in lst:
        k=i[0].lower()
        if k in seen: continue
        seen.add(k);home[k]=bkey;out.append(i)
    return out
P={p['name']:p['items'] for p in d['platform']}
def prow(prefix): return [k for k in P if k.startswith(prefix)][0]
def pitems(prefix):
    n=prow(prefix);lab=re.sub(r'^(2B?|6)·\d+ ','',n.split(' · ')[0])
    out=[]
    for i in P[n]:
        t=re.sub(r'^([^:]+): \1: ',r'\1: ',f"{lab}: {i[0]}")
        if t=='Client: CLI today': continue          # same as 'Client: CLI' on this floor
        out.append([t,i[1],i[3] if len(i)>3 else '','',i[2] if len(i)>2 else ''])
    return out
EXTRA={'T':{'sd':pitems('2·1 ')+pitems('2·2 ')+pitems('2·3 ')+pitems('2·4 ')},
       'agent':{'sd':pitems('2B·7 ')+pitems('2B·14 ')+pitems('2B·18 ')}}
ORDER=['agent','guard','T','route','eval','human','llm']   # the main consumer keeps shared items
B={b['key']:b for b in BUILD}
for key in ORDER:
    b=B[key];app={k:[] for k,_,_ in APP}
    for r in b['rows']:
        for it in floor(r,'Cloud'): app['cloud'].append(item(it))
        for it in floor(r,'Data'): app['components'].append(item(it))
        for it in floor(r,'Tools and products'): (app['code'] if it[0].startswith('Code:') else app['components']).append(item([it[0].replace('Code: ',''),*it[1:]]))
        for it in floor(r,'System design'): app['sd'].append(item(it))
    if key=='T': app['components'].insert(0,['CLI: npm run ask','on','','',''])
    for fl,its in EXTRA.get(key,{}).items():
        for it in its: app['cloud' if re.search(r'Amazon|Azure|Google Cloud',it[0]) else fl].append(it)
    b['levels']=[dict(k=k,name=n,solves=s,band='App system design',items=take([i for i in app[k] if not re.search(r'(^|: )None\b',i[0])],key)) for k,n,s in APP]
    def top(k,n=2):
        lv=next(l for l in b['levels'] if l['k']==k);on=[re.sub(r'^[^:]{1,40}: ','',i[0]).split(' · ')[0] for i in lv['items'] if i[1]=='on'][:n]
        return ', '.join(on) if on else None
    IO={'cloud':f"Runtime platform → {top('cloud') or 'one local process today (cloud services are next)'}",
        'components':f"Cloud services → {top('components') or 'nothing extra needed'}",
        'code':f"Components → {top('code',1) or 'no code of its own'}",
        'sd':f"Code → {top('sd') or 'no extra pattern needed'}"}
    for l in b['levels']: l['io']=IO[l['k']]
    for r in sorted(b['rows'],key=lambda x:(0,int(x[2:])) if x.startswith('1·') else (-1,0)):
        its=[item(i) for i in floor(r,'Agentic concept')]
        if r=='T': its=TFIX
        if r=='1·14': its=[i for i in its if not i[0].startswith('Human-AI configuration')]
        b['levels'].append(dict(k=r,name=f"{r} {ROW[r]['name']}" if r!='T' else 'T · Trigger and interface',solves=ROW[r]['why'],io=re.sub(r'→ (\d+)$',r'→ 1·\1',f"{ROW[r]['input']} → {ROW[r]['output']}"),next=(lambda m:('1·'+m.group(1)) if m else None)(re.search(r'→ (\d+)$',ROW[r]['output'])),band='Agentic system design',items=its,src=ROW[r].get('src','')))
    gov=[]
    for r in b['rows']:
        for i in floor(r,'Operate and govern'):
            x=item(i)
            if r=='T': x=['Audit trail: who started each run, in the run folder','on','','','DC']
            if not any(g[0]==x[0] for g in gov): gov.append(x)
    if r=='1·14' or '1·14' in b['rows']: gov+= [item(i) for i in floor('1·14','Agentic concept') if i[0].startswith('Human-AI configuration')]
    b['gov']=gov
    r0=ROW[b['rows'][0]]
    b.setdefault('input',r0['input']);b.setdefault('output',re.sub(r'\s*→ \d+$','',r0['output']))
    b['why']=r0['why'];b['source']=r0.get('src','')
# lenses: their own rows' items, plus Operate and govern controls gathered once from every row
FEEDS={'1·7':['1·8'],'X1':['1·1 to 1·14'],'X2':['1·9'],'X3':['1·8'],'X4':['access and untrusted data in 1·1, 1·8, 1·9']}
for L in LENSES:
    r=L['key'];L['feeds']=FEEDS.get(r,[]);L['why']=ROW[r]['why'];L['io']=f"{ROW[r]['input']} → {ROW[r]['output']}";L['src']=ROW[r].get('src','')
    its=[]
    for f in ROW[r]['floors']:
        if f['kind']=='Operate and govern' and not r.startswith('X'): continue   # X rows keep their own controls
        for i in f['items']:
            x=item(i)
            if x[0].lower() in seen: continue
            seen.add(x[0].lower());its.append(x)
    L['items']=its
rowb={r:b['key'] for b in BUILD for r in b['rows']}
ctl={}
for r,t in ROW.items():
    for i in floor(r,'Operate and govern'):
        x=item(i)
        if r=='T': x=['Audit trail: who started each run, in the run folder','on','','','DC']
        k=x[0].split(': ')[0]
        c=ctl.setdefault(k,dict(name=k,status=x[1],details=[],src=x[4],applies=set()))
        det=x[0].split(': ',1)[1] if ': ' in x[0] else ''
        if det and det not in c['details']: c['details'].append(det)
        c['applies'].add(rowb.get(r,'all'))
OPS=dict(key='6',name='6 Operate and govern',why='Run it safely, cheaply and lawfully in production',src='',applies=sorted({a for c in ctl.values() for a in c['applies'] if a!='all'}),
 items=[[c['name']+(': '+'; '.join(c['details']) if c['details'] else ''),c['status'],'','',c['src'],sorted(a for a in c['applies'] if a!='all') or ['T','guard','route','agent','eval','human']] for c in ctl.values()])
OPS['items']=[];OPS['note']='Each control lives on the Operate and govern floor of the building it applies to';LENSES.append(OPS)
PR=[["Maintain simplicity in your agent's design",'on','','','A1',['T','guard','route','agent','eval','human']],
    ["Prioritize transparency by explicitly showing the agent's planning steps",'on','','','A1',['agent']],
    ["Carefully craft your agent-computer interface (ACI) through thorough tool documentation and testing",'on','','','A1',['agent']],
    ["Agent design foundations: Model, Tools, Instructions",'on','','','O1',['agent']]]
LENSES.insert(0,dict(key='P',name='Principles',why='The rules every building follows (Anthropic, Building effective agents; OpenAI, A practical guide to building agents)',src='',applies=['T','guard','route','agent','eval','human'],items=PR))
# guard: names must be exactly the index rows; no item twice
INDEX={'T':'Trigger and interface','1·1':'Guardrails: input validation','1·2':'Routing','1·3':'Instructions','1·4':'Context engineering','1·5':'Selecting your models','1·6':'Augmented LLM','1·7':'Orchestration','1·8':'Agents','1·9':'Tools','1·10':'Retrieval','1·11':'Memory','1·12':'Evaluator-optimizer','1·13':'Guardrails: output validation','1·14':'Human intervention','X1':'Evals','X2':'Writing effective tools for agents','X3':'Stopping conditions','X4':'OWASP Top 10 for Agentic Applications · MCP Security Best Practices'}
for r,n in INDEX.items(): assert ROW[r]['name']==n,(r,ROW[r]['name'],n)
allrows=[r for b in BUILD for r in b['rows']]+[L['key'] for L in LENSES if L['key'] not in ('6','P')]
assert sorted(allrows)==sorted(INDEX),'every index row exactly once'
texts=[i[0].lower() for b in BUILD for l in b['levels'] if l['band']=='App system design' for i in l['items']]
assert len(texts)==len(set(texts)),'duplicate app items'
norm=lambda t:re.sub(r'[^a-z0-9]+',' ',clean(t).lower()).strip()
REMOVED={norm(x) for x in ['Human-AI configuration (a NIST AI 600-1 risk)']}
def present(blob,t):
    n=norm(t);return n in blob or n.split(' ')[-1]=='' 
srcitems=[(r,i[0]) for r,t in ROW.items() for f in t['floors'] for i in f['items']]+[(p['name'],i[0]) for p in d['platform'] for i in p['items']]
NAMEOF={b['key']:b['name'] for b in BUILD}
CALLS={'MP':['llm'],'SR':['agent']};LOOPS=[('eval','agent')];USES={'guard','route','agent','eval'}
STOPS=['START','T','guard','route','agent','eval','guard','human','END'];NAMEOF['START']='START: business problem';NAMEOF['END']='END: a person decides'
RUNORDER=['START','T','guard','route','agent','eval','guard','human','END']
def INTEG_IO(k):
    # the run passes the guardrails building twice: first 1·1 (input), then 1·13 (output)
    NM={'START':'START: business problem','END':'END: a person decides'}
    def nm(i):
        x=RUNORDER[i]
        if x=='guard': return '1·1 Guardrails: input validation' if i==2 else '1·13 Guardrails: output validation'
        return NM.get(x) or next(b['name'] for b in BUILD if b['key']==x)
    if k=='llm': return 'Every model call from 1·1, 1·2, 1·8 and 1·12 → model output back to the caller'
    P=[f'In from {nm(i-1)} → out to {nm(i+1)}' for i,x in enumerate(RUNORDER) if x==k]
    if k=='guard': P=[('First pass (1·1): ','Second pass (1·13): ')[n]+t for n,t in enumerate(P)]
    return '. '.join(P)
for b in BUILD:
    k=b['key'];its=[]
    for i,s_ in enumerate(STOPS):
        if s_==k:
            its.append([f"Receives from {NAMEOF[STOPS[i-1]]}",'on','','',''])
            its.append([f"Sends to {NAMEOF[STOPS[i+1]]}",'on','','',''])
    if k in CALLS['MP']: its.append(['Calls the model provider (approved vendor; others blocked by our data policy)','on','','',''])
    if k in USES: its.append(['Makes its model calls through 1·6 Augmented LLM','on','','',''])
    if k=='llm': its.append(['Used by '+', '.join(NAMEOF[x] for x in ['guard','route','agent','eval']),'on','','',''])
    if k in CALLS['SR']: its.append(['Reads systems of record over MCP, read only; output treated as untrusted','on','','',''])
    for a,c in LOOPS:
        if a==k: its.append([f"Sends work back to {NAMEOF[c]} (up to 2 returns)",'on','','',''])
        if c==k: its.append([f"Takes returns from {NAMEOF[a]}",'on','','',''])
    if k=='agent': its+= [['1·9 Tools, 1·10 Retrieval, 1·11 Memory return to the loop (→ 1·8, → 1·4)','on','','',''],['1·3 to 1·6 are used inside every 1·8 turn; 1·7 Orchestration shapes the flow around every step','on','','','']]
    lv=[l for l in b['levels'] if l['band']=='App system design']+[dict(k='integration',name='Integration',band='Integration',solves='How this building connects to the rest of the system',io=INTEG_IO(k),items=its)]+[l for l in b['levels'] if l['band']=='Agentic system design']
    if b['gov']: lv.append(dict(k='gov',name='Operate and govern',band='Operate and govern',solves='Run it safely, cheaply and lawfully in production',io='Production use → audited, budgeted, compliant runs',items=b['gov']))
    b['levels']=lv
ROAD=[('T','T'),('guard','1·1'),('route','1·2'),('agent','1·8'),('eval','1·12'),('guard','1·13'),('human','1·14')]
link=lambda r:(lambda m:('1·'+m.group(1)) if m else None)(re.search(r'→ (\d+)$',ROW[r]['output']))
for (b1,r1),(b2,r2) in zip(ROAD,ROAD[1:]):
    assert link(r1)==r2,('chain broken',r1,link(r1),r2)
for a in ['1·3','1·4','1·5','1·6']: assert link(a)=='1·8',('used inside every 1·8 turn',a,link(a))
assert link('1·7') is None,'1·7 shapes the flow around every step, no single next step'
allrowids=set(ROW)
for b in BUILD:
    for l in b['levels']:
        if l.get('next'): assert l['next'] in allrowids,('floor points nowhere',l['name'],l['next'])
print('chain check: road and tower links match index.html')
# ---- workflow and orchestration patterns: every official pattern stands in the city, on or off ----
PAT=[
 dict(key='p-chain',name='Prompt chaining',src='A1 "Workflow: Prompt chaining"',kind='Workflow',
  io='A task → a fixed sequence of LLM calls; each call processes the output of the previous one, with checks (gates) between steps',
  when='The task splits cleanly into fixed subtasks; trade latency for accuracy',item='Prompt chaining: fixed sequence of calls'),
 dict(key='p-par',name='Parallelization: sectioning, voting',src='A1 "Workflow: Parallelization"',kind='Workflow',
  io='A task → LLMs work at the same time and their outputs are combined: sectioning splits it into independent subtasks; voting runs the same task several times',
  when='Subtasks are independent and can run in parallel, or several attempts give more confidence',item='Parallelization: sectioning, voting: independent or repeated runs'),
 dict(key='p-orch',name='Orchestrator-workers',src='A1 "Workflow: Orchestrator-workers"',kind='Workflow',
  io='A task → a central LLM breaks it into subtasks at runtime, hands them to worker LLMs and combines their results',
  when='The subtasks cannot be predicted in advance',item='Orchestrator-workers: subtasks decided at runtime'),
 dict(key='p-mgr',name='Manager pattern (agents as tools)',src='O1 "Manager pattern"',kind='Multi-agent system',
  io='A request → a central manager agent calls specialized agents through tool calls and keeps control of the conversation',
  when='One agent should control the workflow and talk to the user',item='Manager pattern: agents as tools'),
 dict(key='p-dec',name='Decentralized pattern (agents handing off to agents)',src='O1 "Decentralized pattern"',kind='Multi-agent system',
  io='A request → peer agents hand the task off to one another; the agent that receives it takes over',
  when='No single agent needs to keep control or produce the final answer',item='Decentralized pattern: agents handing off to agents'),
]
L17=next(L for L in LENSES if L['key']=='1·7')
L17['note']='Every official workflow and multi-agent pattern stands in the city: Routing and Evaluator-optimizer are buildings (on); Prompt chaining, Parallelization, Orchestrator-workers, Manager and Decentralized stand in the patterns lot (off, ready to switch on).'
for p in PAT:
    hit=[i for i in L17['items'] if i[0]==p['item']]; assert hit,('pattern item not in 1·7',p['item'])
    p['status']=hit[0][1];p['whyoff']=hit[0][2];L17['items'].remove(hit[0])
    p['why']='Not needed for this problem: '+ROW['1·7']['why'].lower()+' (A1). One agent loop with Routing and an Evaluator-optimizer covers it.'
ONPAT=[dict(key='route',name='Routing',src='A1 "Workflow: Routing"',kind='Workflow',status='on'),dict(key='eval',name='Evaluator-optimizer',src='A1 "Workflow: Evaluator-optimizer"',kind='Workflow',status='on'),dict(key='agent',name='Single-agent systems',src='O1 "Single-agent systems" · A1 "Agents"',kind='Agent',status='on')]
# ---- every concept row of index.html tables 2, 2B, 4, 5 and 6, placed once ----
import importlib.util,os
_sp=importlib.util.spec_from_file_location('catalog',os.path.join(os.path.dirname(os.path.abspath(__file__)),'catalog.py'));CATM=importlib.util.module_from_spec(_sp);_cwd=os.getcwd();_sp.loader.exec_module(CATM);os.chdir(_cwd)
for k,v in CATM.SRC.items(): SRC.setdefault(k,v)
from collections import Counter
assert all(c==1 for c in Counter(R['id'] for R in CATM.ROWS).values()),'a table row placed twice'
def crow(R): return dict(id=R['id'],table=R['table'],name=R['name'],src=R['src'],io=R['io'],why=R['why'],items=R['items'])
FLOORNAME={'sd':'System design','cloud':'Cloud','code':'Code and languages','components':'Components and tools','gov':'Operate and govern'}
for b in BUILD:
    for R in [R for R in CATM.ROWS if R['home']==b['key']]:
        lv=next((l for l in b['levels'] if l['k']==R['floor']),None)
        if lv is None:
            lv=dict(k='gov',name='Operate and govern',band='Operate and govern',solves='Run it safely, cheaply and lawfully in production',io='Production use → audited, budgeted, compliant runs',items=[]);b['levels'].append(lv)
        lv.setdefault('concepts',[]).append(crow(R))
PILLARS=dict(id='W2',table='2',name='AWS Well-Architected Framework: the six pillars',src='W2',io='',why='Each pillar and the table 2 rows that carry it',items=[
 ['Operational excellence: 2·14 Monitoring and SLOs, 2·16 Build, release, run','on','','','W2'],['Security: 2·18 Security and AI risk management','on','','','W2'],
 ['Reliability: 2·17 Reliability and recovery','on','','','W2'],['Performance efficiency: 2·13 Performance efficiency and scaling','on','','','W2'],
 ['Cost optimization: 2·19 Cost optimization','on','','','W2'],['Sustainability: 2·20 Sustainability','on','','','W2']])
PLINTHC=[PILLARS]+[crow(R)|{'floor':R['floor']} for R in CATM.ROWS if R['home']=='RUN']
# floor-to-floor connectors: each agentic floor's In → out, placed on the building that holds that floor
FE=[]
for r in ROW:
    if not (r=='T' or r.startswith('1·')): continue
    t='1·1' if r=='T' else link(r)
    if not t or t not in rowb: continue
    lab=re.sub(r'\s*→ \d+$','',ROW[r]['output']).strip() if r!='T' else 'A run with the problem id'
    n=lambda x:int(x.split('·')[1]) if '·' in x else 0
    k='feeds' if r in ('1·3','1·4','1·5','1·6') else 'loop' if r!='T' and n(t)<n(r) else 'flow'
    FE.append(dict(f=r,t=t,fb=rowb[r],tb=rowb[t],k=k,l=lab))
FE+=[dict(f='1·8',t=x,fb='agent',tb='agent',k='call',l=ROW[x]['input']) for x in ('1·9','1·10','1·11')]
FE.append(dict(f='1·12',t='1·8',fb='eval',tb='agent',k='loop',l='Feedback for another loop'))
assert all(e['fb'] in {b['key'] for b in BUILD} and e['tb'] in {b['key'] for b in BUILD} for e in FE)
print('floor connectors',len(FE),[(e['f'],e['t'],e['k']) for e in FE])
_t7=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','viz','t7.py')).read();_g={};exec(_t7[_t7.index('G=['):_t7.index('\nW=2000')],_g)
GLOSS={t.lower():re.sub(r'\s*\[[A-Z0-9, ]+\]\s*$','',d) for _,rows in _g['G'] for t,d,_r in rows}
out=dict(gloss=GLOSS,flooredges=FE,patterns=PAT,onpatterns=ONPAT,plinth_concepts=PLINTHC,buildings=BUILD,lenses=LENSES,plinth=[[re.sub(r'^(2B?|6)·\d+ ','',p['name'].split(' · ')[0])+': '+i[0],i[1],i[3] if len(i)>3 else ''] for p in d['platform'] if p['name'].startswith(('2·13','2·15','6·2','2·14','2·16','2·17')) for i in p['items']],ext=d['ext'],sources=SRC)
blob=norm(json.dumps(out,ensure_ascii=False))
def found(t):
    t=re.sub(r'^Code: ','',clean(t))
    if norm(t) in blob: return True
    parts=[p for p in t.split(': ') if p]
    return len(parts)>1 and all(norm(p) in blob for p in parts)   # merged controls keep name and each detail
missing=[(r,t) for r,t in srcitems if not found(t) and t!='CLI today' and norm(t) not in REMOVED
         and not re.search(r'(^|: )None\b',t)                        # 'None' placeholders are shown as empty floors
         and not (r=='T' and re.search(r'^(6·1 )?Trigger and interface|^CLI|^Problem trigger',t))]   # T rewording agreed earlier
print('coverage: source items',len(srcitems),'not found',len(missing))
for m in missing: print('  MISSING',m)
assert not missing,'a concept from index.html would be lost'
json.dump(out,open('blueprint3.json','w'),ensure_ascii=False)
for b in BUILD: print(b['name'].ljust(30),' | '.join(f"{l['k']}:{len(l['items'])}" for l in b['levels']),'|',b['input'][:30],'→',b['output'][:30])
for L in LENSES: print(L['name'],len(L['items']),L['applies'])

import subprocess,sys
subprocess.run([sys.executable,'indexcheck.py'],check=True)
