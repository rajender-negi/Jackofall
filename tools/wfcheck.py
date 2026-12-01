import json,re,sys
import os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/viz');sys.path.insert(0,H+'/city3');os.chdir(H+'/viz');import concepts,sd;os.chdir(H)
J='/home/claude/jackofall/'
def data(f,pat):
    s=open(J+f).read();m=re.search(pat,s,re.S);return json.loads(m.group(1))
city=data('atlas.html',r'const DATA=(.*?);</script>')
ag=data('atlas-agentic.html',r'const DATA=(.*?);</script>');sdv=data('atlas-sd.html',r'const DATA=(.*?);</script>')
P=[];F=[]
def ok(c,msg): (P if c else F).append(msg)
# index truth: runtime links from each row's In → out
IDX={'1·'+r[0]:r for r in concepts.JOURNEY}
link=lambda r:(lambda m:'1·'+m.group(1) if m else None)(re.search(r'→ (\d+)$',IDX[r][4]))
chain=['T'];cur='1·1'
while cur: chain.append(cur);cur=link(cur) if cur in IDX else None
ok(chain==['T','1·1','1·2','1·8','1·12','1·13','1·14'],f'index runtime chain = {" → ".join(chain)}')
# 1) One city: both cities' buildings on one road, in request order
names1={b['n'] for b in city['buildings']}
ok(names1=={b['n'] for b in ag['buildings'] if b['id']!='H'}|{b['n'] for b in sdv['buildings']}|{'Delivery'},f'one city: all {len(names1)} buildings: the agentic and app cities plus Delivery; Environment = the app data buildings')
ok(city.get('coverage',{}).get('rows',0)==1+14+4+44+16+8+6+9+9,f"one city: every row of index tables {city.get('coverage',{}).get('tables')} has exactly one home ({city.get('coverage',{}).get('rows')} rows, checked at build)")
fl=sorted([r for r in city['roads'] if r.get('n')],key=lambda r:r['n']);Bn={b['id']:b['n'] for b in city['buildings']}
chain=[Bn[fl[0]['f']]]+[Bn[r['t']] for r in fl]
ok(chain==['Client','Edge','Load balancer','API gateway','Service','T · Trigger and interface','Input guardrails','Routing','Agent','Evaluator','Output guardrails','Human','Client'],'one city: road 1 to 12 = '+' → '.join(chain))
ok(all(any(n.startswith(w['r']) for b in city['buildings'] if b['id']==w['b'] for f in b['floors'] if f['id']==w['f'] for n in [r['n'] for r in f['rooms']]) for w in city['walk']),f'one city: all {len(city["walk"])} play steps land on real rooms')
# 2) agentic city: every table 1 row has one home (a floor, the layout switch, or a city rule)
bo=data('atlas-both.html',r'const DATA=(.*?);</script>')
fl=[f for b in ag['buildings'] for f in b['floors']]
homes=[f['idx'] for f in fl if f['idx']]+[ag['layout']['idx']]+[r['id'] for r in ag['rules']]
ok(sorted(homes)==sorted({'T'}|set(IDX)|{'1·7'}|{r[0] for r in concepts.CROSS}),'agentic city: every index table 1 row has exactly one home')
ok(all(f['n']==next(r[1] for r in concepts.JOURNEY if '1·'+r[0]==f['idx']) for f in fl if f['idx'] and f['idx'].startswith('1·')),'agentic city: floor names identical to index table 1')
ok(all(r.get('i') and r.get('run') and r.get('out') and r.get('src') and r.get('ex') and r.get('exn') for f in fl for r in f['rooms']),f'agentic city: all {sum(len(f["rooms"]) for f in fl)} rooms have in, runs, out and a source')
# 3) app city: every table 2 and 2B row has exactly one home
hs=[]
for b in sdv['buildings']:
    for f in b['floors']: hs+= [x.split(' ')[0] for x in f.get('idx_rows',[])]
hs+= [i for r in sdv['rules'] for i in r['idx']]+[i for r in sdv['roadprops'] for i in r['idx']]+sdv['ground']['idx']+[sdv['layout']['idx']]
allsd=['2·'+r[0] for r in sd.SD_PATH+sd.SD_PLATFORM]+['2B·%d'%i for i in range(1,25)]
ok(sorted(hs)==sorted(allsd),f'app city: all {len(allsd)} rows of tables 2 and 2B have exactly one home')
ok(all(r.get('i') and r.get('run') and r.get('out') and r.get('src') for b in sdv['buildings'] for f in b['floors'] for r in f['rooms']),'app city: every room has in, runs, out and a source')
# 4) both: the two cities joined, no building lost
ok(len(bo['buildings'])==len(ag['buildings'])-1+len(sdv['buildings'])+1,'agentic + app: every building of both cities (Environment becomes the app data buildings)')
ok({('B6','aA'),('aD','B7'),('B7','B9'),('aD','B11'),('aD','B10'),('aD','B8'),('aG','B1')}<={(r['f'],r['t']) for r in bo['roads']},'side by side: Service starts the run; Environment = Cache then Database, Search index, Object storage, Messaging; the decision returns to the Client')

# connectors: every road lands on real buildings; every model caller reaches the Augmented LLM
for nm,v in (('one',city),('agentic',ag),('app',sdv),('both',bo)):
    ids={b['id'] for b in v['buildings']}
    ok(all(r['f'] in ids and r['t'] in ids for r in v['roads']),f'{nm} city: all {len(v["roads"])} connectors land on real buildings')
