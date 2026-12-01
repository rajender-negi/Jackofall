# Builds 2 Agentic city, 3 App city, 4 Agentic + App from spec_agentic.py and spec_app.py, with trust checks.
# 1 Full city (atlas.html) is not touched.
import sys, os, json, copy, re
H = os.path.dirname(os.path.abspath(__file__)); VIZ = os.path.join(H, '..', 'viz')
sys.path.insert(0, VIZ); sys.path.insert(0, H)
import concepts, sd, sd2, spec_agentic, spec_app, learn_agentic, learn_app
AG, AP = copy.deepcopy(spec_agentic.CITY), copy.deepcopy(spec_app.CITY)
ERR = []

# ---- options for each agentic floor, from index table 1 (all on / next / off) ----
def opts(r):
    o = [dict(n=t, s='on', w='') for t, g in r[6]]
    o += [dict(n=x[0], s='next' if (len(x) > 3 and x[3]) else 'off', w=x[1]) for x in r[7]]
    return o
OPT = {('1·' + r[0]): opts(r) for r in concepts.JOURNEY}
OPT.update({r[0]: opts(r) for r in concepts.CROSS})
AG['options'] = OPT

# an option that is a room in the city is on (the generic city runs it), whatever the RCA example used
for b in AG['buildings']:
    for f in b['floors']:
        for o in OPT.get(f['idx'], []):
            if any(r['n'].lower()[:28] == o['n'].lower()[:28] for r in f['rooms']): o.update(s='on', w='')
# ---- check: every agentic index row has one home ----
homes = {}
def home(i, where):
    if not i: return
    if i in homes: ERR.append(f'{i} has two homes: {homes[i]} and {where}')
    homes[i] = where
for b in AG['buildings']:
    for f in b['floors']: home(f['idx'], b['n'])
home(AG['layout']['idx'], 'layout')
for r in AG['rules']: home(r['id'], 'city rule')
for i in ['T'] + ['1·' + r[0] for r in concepts.JOURNEY] + [r[0] for r in concepts.CROSS]:
    if i not in homes: ERR.append(f'agentic {i} has no home')
# room names must be official: each room name must match an index option of its floor, or a listed source phrase
EXTRA = {'A command from, or interactive discussion with, the human user', 'Moderation', 'Few-shot prompting', 'Compaction', 'Data tools', 'Action tools',
         'MCP server: Resources', 'MCP server: Tools', 'Memory', 'Exceeding failure thresholds', 'Optimizing tool responses for token efficiency'}
for b in AG['buildings']:
    for f in b['floors']:
        names = [o['n'] for o in OPT.get(f['idx'], [])]
        for r in f['rooms']:
            k = r['n'].lower()
            if r['n'] not in EXTRA and not any(n.lower().startswith(k[:28]) or k.startswith(n.lower()[:28]) for n in names):
                ERR.append(f'agentic room not in index options: {f["idx"]} {r["n"]}')
            if r['n'] in EXTRA and f['idx'] in OPT and not any(n.lower().startswith(k[:12]) or k[:12] in n.lower() for n in names):
                ERR.append(f'agentic room not in index options: {f["idx"]} {r["n"]}')
# ---- check: every app index row (2·1 to 2·20, 2B·1 to 2B·24) has exactly one home ----
SDROWS = {'2·' + r[0]: r[1] for r in sd.SD_PATH + sd.SD_PLATFORM}
SDROWS.update({r[0]: r[1] for g in ('ARCH', 'MSG', 'DATA', 'CACHE', 'REL') for r in getattr(sd2, g)})
homes = {}
for b in AP['buildings']:
    for f in b['floors']:
        rows = list(f['idx'])
        for i in f['idx']: home(i, f'{b["n"]} › {f["n"]}')
        for r in f['rooms']:
            for i in r['idx']: home(i, f'{b["n"]} › {f["n"]} › {r["n"]}'); rows.append(i)
        f['idx_rows'] = [f'{i} {SDROWS.get(i, "?")}' for i in rows]
        f['idx'] = None
for r in AP['rules']:
    for i in r['idx']: home(i, 'rule ' + r['n'])
for r in AP['roadprops']:
    for i in r['idx']: home(i, 'roads')
for i in AP['ground']['idx']: home(i, 'ground')
home(AP['layout']['idx'], 'layout')
for i in SDROWS:
    if i not in homes: ERR.append(f'app {i} {SDROWS[i]} has no home')
for i in homes:
    if i not in SDROWS: ERR.append(f'app home for unknown row {i}')
# learner layer: when / why / without on every room; walks carry the payload and the branch
def learn(C, LD, W):
    for b in C['buildings']:
        for f in b['floors']:
            for r in f['rooms']:
                if r['n'] not in LD: ERR.append(f'{C["key"]} room has no learner text: {r["n"]}'); continue
                r['w'], r['y'], r['wo'] = LD[r['n']]
    for r in (C.get('ground') or {}).get('rooms', []):
        if r['n'] in LD: r['w'], r['y'], r['wo'] = LD[r['n']]
        else: ERR.append(f'ground room has no learner text: {r["n"]}')
    extra = set(LD) - {r['n'] for b in C['buildings'] for f in b['floors'] for r in f['rooms']} - {r['n'] for r in (C.get('ground') or {}).get('rooms', [])}
    if extra: ERR.append(f'{C["key"]} learner text for unknown rooms: {extra}')
    C['walk'] = [dict(b=b, f=f, r=r, p=p, x=x) for b, f, r, p, x in W]
learn(AG, learn_agentic.L, learn_agentic.WALK); learn(AP, learn_app.L, learn_app.WALK)
# walks resolve
def walkcheck(C):
    for w in C['walk']:
        b = next((b for b in C['buildings'] if b['id'] == w['b']), None)
        f = b and next((f for f in b['floors'] if f['id'] == w['f']), None)
        if not f or not any(r['n'].startswith(w['r']) for r in f['rooms']): ERR.append(f'{C["key"]} walk step not found: {w}')
walkcheck(AG); walkcheck(AP)

# ---- extension rooms (extra.py): every executing index option, plus networking and the open gaps ----
import extra as XT
XT.add(AG, XT.AGENTIC); XT.add(AP, XT.APP)
for b in AG['buildings']:
    for f in b['floors']:
        for o in OPT.get(f['idx'], []):
            if any(r['n'].lower()[:28] == o['n'].lower()[:28] for r in f['rooms']): o.update(s='on', w='')
# ---- 4 Agentic + App: two districts on one ground, joined by real roads ----
BO = dict(key='both', file='atlas-both.html', title='Agentic + App: side by side',
          sub='The agentic city stands on the app city. A request comes in through the app, the Service building starts an agent run, the agent\'s tools read the app\'s data buildings (its Environment), and every building sends telemetry to Observability. Press Play to walk one request through both.',
          ground=dict(n=AP['ground']['n'], note='One ground under both districts', rooms=AP['ground']['rooms']),
          layout=None, roadprops=AP['roadprops'], options=OPT,
          rules=[dict(r, id=r['id']) for r in AG['rules']] + AP['rules'],
          order_note=AG['order_note'] + ' ' + AP['order_note'])
BO['layout'] = dict(n='Two layout switches', idx='', src='OpenAI, Anthropic, Azure', note='Agentic: 1·7 Orchestration (roads between agents). App: 2B·1 Architecture style (how many Service buildings).',
                    options=[('Single-agent systems', 'OpenAI', 'Agentic default'), ('Manager pattern · Decentralized pattern', 'OpenAI', 'Agentic alternatives'),
                             ('Monolith', 'Common term', 'App default for this view'), ('Microservices · Event-driven · Serverless', 'Azure, AWS', 'App alternatives')])
