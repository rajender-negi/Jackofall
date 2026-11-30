import sys, os; sys.path.insert(0,'.'); sys.path.insert(0, os.path.join('..','city3'))
from table import render; from sd2 import *; from generic import generic
import spec_app
C = spec_app.CITY; HOME = {}
for b in C['buildings']:
    for f in b['floors']:
        for i in f['idx']: HOME.setdefault(i, f"{b['n']} › {f['n']}")
        for r in f['rooms']:
            for i in r['idx']: HOME.setdefault(i, f"{b['n']} › {f['n']} › {r['n'].split(' · ')[0].split(' (')[0]}")
for r in C['rules']:
    for i in r['idx']: HOME.setdefault(i, f"City rule: {r['n']} (AWS)")
for r in C['roadprops']:
    for i in r['idx']: HOME.setdefault(i, 'Roads: ' + r['n'].split(':')[0])
for i in C['ground']['idx']: HOME.setdefault(i, 'Ground: ' + C['ground']['n'].split(':')[0])
HOME.setdefault(C['layout']['idx'], 'Layout switch: ' + C['layout']['n'])
def home(rows):
    out = []
    for r in rows:
        h = HOME.get(r[0]); assert h, f'2B row without a home: {r[0]}'
        out.append(r[:6] + ([("One home in the app city: " + h, 'DC')] + [x for x in r[6] if not x[0].startswith('This app: see')],) + r[7:])
    return generic(out, keep_first=1)
    return out
H=render('2B · System design catalogue: the building blocks and their options',
 '{nl} concepts · {non} official options · {noff} anti-patterns. Generic: no use case. Named products (Kafka, RabbitMQ, SQS, Redis, PostgreSQL, OpenSearch, Flink) with their own docs.',
 'Each block has exactly one home in the app city (3D 3), shown in the fifth column; where a block overlaps a table 2 row, both share that home. Ids are kept stable. Cloud names per block are in table 4.',
 [('Architecture and communication',home(ARCH)),('Messaging and streaming',home(MSG)),('Data',home(DATA)),('Caching',home(CACHE)),('Reliability, scale and security',home(REL))],
 ['Concept · source','Input','Output','Why required','Home in the app city · official options','Avoid: anti-patterns'],
 '/home/claude/out/v2/2b-system-design-catalogue.svg', SRC2B, scols=3)
print(H)