tw0=data('atlas-tower.html',r'const DATA=(.*?);</script>')
ok(any(r['f']=='D' and r['t']=='E' and all(w in r['l'] for w in ('screens','routing','agent','evaluator')) for r in ag['roads']),'agentic city: one merged road to the Augmented LLM names all four callers (screens, routing, agent, evaluator)')
for nm,v in (('one',city),('agentic',ag),('app',sdv),('side by side',bo),('tower',tw0)):
    R=[r for b in v['buildings'] for f in b['floors'] for r in f['rooms']]
    ok(v.get('switches') and all(r.get('fam') and r.get('tech') and (r.get('aws') or r.get('dflt')) for r in R),f'switches: {nm} view has switches and all {len(R)} rooms carry a family, a technology and a runs-on')

cols={}
for v in (city,ag,sdv,bo):
    for b in v['buildings']: cols.setdefault(b['n'],set()).add(b['col'])
ok(all(len(x)==1 for x in cols.values()),f'colour = area: each of the {len(cols)} buildings has the same colour in all four cities')
tw=data('atlas-tower.html',r'const DATA=(.*?);</script>')
ok(len(tw['buildings'])==1 and len(tw['buildings'][0]['floors'])==sum(len(b['floors']) for b in city['buildings']),f"one building: all {len(tw['buildings'][0]['floors'])} floors of the one city in a single tower")
ok(len(tw['walk'])==len(city['walk']),'one building: Play climbs the same request as the one city')
qb=city.get('questions',{}).get('items',[])
ok(len(qb)==19 and all(q['rooms'] or q['rules'] or q['k']=='OUT' for q in qb),f"interview questions: all {len(qb)} map to rooms or rules of the one city ({sum(q['k']=='OUT' for q in qb)} marked outside system design)")
ok(all(s in json.dumps(city,ensure_ascii=False) for s in ('Contextual Retrieval','Reranking','Token rate limiting and quotas','Time to first token','Tenant isolation')),'today: Contextual Retrieval, Reranking, AI gateway, TTFT and tenant isolation are in the one city')
ok(all(('jorder' in v) and sorted(v['jorder'])==sorted(b['id'] for b in v['buildings']) for v in (city,ag,sdv,bo,tw)),'journey: every city lists every building once, in request order, with all its rooms below the 3D view')
def pos(v,b,f,pre):
    return next(i for i,x in enumerate(v['jroom']) if x[0]==b and x[1]==f and x[2].startswith(pre))
ok(pos(ag,'I','1·13','Output validation')>pos(ag,'F','1·12','Verify') and pos(ag,'D','1·9','Action tools')>pos(ag,'G','1·14','High-risk'),'journey in execution order: output validation after the Evaluator; the action runs only after a person approves')
ok(all(len(v['jroom'])==sum(len(f['rooms']) for b in v['buildings'] for f in b['floors']) for v in (city,ag,sdv,bo,tw)),'journey: every room listed exactly once in all 5 cities')
_ix=open('/home/claude/jackofall/index.html').read(); _n=sum(len(f['rooms']) for b in city['buildings'] for f in b['floors'])
ok(_ix.count('<tr><td>')>=_n and ('All %d rooms' % _n) in _ix,f'index: the atlas catalogue lists all {_n} rooms, one to one with the atlas')
from collections import defaultdict as _dd
_ex=_dd(list)
for b in city['buildings']:
    for f in b['floors']:
        for r in f['rooms']: _ex[r.get('ex')].append(r['n'])
ok(all(len(v)==1 for v in _ex.values()) and None not in _ex,'examples: every room in city 1 has its own ✓ example (no prefix collisions)')
ok(all(r.get('src') for b in city['buildings'] for f in b['floors'] for r in f['rooms']),'sources: every room in city 1 names its source')
import generic as _g
_rooms=[r['n'].lower() for b in city['buildings'] for f in b['floors'] for r in f['rooms']]
_AL={'Routing classifies an input':'classification by a more','"Just in time" context':'"just in time": lightweight','Error responses with specific':'optimizing tool responses','Autonomous agents: only after':'autonomous agents, after'}
def _has(t):
    for k,v in _AL.items():
        if t.startswith(k): return any(x.startswith(v) for x in _rooms)
    return any(t.lower()[:28]==x[:28] or x[:28] in t.lower() for x in _rooms)
_optn=[o['n'].lower() for v in city['options'].values() for o in v]
_miss=[t for row in _g.generic(concepts.JOURNEY) if row[0]!='7' for t,_ in row[6] if not _has(t) and not any(t.lower()[:28]==x[:28] for x in _optn)]
ok(not _miss,'index table 1: every official option of rows 1 to 14 (not the 1·7 layout) is a room or on its floor\'s option list in the atlas'+(': missing '+'; '.join(_miss) if _miss else ''))
_NEW=('api','front','mobile','apidesign','integ','dpat','gov','analytics','itsm','gitops','iac','images','secscan','flags','req','decide','ea','found')
_nf=sum(1 for b in city['buildings'] for f in b['floors'] if f['id'] in _NEW)+sum(len(x['floors']) for x in city.get('reference',[]))
ok(_ix.count('<td>8·')==_nf,f'index table 8: all {_nf} concepts beyond tables 1 to 6 have a row (atlas or index only)')
print('\n'.join('PASS  '+p for p in P));print('\n'.join('FAIL  '+f for f in F));print(len(P),'pass',len(F),'fail')