bs = []
for b in AG['buildings']:
    if b['id'] == 'H': continue          # the Environment is the app city's data buildings here
    nb = copy.deepcopy(b); nb['id'] = 'a' + b['id']; nb['pos'] = (b['pos'][0] + 0.8, b['pos'][1] - 6.2); bs.append(nb)
bs += copy.deepcopy(AP['buildings'])
BO['buildings'] = bs
BO['roads'] = [dict(r, f='a' + r['f'], t='a' + r['t'], **({'n': 'A%d' % r['n']} if r.get('n') else {})) for r in AG['roads'] if 'H' not in (r['f'], r['t'])] + [r for r in AP['roads'] if r['k'] != 'telemetry'] + [
    dict(f='B6', t='aA', l='Service starts an agent run', k='join'), dict(f='aD', t='B7', l='Data tools read, cache first (Environment)', k='join'),
    dict(f='B7', t='B9', l='On a miss: the database', k='call'), dict(f='aD', t='B8', l='Action tools: an async change (Environment)', k='join'),
    dict(f='aD', t='B11', l='Agentic search (Environment)', k='join'), dict(f='aD', t='B10', l='Documents (Environment)', k='join'),
    dict(f='aG', t='B1', l='The decision goes back to the user', k='join'), dict(f='aE', t='B13', l='Model call telemetry', k='telemetry'),
    dict(f='B6', t='B13', l='Telemetry (every building sends; one road drawn)', k='telemetry')]
BO['roads'] += [dict(f='aE', t='B4', l='Model calls through the AI gateway', k='join'), dict(f='aD', t='B9', l='Long-term memory: stored outside the context', k='join')]
BO['districts'] = [dict(n='Agentic district', sub='Building = a part of the agent that runs', col='#8B7CF6', box=(-0.7, -7.9, 8.6, 4.4)),
                   dict(n='App district', sub='Building = a part a request passes through', col='#7DD3FC', box=(-0.7, -3.3, 10.0, 5.4))]
ENV = {'H1': [('B7', 'cstrat', 'Cache-Aside'), ('B9', 'repl', 'Read replicas')], 'H2': [('B8', 'dtx', 'Transactional')]}
aw = []
for w in AG['walk']:
    if w['b'] == 'H':
        for i, (b, f, r) in enumerate([('B11', 'query', 'Full-text')] if w['p'].startswith('A search') else ENV[w['f']]): aw.append(dict(w, b=b, f=f, r=r, x=(w['x'] + ' ' if w['x'] else '') + ('(the agent\'s Environment is the app\'s own data buildings)' if i == 0 else 'On a cache miss')))
    else: aw.append(dict(w, b='a' + w['b']))
aw[0] = dict(aw[0], p='The routed request: the Service starts an agent run')
cut = next(i for i, w in enumerate(AP['walk']) if w['b'] == 'B6') + 1
BO['walk'] = AP['walk'][:cut] + aw + [w for w in AP['walk'] if w['b'] == 'B13'] + [dict(AP['walk'][-1], p='The decision and the story, back to the user')]
walkcheck(BO)

# ---- Delivery building and the language floor in views 2, 3 and 4 too (same content as city 1) ----
import spec_all as _sa
for _f in _sa.DELIVERY['floors']:
    for _r in XT.OPS.get(_f['id'], []): _f['rooms'].append(_sa.R(*_r[:8], []))
for _r in XT.COSTX: _sa.COST['rooms'].append(_sa.R(*_r[:8], []))
for _C in (AP, BO): next(b for b in _C['buildings'] if b['id'] == 'B13')['floors'].append(copy.deepcopy(_sa.COST))
def delivery(pos):
    d = copy.deepcopy(_sa.DELIVERY); d['floors'].insert(0, _sa.cloudfloor(_sa.CLOUD['OPS1'])); d['pos'] = pos
    for f in d['floors']:
        if f['id'] == 'brr': f['idx_rows'] = [f'{i} {SDROWS[i]}' for i in ('2·15', '2·16')]
    return d
def p1fix(rules):
    return [dict(r, idx=[i for i in r.get('idx', []) if i not in ('2·15', '2·16')], note=(r.get('note', '') + '; Config and Build, release, run live in the Delivery building').lstrip('; ')) if r['id'] == 'P1' else r for r in rules]
def archb(pos):
    d = copy.deepcopy(_sa.ARCH); d['pos'] = pos; return d
for _C, _p in ((BO, (0, -1.6)),):
    _C['buildings'].append(archb(_p)); _C['roads'].append(dict(f='OPS2', t='OPS1', l='Requirements, decisions and guardrails shape every release', k='call'))
next(b for b in AP['buildings'] if b['id'] == 'B6')['floors'].append(copy.deepcopy(_sa.LANGS))
BO['buildings'].append(delivery((1.4, -1.6))); BO['roads'] += [dict(f='OPS1', t='B6', l='Release: a tested, versioned build', k='call'),
    dict(f='OPS1', t='aD', l='Release: a tested, versioned agent', k='call'), dict(f='B13', t='OPS1', l='Production monitoring and user feedback become new eval tasks', k='telemetry')]
BO['rules'] = p1fix(BO['rules'])
next(b for b in BO['buildings'] if b['id'] == 'B6')['floors'].append(copy.deepcopy(_sa.LANGS))
for _C in (AP, BO):
    _b = {b['id']: b for b in _C['buildings']}
    _b['B1']['floors'] += [copy.deepcopy(_sa.FRONT), copy.deepcopy(_sa.MOBILE)]
    _b['B12']['floors'].append(copy.deepcopy(_sa.ANALYTICS)); _b['B13']['floors'].append(copy.deepcopy(_sa.ITSM))
# ---- 1 One city: generic agentic + app system, interleaved on one road in request order; colour = area ----
RC = dict(key='city', file='atlas.html', title='Agentic + App: one city',
    sub='One generic system: an app with an agent inside it. A request walks one road through app buildings (blue) and agentic buildings (violet); the agent\'s Environment is the app\'s own data buildings; telemetry goes to Observability (pink). Colour = area. Press Play to walk one request.',
    ground=dict(n=AP['ground']['n'], note='One cloud ground under the whole system', rooms=AP['ground']['rooms'], idx=AP['ground']['idx']),
    layout=BO['layout'], roadprops=AP['roadprops'], options=OPT, rules=BO['rules'], order_note=BO['order_note'])
POS1 = {'B1': (0, 0), 'B2': (1, 0), 'B3': (2, 0), 'B4': (3, 0), 'B5': (3, -1.45), 'B6': (4.3, 0), 'B13': (4.3, -1.55), 'B8': (4.3, 1.6), 'B12': (4.3, 3.0),
        'aA': (5.5, 0), 'aB': (6.5, 0), 'aC': (7.5, 0), 'aD': (9.0, 0), 'aE': (9.0, -1.55), 'aF': (10.5, 0), 'aG': (11.7, 0),
        'B7': (7.6, 1.65), 'B9': (9.0, 1.75), 'B11': (10.4, 1.65), 'B10': (9.0, 3.15)}
RC['buildings'] = []
for b in BO['buildings']:
    if b['id'] in ('OPS1', 'OPS2'): continue
    nb = copy.deepcopy(b); nb['pos'] = POS1[b['id']]; RC['buildings'].append(nb)
