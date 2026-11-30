import sys; sys.path.insert(0,'.')
from table import render; from ops import *; from generic import generic
H=render('6 · Operate and govern: run it, test it, pay for it, keep it compliant',
 '{nl} concepts · {non} official options · {noff} anti-patterns. Generic: no use case. Each name is the source\'s own term, quoted under it.',
 'What sits around tables 1 to 5 once the system goes live. "1·1" = table 1, row 1.',
 [('Operate and govern',generic(OPS))],
 ['Concept · source','Input','Output → next','Why required','Official options','Avoid: anti-patterns'],
 '/home/claude/out/v2/6-operate-govern.svg', SRC6)
print(H)
