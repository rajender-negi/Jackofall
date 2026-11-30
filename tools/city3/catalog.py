# Every concept row of index.html tables 2, 2B, 4, 5 and 6, with all its on / next / off items,
# placed once in the building (or the runtime platform) that uses it. Read straight from the
# same source files that draw index.html, so the atlas cannot drift from the page.
import sys, json, re, os
VIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'viz')
sys.path.insert(0, VIZ); os.chdir(VIZ)
import sd, sd2, ops
from integ_data import SDN, CLN, CL
def part(f, stop):
    s = open(f).read(); g = {}; exec(s[:s.index(stop)], g); return g
g4 = part('t4.py', 'W=2000'); g5 = part('t5.py', 'W=2000')

def items(on, off):
    out = [[t, 'on', '', '', tag] for t, tag in on]
    for x in off:
        nm, why, tag = x[0], x[1], x[2]; nx = len(x) > 3 and x[3]
        out.append([nm, 'next' if nx else 'off', why, '', tag])
    return out

ROWS = []   # dict(id, table, floor, name, src, io, why, items, refs)
for r in sd.SD_PATH + sd.SD_PLATFORM:
    ROWS.append(dict(id='2·' + r[0], table='2', floor='sd', name=r[1], src=r[2], io=f'{r[3]} → {r[4]}', why=r[5], items=items(r[6], r[7])))
for n in ('ARCH', 'MSG', 'DATA', 'CACHE', 'REL'):
    for r in getattr(sd2, n):
        ROWS.append(dict(id=r[0], table='2B', floor='sd', name=r[1], src=r[2], io=f'{r[3]} → {r[4]}', why=r[5], items=items(r[6], r[7])))
for r in ops.OPS:
    ROWS.append(dict(id=r[0], table='6', floor='gov', name=r[1], src=r[2], io=f'{r[3]} → {r[4]}', why=r[5], items=items(r[6], r[7])))
for r in g4['CLOUD'] + g4['DBS']:
    ROWS.append(dict(id='4·' + r[0], table='4', floor='cloud', name=r[0], src=r[1], io='', why=f'AWS: {r[2]} · Azure: {r[3]} · Google Cloud: {r[4]}', items=items(r[5], r[6])))
for r in g4['LANGS']:
    ROWS.append(dict(id='4·' + r[0], table='4', floor='code', name=r[0], src='', io='', why=r[1], items=items(r[2], r[3])))
for r in g5['ROWS']:
    ROWS.append(dict(id='5·' + r[0], table='5', floor='components', name=r[0], src=r[2], io='', why=r[1], items=items(r[3], r[4])))
for r in g5['OTHERS']:
    ROWS.append(dict(id='5·' + r[0], table='5', floor='components', name=r[0], src='', io='', why=r[1], items=items(r[3], r[4]), maps=r[2]))

# home building: where index.html already applies the row (table 3 mapping), else a fixed fallback
BLD = {'T': 'T', '1·1': 'guard', '1·13': 'guard', '1·2': 'route', '1·12': 'eval', '1·14': 'human'}
for r in ('1·3', '1·4', '1·5', '1·6', '1·8', '1·9', '1·10', '1·11'): BLD[r] = 'agent'
ORDER = ['agent', 'guard', 'T', 'route', 'eval', 'human']
refs = {}
def ref(key, bkey):
    if bkey: refs.setdefault(key, set()).add(bkey)
for k, lst in SDN.items():
    row = k if k.startswith('X') else '1·' + k
    for t, _ in lst:
        m = re.match(r'^(2B?·\d+) ', t)
        if m: ref(m.group(1), BLD.get(row))
cloudname = {v[0]: k for k, v in CL.items()}
for k, lst in CLN.items():
    row = k if k.startswith('X') else '1·' + k
    for key, _ in lst: ref('cl:' + key, BLD.get(row))
EXTRA = {'2·1': 'T', '2·2': 'T', '2·3': 'T', '2·4': 'T', '2B·7': 'agent', '2B·14': 'agent', '2B·18': 'agent'}
FALLBACK = {'6·1': 'T', '6·3': 'eval', '6·4': 'eval', '6·5': 'agent', '6·6': 'agent', '6·7': 'agent', '6·8': 'guard',
            '5·Datasets and eval assets': 'eval', '5·Code and supply chain': 'RUN',
            '4·Claude model hosting': 'agent'}
PLINTH_SD = {'2·13', '2·14', '2·15', '2·16', '2·17', '2·18', '2·19', '2·20'}
for R in ROWS:
    i = R['id']; home = None
    if i in EXTRA: home = EXTRA[i]
    elif i in PLINTH_SD: home = 'RUN'
    elif i in refs: home = next(b for b in ORDER if b in refs[i])
    elif R['table'] == '4' and R['floor'] == 'cloud':
        ck = next((k for k, v in CL.items() if v[0].split(' (')[0].lower() in R['name'].lower() or R['name'].lower().startswith(v[0].split(' (')[0].lower())), None)
        if ck and ('cl:' + ck) in refs: home = next(b for b in ORDER if b in refs['cl:' + ck])
        else:
            m = re.match(r'^(2B?·\d+)', R['src'])
            home = next((b for b in ORDER if m and b in refs.get(m.group(1), ())), None)
    elif R['table'] == '5' and R.get('maps'):
        rows = re.findall(r'\b(1·\d+|6·\d+|X\d)\b', R['maps'])
        home = next((BLD[x] for x in rows if x in BLD), None)
    home = home or FALLBACK.get(i) or ('agent' if R['table'] == '5' else 'RUN')
    R['home'] = home
SRC = {}
for lst in (g4['SRC4'], g5.get('SRC5', [])):
    for t in lst:
        if len(t) >= 3: SRC.setdefault(t[0], {'t': t[1], 'u': t[2]})
if __name__ == '__main__':
    from collections import Counter
    print(len(ROWS), 'rows', Counter(R['home'] for R in ROWS))
    for R in ROWS: print(f"{R['id'][:34]:34} {R['floor']:10} → {R['home']}")