RC['roads'] = [
    dict(f='B1', t='B2', l='Request (HTTPS)', k='flow', n=1), dict(f='B2', t='B3', l='Request to the origin', k='flow', n=2),
    dict(f='B3', t='B4', l='Request to a healthy gateway', k='flow', n=3), dict(f='B4', t='B5', l='Token check', k='call'),
    dict(f='B4', t='B6', l='Routed request', k='flow', n=4), dict(f='B6', t='aA', l='The Service starts an agent run', k='flow', n=5),
    dict(f='aA', t='aB', l='The request', k='flow', n=6), dict(f='aB', t='aC', l='Screened request', k='flow', n=7),
    dict(f='aC', t='aD', l='Request on a specialized path', k='flow', n=8), dict(f='aD', t='aF', l='Draft answer', k='flow', n=9),
    dict(f='aF', t='aD', l='Feedback for another loop', k='loop'), dict(f='aF', t='aB', l='Accepted answer to 1·13', k='flow', n=10),
    dict(f='aB', t='aG', l='Safe output and any proposed action', k='flow', n=11), dict(f='aG', t='B1', l='Response and the decision, back to the user', k='flow', n=12),
    dict(f='aD', t='aE', l='Model call', k='call'), dict(f='aB', t='aE', l='Model call: safety and relevance screens', k='call'),
    dict(f='aC', t='aE', l='Model call: only when the rules cannot route', k='call'), dict(f='aF', t='aE', l='Model call: the evaluator', k='call'),
    dict(f='aD', t='B7', l='Data tools read, cache first (Environment)', k='call'), dict(f='B7', t='B9', l='On a miss: the database', k='call'),
    dict(f='aD', t='B11', l='Agentic search (Environment)', k='call'), dict(f='aD', t='B10', l='Documents (Environment)', k='call'),
    dict(f='aD', t='aG', l='Approve before an action', k='approve'), dict(f='aG', t='aD', l='Approved: the action tool runs', k='approve'),
    dict(f='aD', t='B8', l='Action tools: an async change (Environment)', k='call'), dict(f='B8', t='B12', l='Events to process', k='call'),
    dict(f='B9', t='B11', l='Index for search', k='call'),
    dict(f='B12', t='B11', l='Ingestion: documents chunked and embedded into the index', k='call'),
    dict(f='aE', t='B4', l='Model calls through the AI gateway', k='call'),
    dict(f='aD', t='B9', l='Long-term memory: stored outside the context', k='call'),
    dict(f='B6', t='B13', l='Telemetry (every building sends; one road drawn)', k='telemetry'), dict(f='aE', t='B13', l='Model call telemetry', k='telemetry')]
# one request on the one road: in through the app, the agent run inside the Service, its Environment = the app's data buildings, back to the user
ENV1 = {'H1': [('B7', 'cstrat', 'Cache-Aside'), ('B9', 'repl', 'Read replicas')], 'H2': [('B8', 'dtx', 'Transactional')]}
w1 = []
for w in AG['walk']:
    if w['b'] == 'H':
        for i, (b, f, r) in enumerate([('B11', 'query', 'Full-text')] if w['p'].startswith('A search') else ENV1[w['f']]):
            w1.append(dict(w, b=b, f=f, r=r, x=(w['x'] + ' ' if w['x'] else '') + ('(the agent\'s Environment is the app\'s own data buildings)' if i == 0 else 'On a cache miss')))
    else: w1.append(dict(w, b='a' + w['b']))
w1[0] = dict(w1[0], p='The routed request: the Service starts an agent run')
cut = next(i for i, w in enumerate(AP['walk']) if w['b'] == 'B6') + 1
RC['walk'] = AP['walk'][:cut] + w1 + [w for w in AP['walk'] if w['b'] == 'B13'] + [dict(AP['walk'][-1], p='The response and the decision, back to the user')]
walkcheck(RC)
# ---- City 1 holds every concept: tables 4, 5 and 6 added, each row with one home; floors coloured by category ----
import spec_all
CB = {b['id']: b for b in RC['buildings']}
for bid, rooms in spec_all.CLOUD.items():
    if bid in CB: CB[bid]['floors'].insert(0, spec_all.cloudfloor(rooms))
dbf = next(f for f in CB['B9']['floors'] if f['id'] == 'model'); dbf['rooms'] = spec_all.DBTYPES
# fix 1: vector search has one home in city 1 (the Search index cloud room); the query room is full-text only
for r in next(f for f in CB['B11']['floors'] if f['id'] == 'query')['rooms']:
    if r['n'].startswith('Full-text search'): r.update(n='Full-text search', y='Ranked results by words.', wo='Only exact matches.')
CB['aE']['floors'].append(spec_all.MODELS); CB['aD']['floors'].append(spec_all.ECO)
dl = copy.deepcopy(spec_all.DELIVERY); dl['floors'].insert(0, spec_all.cloudfloor(spec_all.CLOUD['OPS1'])); RC['buildings'].append(dl)
next(f for f in CB['aA']['floors'] if f['idx'] == 'T')['also'] = '6·1'
RC['roads'].append(dict(f='OPS1', t='B6', l='Release: a tested, versioned build', k='call'))
RC['buildings'].append(copy.deepcopy(spec_all.ARCH)); RC['roads'].append(dict(f='OPS2', t='OPS1', l='Requirements, decisions and guardrails shape every release', k='call'))

RC['roads'].append(dict(f='B13', t='OPS1', l='Production monitoring and user feedback become new eval tasks', k='telemetry'))
RC['rules'] = [dict(r, idx=[i for i in r.get('idx', []) if i not in ('2·15', '2·16')], note=(r.get('note', '') + ('; Config and Build, release, run live in the Delivery building' if r['id'] == 'P1' and 'Delivery building' not in r.get('note', '') else '')).lstrip('; '))
               for r in RC['rules']] + spec_all.GOVERN_RULES
RC['roadprops'] = RC['roadprops'] + [spec_all.INTEROP]
RC['layout'] = dict(RC['layout'], idx='1·7 · 2B·1')
for b in RC['buildings']:
    for f in b['floors']:
        cat = f.get('cat') or ('ops' if b['id'] in ('B13', 'OPS1') else 'app' if re.fullmatch(r'B\d+', b['id']) else 'agentic')
        f['cat'] = cat
        if cat in ('cloud', 'lang', 'model'): f['col'] = spec_all.CAT[cat][1]
        else: f.pop('col', None)
RC['title'] = 'All concepts: one city'
RC['sub'] = ('Every concept in one generic city: the components of the agentic city (violet shades) and the app city (blue shades) build the system together, end to end. '
             'Each building keeps its colour from its own city; cloud (teal), language (yellow) and model (lime) floors show what each component runs on. One request walks one road; press Play.')
# every index row of tables 1, 2, 2B, 4, 5 and 6 has exactly one home in city 1
H1 = []
for b in RC['buildings']:
    for f in b['floors']:
        if f.get('idx') and b['id'].startswith('a'): H1.append(f['idx'])
        if f.get('also'): H1.append(f['also'])
        H1 += [x.split(' ')[0] for x in f.get('idx_rows', [])]
        for r in f['rooms']: H1 += r.get('idx', []) if not re.fullmatch(r'B\d+', b['id']) or any(str(i).startswith(('4·', '5·', '6·', '2·15', '2·16')) for i in r.get('idx', [])) else []
H1 += [i for r in RC['rules'] for i in (r.get('idx') or [])] + [r['id'] for r in RC['rules'] if r['id'].startswith('X')]
H1 += [i for r in RC['roadprops'] for i in r['idx']] + RC['ground'].get('idx', []) + ['1·7', '2B·1']
EXP = ['T'] + ['1·' + r[0] for r in concepts.JOURNEY if r[0] != '7'] + ['1·7'] + [r[0] for r in concepts.CROSS] + list(SDROWS) + spec_all.ALL_ROWS
from collections import Counter
cnt = Counter(H1)
dups = [k for k, v in cnt.items() if v > 1]; miss = [k for k in EXP if k not in cnt]; extra = [k for k in cnt if k not in EXP]
if dups: ERR.append(f'city 1 duplicates: {dups}')
if miss: ERR.append(f'city 1 missing: {miss}')
if extra: ERR.append(f'city 1 unknown homes: {extra}')
RC['coverage'] = dict(rows=len(EXP), tables='1, 2, 2B, 4, 5, 6')

