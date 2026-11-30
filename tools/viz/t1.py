import sys; sys.path.insert(0,'.')
from table import render; from concepts import *; from generic import generic
H=render('1 · Agentic AI: every concept and its official options',
 '{nl} concepts · {non} official options · {noff} anti-patterns. Generic: no use case. Each name is the source\'s own term; every option cites its source. Rows 1 to 14 (except the 1·7 layout): each option is a room in the 3D atlas.',
 'Runtime order (ours; the sources name the concepts, not an order): T → 1 → 2 → 8, which calls 9, 10, 11 → 12 → 13 → 14. 3 to 6 are used inside every 8 turn; 7 shapes the flow; X1 to X4 apply across steps. The worked example for every option is the Everything On story; the 3D atlas has a room for each.',
 [('Journey: request to result',generic(JOURNEY)),('Cross-cutting: applies to every layer',generic(CROSS))],
 ['Concept · source','Input','Output → next','Why required','Official options','Avoid: anti-patterns named by the sources'],
 '/home/claude/out/v2/1-agentic-table.svg' , [s for s in SOURCES if s[0] in ('A1','A2','A3','A4','A6','A7','O1','W1','M1','N1')], principles=('Principles: rules for every row (verbatim)',PRINCIPLES), footer=('Not agentic concepts', SYSTEM_CONCERNS))
print(H)
