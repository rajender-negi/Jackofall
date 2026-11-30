import sys; sys.path.insert(0,'.')
from table import render; from sd import *; from generic import generic
H=render('2 · App system design: step 1 to the last',
 '{nl} system design concepts · {non} official options · {noff} anti-patterns. Generic: no use case. Names follow Azure patterns, AWS Well-Architected, Twelve-Factor, Google SRE and CAP.',
 'Request path 1 to 12, then platform 13 to 20. Each row has one home in the app city (3D 3); table 2B points to the same homes. The worked example is the Everything On story.',
 [('Request path: client to systems of record',generic(SD_PATH)),('Platform qualities',generic(SD_PLATFORM))],
 ['Concept · source','Input','Output → next','Why required','Official options','Avoid: anti-patterns'],
 '/home/claude/out/v2/2-app-system-design.svg', SD_SOURCES)
print(H)