# ---- LEAN (1 Dec): the 3D city shows what runs. AWS is the default cloud (Azure and Google Cloud removed for now).
# Cloud, language and model floors become equipment lines; platform practices and Architecture practice move to
# index table 8 (DATA.reference); guidance options leave the rooms and stay on each floor's option list. ----
FOLD = {'cloud', 'lang', 'front', 'mobile', 'models', 'eco'}
REFF = {'itsm', 'analytics', 'gov', 'images', 'secscan', 'flags', 'req', 'decide', 'ea', 'found'}
REFR = {'Load testing', 'Chaos engineering', 'End-to-end and API tests: Playwright · Jest · pytest · Postman', 'Fine-tuning',
        'Model serving: vLLM · KServe · managed endpoints', 'Budgets and cost anomaly alerts', 'Cost allocation tags'}
GUIDE = ('Use existing documents', 'Prompt agents to break down tasks', 'Define clear actions', 'Capture edge cases', 'Structured note-taking',
         'Sub-agent architectures', 'Set up evals to establish', 'Focus on meeting your accuracy target', 'Optimizing single LLM calls',
         'Autonomous agents, after', 'Choosing the right tools', 'Namespacing your tools', 'Returning meaningful context', 'Prompt-engineering your tool',
         'Use direct quotes', 'Best-of-N verification', 'Chain-of-thought verification', 'Iterative refinement', 'External knowledge restriction',
         'Continuous monitoring', 'Chain safeguards', 'Human-AI configuration')
EQADD = {'models': 'Models', 'eco': 'Agent frameworks and ecosystem', 'front': 'Web frameworks', 'mobile': 'Mobile'}
def aws_only(e):
    parts = [p for p in e.split(' | ') if not p.startswith(('Azure:', 'Google Cloud:'))]
    parts = ['AI gateway: Guidance for Multi-Provider Generative AI Gateway on AWS · LiteLLM proxy (self-managed)' if p.startswith('AI gateway:') else p for p in parts]
    return ' | '.join(parts)
def lean(C):
    ref = []
    C['buildings'] = [b for b in C['buildings'] if b['id'] != 'OPS2' or ref.append(dict(b=b['n'], floors=b['floors'], equip=b.get('equip')))]
    C['roads'] = [r for r in C['roads'] if 'OPS2' not in (r['f'], r['t'])]
    for b in C['buildings']:
        if b.get('equip'): b['equip'] = aws_only(b['equip'])
        keep = []
        for f in b['floors']:
            if f['id'] in FOLD:
                if f['id'] in EQADD:
                    add = EQADD[f['id']] + ': ' + ', '.join(r['n'] for r in f['rooms'])
                    if add.split(':')[0] not in (b.get('equip') or ''): b['equip'] = ((b.get('equip') + ' | ') if b.get('equip') else '') + add
                continue
            if f['id'] in REFF:
                ref.append(dict(b=b['n'], floors=[f])); continue
            moved = [r for r in f['rooms'] if r['n'] in REFR]
            if moved: ref.append(dict(b=b['n'], floors=[dict(f, rooms=moved)]))
            f['rooms'] = [r for r in f['rooms'] if r['n'] not in REFR and not r['n'].startswith(GUIDE)]
            if f['rooms']: keep.append(f)
        b['floors'] = keep
    C['reference'] = ref
for _C in (AG, AP, BO, RC): lean(_C)

# ---- AUDIT (1 Dec): split the mixed Integration floor; Harmlessness screens is a note; non-runtime rooms to index only ----
REF2 = {'Message Batches API', 'Flow hash', 'Deployment Stamps', 'Horizontal Pod Autoscaler', 'Windowed processing'}
def audit(C):
    Bi = {b['id']: b for b in C['buildings']}
    agent_ids = {'B': 'aB', 'D': 'aD', 'E': 'aE'}
    for b in C['buildings']:
        keep = []
        for f in b['floors']:
            if f['id'] == 'apidesign': C['reference'].append(dict(b=b['n'], floors=[f])); continue
            mv = [r for r in f['rooms'] if r['n'] in REF2]
            if mv: C['reference'].append(dict(b=b['n'], floors=[dict(f, rooms=mv)]))
            f['rooms'] = [r for r in f['rooms'] if r['n'] not in REF2]
            if f['id'] == 'integ':
                st = [r for r in f['rooms'] if r['n'].startswith('Streaming responses')]
                cf = [r for r in f['rooms'] if r['n'].startswith('External Configuration Store')]
                f['rooms'] = [r for r in f['rooms'] if r not in st and r not in cf]; f['n'] = 'Integration'
                if st: keep.append(dict(id='resp', n='Responses', idx=None, src='Anthropic, IETF', rooms=st))
                if cf:
                    dl = Bi.get('OPS1')
                    if dl: next(x for x in dl['floors'] if x['id'] == 'brr')['rooms'].extend(cf)
                    else: C['reference'].append(dict(b=b['n'], floors=[dict(f, rooms=cf, n='Configuration')]))
            hs = [r for r in f['rooms'] if r['n'].startswith('Harmlessness screens')]
            if hs:
                f['rooms'] = [r for r in f['rooms'] if r not in hs]
                sc = next((r for r in f['rooms'] if r['n'].startswith('Safety classifier')), None)
                if sc: sc['m'] = ((sc.get('m') or '') + ' Anthropic calls the same idea "Harmlessness screens": a lightweight model pre-screens input.').strip()
            if f['rooms']: keep.append(f)
        b['floors'] = keep
    # connectors: one model-call road from the Agent; Delivery releases the agent too; AI gateway road reads as pass-through
    llm = next((b['id'] for b in C['buildings'] if b['n'] == 'Augmented LLM'), None)
    agent = next((b['id'] for b in C['buildings'] if b['n'] == 'Agent'), None)
    if llm and agent:
        C['roads'] = [r for r in C['roads'] if not (r['t'] == llm and r.get('k', 'call') == 'call' and r['f'] != agent)]
        for r in C['roads']:
            if r['f'] == agent and r['t'] == llm: r['l'] = 'Model calls (screens, routing, agent, evaluator)'
    for r in C['roads']:
        if r['l'] == 'Model calls through the AI gateway': r['l'] = 'Model calls pass through the AI gateway to the model provider'
    if 'OPS1' in Bi and agent and not any(r['f'] == 'OPS1' and r['t'] == agent for r in C['roads']):
        C['roads'].append(dict(f='OPS1', t=agent, l='Release: a tested, versioned agent', k='call'))
for _C in (AG, AP, BO, RC): audit(_C)
# ---- split Guardrails into Input guardrails and Output guardrails (OpenAI Agents SDK names), so the main road runs left to right ----
POSI = {'agentic': {'A': (0, 0), 'B': (1, 0), 'C': (2, 0), 'D': (3.6, 0), 'E': (3.0, 1.5), 'H': (4.3, 1.5), 'F': (5.2, 0), 'I': (6.4, 0), 'G': (7.6, 0)},
        'city': {'aE': (10.2, -1.6), 'aF': (10.5, 0), 'aI': (11.7, 0), 'aG': (12.9, 0)}}
STEP = {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'F': 5, 'I': 6, 'G': 7}
def split_guard(C, pre):
    Bi = {b['id']: b for b in C['buildings']}; bid, nid = pre + 'B', pre + 'I'
    b = Bi.get(bid)
    if not b: return
    out = [f for f in b['floors'] if f['id'] == '1·13']; b['floors'] = [f for f in b['floors'] if f['id'] != '1·13']; b['n'] = 'Input guardrails'
    nb = copy.deepcopy(b); nb.update(id=nid, n='Output guardrails', floors=out)
    i = next(k for k, x in enumerate(C['buildings']) if x['id'] == pre + 'F'); C['buildings'].insert(i + 1, nb)
    for r in C['roads']:
        if r['f'] == pre + 'F' and r['t'] == bid: r['t'] = nid; r['l'] = 'Accepted answer'
        elif r['f'] == bid and r['t'] == pre + 'G': r['f'] = nid
    for w in C['walk']:
        if w['b'] == bid and w['f'] == '1·13': w['b'] = nid
    if C['key'] == 'agentic':
        for x in C['buildings']: x['pos'] = POSI['agentic'][x['id']]; x['step'] = STEP.get(x['id'])
        for r in C['roads']: r.pop('n', None)
    elif C['key'] == 'both':
        for x in C['buildings']:
            if re.fullmatch(r'a[A-I]', x['id']): x['pos'] = (POSI['agentic'][x['id'][1:]][0] + 0.8, POSI['agentic'][x['id'][1:]][1] - 6.2)
        C['districts'][0]['box'] = (-0.7, -7.9, 9.9, 4.4)
    elif C['key'] == 'city':
        for x in C['buildings']:
            if x['id'] in POSI['city']: x['pos'] = POSI['city'][x['id']]
for _C, _p in ((AG, ''), (BO, 'a'), (RC, 'a')): split_guard(_C, _p)
# ---- layout pass: nothing tall hides another building; one step label per building on the request path; no road number badges ----
def relayout(C):
    Bi = {b['id']: b for b in C['buildings']}
    mv = {'sd': {'B5': (3, 1.9), 'B8': (5.8, 2.0), 'B10': (7.2, 2.0), 'B12': (8.6, 2.0)},
          'both': {'B5': (3, 1.9), 'B8': (5.8, 2.0), 'B10': (7.2, 2.0), 'B12': (8.6, 2.0), 'aE': (6.6, -4.7)},
          'city': {'B5': (3, 1.6), 'B8': (5.4, -1.7), 'B9': (8.0, -1.7), 'B10': (11.0, 1.8)}}.get(C['key'], {})
    for k, v in mv.items():
        if k in Bi: Bi[k]['pos'] = v
    chain = {'agentic': ['A', 'B', 'C', 'D', 'F', 'I', 'G'], 'sd': ['B1', 'B2', 'B3', 'B4', 'B6', 'B9'],
             'both': ['B1', 'B2', 'B3', 'B4', 'B6', 'aA', 'aB', 'aC', 'aD', 'aF', 'aI', 'aG']}
    chain['city'] = chain['both']
    ch = chain.get(C['key'], [])
    for r in C['roads']: r.pop('n', None)
    C['hideNums'] = True   # the step number is drawn on the building itself
    for i, b in enumerate(ch, 1):
        Bi[b]['step'] = f'Step {i}'
        if i > 1:
            rd = next((r for r in C['roads'] if r['f'] == ch[i - 2] and r['t'] == b), None)
            if rd: rd['n'] = i
            else: ERR.append(f'{C["key"]}: no road {ch[i-2]} -> {b} for step {i}')
    for r in C['roads']:
        if C['key'] == 'city' and r['f'] == 'aG' and r['t'] == 'B1': r['stub'] = True; r['l'] = 'Response and the decision, back to the Client (Step 1)'
for _C in (AG, AP, BO, RC): relayout(_C)

# ---- SWITCHES (1 Dec): every room has one family + one technology (official name) and "runs on" (AWS, or the default) ----
OA, AN = 'OpenAI', 'Anthropic'
FAMS = [('Agentic AI', [('Orchestration', OA), ('Models', OA), ('Tools', OA), ('Instructions', OA), ('Context engineering', AN), ('Guardrails', OA), ('Human intervention', OA), ('Evals', AN)]),
        ('App system design', [('Networking & Content Delivery', 'AWS'), ('Security & Identity', 'AWS'), ('Compute', 'AWS'), ('Reliability', 'AWS Well-Architected'), ('Application Integration', 'AWS')]),
        ('Data', [('Databases', 'AWS'), ('Storage', 'AWS'), ('Analytics', 'AWS')]),
        ('Operate', [('Observability', 'OpenTelemetry'), ('Developer Tools', 'AWS'), ('FinOps', 'FinOps Foundation')]),
        ('Cloud (AWS)', [('Global infrastructure', 'AWS'), ('Disaster recovery', 'AWS')])]
FAMOF = {t: f for f, ts in FAMS for t, _ in ts}
CODE = ('in your code', 'in your code')
FT = {  # (building name, floor id) -> (technology, AWS runs-on, default runs-on)
 ('T · Trigger and interface', 'T'): ('Orchestration', 'Amazon EventBridge (events and schedules)', 'Kubernetes CronJob, webhooks'),
 ('Routing', '1·2'): ('Orchestration',) + CODE, ('Agent', '1·8'): ('Orchestration', 'in your code or framework (LangGraph)', 'in your code or framework (LangGraph)'),
 ('Evaluator', '1·12'): ('Orchestration',) + CODE, ('Agent', '1·3'): ('Instructions', 'prompt files in your repository', 'prompt files in your repository'),
 ('Agent', '1·4'): ('Context engineering',) + CODE, ('Agent', '1·10'): ('Context engineering', 'Amazon OpenSearch Service, Amazon Bedrock Knowledge Bases', 'OpenSearch or pgvector'),
 ('Agent', '1·11'): ('Context engineering', 'Amazon DynamoDB', 'PostgreSQL or Redis'), ('Agent', '1·5'): ('Models', 'Amazon Bedrock', 'Claude API direct'),
 ('Augmented LLM', '1·6'): ('Models', 'Amazon Bedrock', 'Claude API direct, or open-weight models with vLLM or Ollama'),
 ('Augmented LLM', 'api'): ('Models', 'Amazon Bedrock', 'Claude API direct'), ('Agent', '1·9'): ('Tools', 'MCP servers on Amazon ECS', 'MCP servers'),
 ('Environment', 'H1'): ('Tools', 'MCP servers on Amazon ECS', 'MCP servers'), ('Environment', 'H2'): ('Tools', 'MCP servers on Amazon ECS', 'MCP servers'),
 ('Input guardrails', '1·1'): ('Guardrails', 'Amazon Bedrock Guardrails', 'in your code with a small model'), ('Output guardrails', '1·13'): ('Guardrails', 'Amazon Bedrock Guardrails', 'in your code'),
 ('Human', '1·14'): ('Human intervention', 'in your code or framework (LangGraph interrupt)', 'in your code or framework (LangGraph interrupt)'),
 ('Client', 'client'): ('Networking & Content Delivery', 'the browser or app', 'the browser or app'), ('Edge', 'dns'): ('Networking & Content Delivery', 'Amazon Route 53', 'BIND or your DNS provider'),
 ('Edge', 'cdn'): ('Networking & Content Delivery', 'Amazon CloudFront', 'NGINX as a cache, or Cloudflare'), ('Load balancer', 'l7'): ('Networking & Content Delivery', 'Application Load Balancer', 'NGINX or HAProxy'),
 ('Load balancer', 'hc'): ('Networking & Content Delivery', 'Application Load Balancer', 'NGINX or HAProxy'), ('API gateway', 'groute'): ('Networking & Content Delivery', 'Amazon API Gateway', 'Kong or NGINX'),
 ('API gateway', 'gagg'): ('Networking & Content Delivery', 'Amazon API Gateway', 'Kong or NGINX'), ('API gateway', 'goff'): ('Security & Identity', 'Amazon API Gateway', 'Kong or NGINX'),
 ('API gateway', 'gk'): ('Security & Identity', 'Amazon API Gateway', 'Kong or NGINX'), ('API gateway', 'aigw'): ('Models', 'Guidance for Multi-Provider Generative AI Gateway on AWS', 'LiteLLM proxy'),
 ('Identity provider', 'authn'): ('Security & Identity', 'Amazon Cognito', 'Keycloak'), ('Identity provider', 'authz'): ('Security & Identity', 'Amazon Cognito, AWS IAM', 'Keycloak'),
 ('Service', 'stateless'): ('Compute', 'Amazon ECS on AWS Fargate, or Amazon EKS', 'Kubernetes'), ('Service', 'scale'): ('Compute', 'Amazon EC2 Auto Scaling, Amazon ECS', 'Kubernetes'),
 ('Service', 'resil'): ('Reliability',) + CODE, ('Service', 'integ'): ('Application Integration',) + CODE, ('Service', 'resp'): ('Application Integration',) + CODE,
 ('Cache', 'cstrat'): ('Databases', 'Amazon ElastiCache', 'Redis'), ('Messaging', 'mq'): ('Application Integration', 'Amazon SQS', 'RabbitMQ'),
 ('Messaging', 'pubsub'): ('Application Integration', 'Amazon SNS', 'RabbitMQ'), ('Messaging', 'stream'): ('Application Integration', 'Amazon MSK', 'Apache Kafka'),
 ('Messaging', 'deliv'): ('Application Integration', 'Amazon SQS', 'RabbitMQ'), ('Messaging', 'dtx'): ('Application Integration',) + CODE,
 ('Database', 'model'): ('Databases', 'Amazon RDS, Amazon DynamoDB', 'PostgreSQL, MongoDB'), ('Database', 'repl'): ('Databases', 'Amazon RDS', 'PostgreSQL'),
 ('Database', 'part'): ('Databases', 'Amazon DynamoDB', 'PostgreSQL or Cassandra'), ('Database', 'cons'): ('Databases', 'Amazon RDS, Amazon DynamoDB', 'PostgreSQL'),
 ('Database', 'consensus'): ('Databases', 'managed by the database service', 'etcd or the database itself'), ('Database', 'dpat'): ('Databases', 'Amazon RDS, Amazon DynamoDB', 'PostgreSQL'),
 ('Object storage', 'obj'): ('Storage', 'Amazon S3', 'MinIO'), ('Object storage', 'life'): ('Storage', 'Amazon S3', 'MinIO'),
 ('Search index', 'index'): ('Analytics', 'Amazon OpenSearch Service', 'OpenSearch or Elasticsearch'), ('Search index', 'query'): ('Analytics', 'Amazon OpenSearch Service', 'OpenSearch or Elasticsearch'),
 ('Data processing', 'batch'): ('Analytics', 'AWS Glue', 'Apache Spark or Apache Airflow'),
 ('Observability', 'signals'): ('Observability', 'Amazon CloudWatch, AWS X-Ray', 'OpenTelemetry with Prometheus, Grafana, Jaeger (or Dynatrace)'),
 ('Observability', 'targets'): ('Observability', 'Amazon CloudWatch Application Signals', 'Prometheus and Grafana (or Dynatrace)'), ('Observability', 'health'): ('Observability', 'Application Load Balancer health checks', 'Kubernetes probes'),
 ('Observability', 'aiperf'): ('Observability', 'Amazon CloudWatch', 'OpenTelemetry'), ('Observability', 'cost'): ('FinOps', 'AWS Cost Explorer', 'OpenTelemetry token metrics'),
 ('Delivery', 'brr'): ('Developer Tools', 'AWS CodePipeline, AWS CodeBuild', 'GitHub Actions or Jenkins'), ('Delivery', 'gitops'): ('Developer Tools', 'Amazon EKS with Argo CD', 'Argo CD or Flux'),
 ('Delivery', 'iac'): ('Developer Tools', 'AWS CloudFormation', 'Terraform'), ('Delivery', 'test'): ('Developer Tools', 'AWS CodeBuild', 'pytest, Jest, Playwright'),
 ('Delivery', 'versioning'): ('Developer Tools', 'Git', 'Git'), ('Delivery', 'deploy'): ('Security & Identity', 'AWS IAM', 'Kubernetes RBAC'),
 ('Delivery', 'evalgate'): ('Evals', 'Amazon Bedrock Evaluations', 'in your code'), ('Delivery', 'lifecycle'): ('Models', 'Amazon Bedrock', 'Claude API direct'),
}
RT = {'Retrieval evals': ('Evals', 'in your code', 'in your code'), 'Optimize for cost': ('FinOps', 'Amazon Bedrock', 'Claude API direct'),
      'Prompt caching': ('FinOps', 'Amazon Bedrock', 'Claude API direct'), 'Token rate limiting': ('FinOps', 'Guidance for Multi-Provider Generative AI Gateway on AWS', 'LiteLLM proxy'),
      'Token metrics': ('Observability', 'Guidance for Multi-Provider Generative AI Gateway on AWS', 'LiteLLM proxy'), 'Tool safeguards': ('Guardrails', 'in your code', 'in your code'),
      'Poka-yoke': ('Guardrails', 'in your code', 'in your code'), 'Pause for human': ('Human intervention', 'in your code or framework (LangGraph interrupt)', 'in your code or framework (LangGraph interrupt)'),
      'Exceeding failure': ('Human intervention', 'in your code', 'in your code'), 'PII filter': ('Guardrails', 'Amazon Bedrock Guardrails', 'in your code'),
      'Retries with exponential': ('Reliability', 'AWS SDK retries', 'in your code'), 'Idempotency': ('Reliability', 'in your code', 'in your code'),
      'Static Content Hosting': ('Networking & Content Delivery', 'Amazon S3 with Amazon CloudFront', 'NGINX'), 'External Configuration Store': ('Developer Tools', 'AWS AppConfig', 'a config service or Git'),
      'Event-driven architecture style': ('Orchestration', 'Amazon EventBridge', 'webhooks, or Apache Kafka'), 'Kubernetes CronJob': ('Orchestration', 'Amazon EventBridge Scheduler', 'Kubernetes CronJob'),
      'A command from, or interactive': ('Orchestration', 'the chat widget in the app', 'the chat widget in the app'), 'Memory tool': ('Context engineering', 'Amazon S3', 'files'),
      'Multi-AZ deployment': ('Global infrastructure', 'Multi-AZ on Amazon RDS, Amazon ECS', 'two data centres'), 'Disaster recovery': ('Disaster recovery', 'AWS Backup, multi-Region', 'backups and a second site')}
AGN = {'A': 'T · Trigger and interface', 'B': 'Input guardrails', 'I': 'Output guardrails', 'C': 'Routing', 'D': 'Agent', 'E': 'Augmented LLM', 'F': 'Evaluator', 'G': 'Human', 'H': 'Environment'}
def tagroom(r, key):
    t = next((v for k_, v in RT.items() if r['n'].startswith(k_)), None) or FT.get(key)
    if not t: ERR.append(f'switches: no technology for {key} {r["n"]}'); return
    r['tech'], r['aws'], r['dflt'] = t; r['fam'] = FAMOF[t[0]]
def tagcity(C):
    for b in C['buildings']:
        for f in b['floors']:
            for r in f['rooms']: tagroom(r, (b['n'], f['id']))
    for r in C['ground'].get('rooms', []): tagroom(r, ('ground', 'ground'))
    C['ground']['fam'] = 'Cloud (AWS)'
    have = {r.get('tech') for b in C['buildings'] for f in b['floors'] for r in f['rooms']} | {r.get('tech') for r in C['ground'].get('rooms', [])}
    C['switches'] = [dict(n=fm, techs=[dict(n=t, src=s) for t, s in ts if t in have]) for fm, ts in FAMS if any(t in have for t, _ in ts) or fm == 'Cloud (AWS)']
for _C in (AG, AP, BO, RC): tagcity(_C)
for _rows in OPT.values():
    for _o in _rows: _o.update(s='on', w='')
RC['sub'] = ('Every concept in one generic city: the components of the agentic city (violet shades) and the app city (blue shades) build the system together, end to end. '
             'Each building keeps its colour from its own city; its equipment line names the AWS products and tools it runs on. One request walks one road; press Play.')


if ERR:
    print('\n'.join(ERR)); sys.exit(1)
P = os.path.join(H, '..', 'atlas', 'pkg', 'package')
three = open(os.path.join(P, 'build', 'three.min.js')).read().replace('</script', '<\\/script')
orbit = open(os.path.join(P, 'examples', 'js', 'controls', 'OrbitControls.js')).read()
eng = open(os.path.join(H, 'city.js')).read(); tpl = open(os.path.join(H, 'city.html')).read()
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'out'); os.makedirs(OUT, exist_ok=True)
# one colour per area, the same in all four cities
DOM = {'agentic': ('Agentic AI', '#A78BFA'), 'app': ('App system design', '#38BDF8'), 'ops': ('Operate and observe', '#F472B6'),
       'env': ('Environment: external systems', '#FB923C')}
def dom(bid):
    if bid in ('H', 'aH'): return 'env'
    if bid == 'B13' or bid.startswith('OPS'): return 'ops'
    return 'app' if re.fullmatch(r'B\d+', bid) else 'agentic'
SHADE = {'A': '#F0ABFC', 'B': '#E879F9', 'C': '#C084FC', 'D': '#A855F7', 'E': '#8B5CF6', 'F': '#7C3AED', 'G': '#DDD6FE', 'H': '#FB923C', 'I': '#D946EF',
         'B1': '#A5F3FC', 'B2': '#67E8F9', 'B3': '#22D3EE', 'B4': '#06B6D4', 'B5': '#7DD3FC', 'B6': '#38BDF8', 'B7': '#0EA5E9', 'B8': '#93C5FD',
         'B9': '#60A5FA', 'B10': '#3B82F6', 'B11': '#BAE6FD', 'B12': '#2563EB', 'B13': '#F472B6', 'OPS1': '#FB7185', 'B14': '#0891B2', 'OPS2': '#F9A8D4'}
FAM = [('agentic', 'Agentic AI (violet family)'), ('app', 'App system design (blue family)'), ('ops', 'Operate and govern (pink family)'), ('env', 'Environment (orange)')]
for C in (AG, AP, BO, RC):
    for b in C['buildings']:
        d = dom(b['id']); b['dom'] = DOM[d][0]; b['col'] = SHADE[b['id'][1:] if re.fullmatch(r'a[A-I]', b['id']) else b['id']]
    C['legend'] = [dict(n=lab, items=[dict(n=b['n'], col=b['col']) for b in C['buildings'] if dom(b['id']) == k]) for k, lab in FAM if any(dom(b['id']) == k for b in C['buildings'])]
    if C is RC: C['floorcats'] = [dict(n=spec_all.CAT[k][0], col=spec_all.CAT[k][1]) for k in ('cloud', 'lang', 'model') if any(f.get('cat') == k for b in C['buildings'] for f in b['floors'])]
    for d in C.get('districts', []): d['col'] = DOM['agentic'][1] if d['n'].startswith('Agentic') else DOM['app'][1]
# ---- interview question bank: every question maps to real rooms or rules of city 1 ----
import questions
QB = []
for q, kind, rooms, rules in questions.Q:
    for (bid, fid, pre) in rooms:
        b = next((x for x in RC['buildings'] if x['id'] == bid), None); f = b and next((x for x in b['floors'] if x['id'] == fid), None)
        if not f or not any(r['n'].startswith(pre) for r in f['rooms']): ERR.append(f'question room not found: {q} -> {bid} {fid} {pre}')
    for rid in rules:
        if not any(r['id'] == rid for r in RC['rules']): ERR.append(f'question rule not found: {q} -> {rid}')
    if kind != 'OUT' and not rooms and not rules: ERR.append(f'question has no home: {q}')
    QB.append(dict(q=q, k=kind, rooms=[dict(b=b_, f=f_, r=r_) for b_, f_, r_ in rooms], rules=rules))
RC['questions'] = dict(src=questions.SRC, out=questions.OUT_NOTE, items=QB)
if ERR:
    print('\n'.join(ERR)); sys.exit(1)
# ---- 5 One building: every floor of city 1 stacked in one tower, component by component in request order ----
ORDER = ['B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'aA', 'aB', 'aC', 'aD', 'aE', 'B7', 'B9', 'B11', 'B10', 'B8', 'B12', 'aF', 'aI', 'aG', 'B13', 'OPS1']
RB = {b['id']: b for b in RC['buildings']}
assert sorted(ORDER) == sorted(RB)
tf, FMAP = [], {}
for bid in ORDER:
    b = RB[bid]
    for f in b['floors']:
        nf = copy.deepcopy(f); nf['id'] = bid + '_' + f['id']; nf['n'] = b['n'] + ' · ' + f['n']
        nf['col'] = f.get('col') or b['col']; nf['comp'] = b['n']; FMAP[(bid, f['id'])] = nf['id']; tf.append(nf)
TW = dict(key='tower', file='atlas-tower.html', title='All concepts: one building',
          sub='The whole system as one building, fully integrated. Floors climb in request order, component by component: Client at the bottom, then Edge, Load balancer, API gateway, Identity provider, Service, the agentic components, the data buildings, Evaluator, Human, Observability and Delivery at the top. '
              'Each floor keeps its component colour. Press Play to climb with one request.',
          ground=RC['ground'], layout=RC['layout'], roadprops=RC['roadprops'], options=OPT, rules=RC['rules'], order_note=RC['order_note'],
          legend=RC['legend'], floorcats=RC.get('floorcats'), coverage=RC['coverage'], roads=[], switches=RC.get('switches'),
          buildings=[dict(id='ALL', n='The system', col='#94A3B8', pos=(0, 0), big=True, wide=True, dom='Every area',
                          equip='Every component of the agentic and app cities, one floor block each', floors=tf)])
TW['walk'] = [dict(w, b='ALL', f=FMAP[(w['b'], w['f'])]) for w in RC['walk']]
TW['questions'] = dict(RC['questions'], items=[dict(x, rooms=[dict(b='ALL', f=FMAP[(r['b'], r['f'])], r=r['r']) for r in x['rooms']]) for x in RC['questions']['items']])
walkcheck(TW)
import datetime
STAMP = (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).strftime('%d %b %H:%M')
VQ = (datetime.datetime.utcnow()).strftime('%m%d%H%M')
# one running example on every room
import examples
examples.EX.update(XT.EX)
for C in (AG, AP, BO, RC, TW):
    C['scenario'] = examples.SCENARIO
    for b in C['buildings']:
        for f in b['floors']:
            for r in f['rooms']:
                e = examples.example(r['n'])
                if not e: ERR.append(f'room has no example: {r["n"]}')
                r['ex'], r['exn'] = (e if e else (None, None))
    for r in (C.get('ground') or {}).get('rooms', []):
        r['ex'], r['exn'] = examples.example(r['n']) or (None, None)
if ERR:
    print('\n'.join(ERR)); sys.exit(1)
# ---- connectors start and end at the exact room: from the walk, the last room in the source building before the request reaches the target room; payload = what arrives ----
MANUAL = {('D', 'G'): (('1·9', 'Tool safeguards'), ('1·14', 'High-risk'), 'A proposed high-risk action and its evidence'),
          ('G', 'D'): (('1·14', 'High-risk'), ('1·9', 'Action tools'), 'The approval: the action may run'),
          ('F', 'D'): (('1·12', 'Verify'), ('1·8', 'LLMs using tools'), 'Feedback: what to fix in the draft'),
          ('D', 'E'): (('1·5', 'Optimize'), ('1·6', 'An LLM'), 'This turn\'s context, to the model'),
          ('B6', 'B9'): (('stateless', 'Processes'), ('model', 'Relational'), 'A read or write (SQL)'),
          ('B6', 'B10'): (('stateless', 'Processes'), ('obj', 'Buckets'), 'A file to upload or download'),
          ('B9', 'B11'): (('model', 'Relational'), ('index', 'Inverted index'), 'Changed rows, to be indexed'),
          ('B12', 'B11'): (('batch', 'Scheduled'), ('index', 'Inverted index'), 'Documents, chunked and embedded'),
          ('B6', 'B11'): (('stateless', 'Processes'), ('query', 'Full-text'), 'A search query'),
          ('B8', 'B12'): (('stream', 'Partitions'), ('batch', 'Scheduled'), 'Events to process'),
          ('B6', 'B13'): (('stateless', 'Processes'), ('signals', 'Traces'), 'Traces, metrics and logs'),
          ('D', 'B10'): (('1·10', 'Generating'), ('obj', 'Buckets'), 'A document request'),
          ('E', 'B4'): (('1·6', 'An LLM'), ('aigw', 'Token rate'), 'The model call, through the AI gateway'),
          ('D', 'B9'): (('1·11', 'Memory'), ('model', 'Relational'), 'Long-term memory: facts to store and recall'),
          ('E', 'B13'): (('1·6', 'An LLM'), ('aiperf', 'Time to first'), 'Model call telemetry: tokens, latency, cost'),
          ('OPS1', 'B6'): (('brr', 'Build, release'), ('stateless', 'Processes'), 'A tested, versioned build'),
          ('B13', 'OPS1'): (('signals', 'Traces'), ('evalgate', 'Capability'), 'Production traces and feedback, as new eval tasks'),
          ('OPS1', 'D'): (('evalgate', 'Capability'), ('1·3', 'System prompt'), 'A tested, versioned agent'),
          ('G', 'B1'): (('1·14', 'High-risk'), ('client', 'Web app'), 'The decision and the reply, to the user')}
def roomlink(C):
    full = {}
    for b in C['buildings']:
        for f in b['floors']:
            for r in f['rooms']: full.setdefault((b['id'], f['id']), []).append(r['n'])
    def name(b, f, pre): return next((n for n in full.get((b, f), []) if n.startswith(pre)), None)
    W = C['walk']; miss = []
    for r in C['roads']:
        if r.get('stub'): continue
        k = (r['f'].lstrip('a') if re.fullmatch(r'a[A-I]', r['f']) else r['f'], r['t'].lstrip('a') if re.fullmatch(r'a[A-I]', r['t']) else r['t'])
        hit = None
        for i in range(1, len(W)):
            if W[i]['b'] == r['t'] and W[i - 1]['b'] == r['f']: hit = (W[i - 1], W[i]); break
        if hit:
            r['fr'] = [hit[0]['f'], name(r['f'], hit[0]['f'], hit[0]['r'])]; r['tr'] = [hit[1]['f'], name(r['t'], hit[1]['f'], hit[1]['r'])]; r['w'] = hit[1].get('p') or r['l']
        elif k in MANUAL and all(x in [b['id'] for b in C['buildings']] for x in (r['f'], r['t'])):
            (ff, fp), (tf, tp), w = MANUAL[k]
            if name(r['f'], ff, fp) and name(r['t'], tf, tp):
                r['fr'] = [ff, name(r['f'], ff, fp)]; r['tr'] = [tf, name(r['t'], tf, tp)]; r['w'] = w
        if 'fr' not in r: miss.append(f"{r['f']}->{r['t']}")
    C['roomlink_missing'] = miss
for _C in (AG, AP, BO, RC): roomlink(_C)
print('room-to-room connectors:', {C['key']: f"{sum(1 for r in C['roads'] if r.get('fr'))}/{len(C['roads'])}" for C in (AG, AP, BO, RC)})
# journey order of buildings: first as the request reaches them (Play order), then the rest in city order
for C in (AG, AP, BO, RC, TW):
    seen = []
    for w in C['walk']:
        if w['b'] not in seen: seen.append(w['b'])
    C['jorder'] = seen + [b['id'] for b in C['buildings'] if b['id'] not in seen]
    # floor-level order: each floor when the request first reaches it; floors it never reaches follow the building's first visit
    seq = []
    for w in C['walk']:
        if [w['b'], w['f']] not in seq: seq.append([w['b'], w['f']])
    for b in C['buildings']:
        for f in b['floors']:
            if [b['id'], f['id']] in seq: continue
            idx = [i for i, s in enumerate(seq) if s[0] == b['id']]
            if idx:
                j = idx[0]
                while j + 1 < len(seq) and seq[j + 1][0] == b['id']: j += 1
                seq.insert(j + 1, [b['id'], f['id']])
            else: seq.append([b['id'], f['id']])
    C['jseq'] = seq
    # room-level order: each room when the request first reaches it; rooms it never reaches sit right after the last reached room of the same floor
    def full(bid, fid, pre):
        b = next(x for x in C['buildings'] if x['id'] == bid); f = next(x for x in b['floors'] if x['id'] == fid)
        return next(r['n'] for r in f['rooms'] if r['n'].startswith(pre))
    rs = []
    for w in C['walk']:
        k = [w['b'], w['f'], full(w['b'], w['f'], w['r'])]
        if k not in rs: rs.append(k)
    for bid, fid in seq:
        b = next(x for x in C['buildings'] if x['id'] == bid); f = next(x for x in b['floors'] if x['id'] == fid)
        for r in f['rooms']:
            k = [bid, fid, r['n']]
            if k in rs: continue
            idx = [i for i, s in enumerate(rs) if s[0] == bid and s[1] == fid]
            if not idx: idx = [i for i, s in enumerate(rs) if s[0] == bid]
            rs.insert((idx[-1] + 1) if idx else len(rs), k)
    C['jroom'] = rs
    assert len(rs) == sum(len(f['rooms']) for b in C['buildings'] for f in b['floors']), C['key']
# Agent: Refund: the side-by-side city with each room set from the refund agent's real code (refund_map.py)
import refund_map
RF = refund_map.apply(copy.deepcopy(BO), ERR)
open(os.path.join(OUT, 'agent-refund-plain.html'), 'w', encoding='utf-8').write(refund_map.plain_page(RF))
if ERR:
    print('\n'.join(ERR)); sys.exit(1)
for C in (AG, AP, BO, RC, TW, RF):
    C['build'] = STAMP
    data = json.dumps(C, ensure_ascii=False).replace('</', '<\\/')
    html = (tpl.replace('/*TITLE*/', C['title']).replace('/*SUB*/', C['sub'])
            .replace('<script>/*THREE*/</script>', '<script>' + three + '</script>', 1).replace('<script>/*ORBIT*/</script>', '<script>' + orbit + '</script>', 1)
            .replace('/*DATA*/', data, 1).replace('/*ENGINE*/', eng, 1))
    html = html.replace('data-v="' + C['key'] + '"', 'data-v="' + C['key'] + '" aria-current="page"')
    html = re.sub(r'href="(atlas[a-z-]*\.html)"', lambda m: 'href="' + m.group(1) + '?v=' + VQ + '"', html)
    open(os.path.join(OUT, C['file']), 'w', encoding='utf-8').write(html)
    nb = len(C['buildings']); nf = sum(len(b['floors']) for b in C['buildings']); nr = sum(len(f['rooms']) for b in C['buildings'] for f in b['floors'])
    print(f"{C['file']}: {nb} buildings, {nf} floors, {nr} rooms, {len(C['walk'])} play steps, {len(html)//1024} KB")
print('checks: agentic rows one home each; app rows 2·1-2·20 and 2B·1-2B·24 one home each; room names match index options; play steps resolve')
