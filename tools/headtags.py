# Adds favicon and link-preview tags to every jackofall page (idempotent). Run after any page is regenerated.
import re,html,sys
J='/home/claude/jackofall/'
P={'index.html':('Agentic AI system design, end to end','Every agentic and app system design concept with input, output, why, and on and off options, each tagged with its official source.'),
   'start.html':('jackofall.live: start here','Agentic AI and app system design from a business problem to a decision a person makes, using official names only.'),
   'atlas.html':('All concepts: one city, in 3D','Every agentic, app system design, cloud, language, model and operate concept in one city, each with one home; components keep their colours.'),
   'atlas-agentic.html':('Agentic AI city in 3D','8 buildings that run, 16 floors of official concepts, 36 rooms that execute, each with in, runs, out. Play walks one request through every room.'),
   'atlas-sd.html':('App system design city in 3D','13 buildings a request passes through, official concepts as floors, rooms with in, runs, out, products as equipment, source in brackets.'),
   'atlas-both.html':('Agentic + App city in 3D','The agentic city on the app city: the agent runs inside the Service, reads the app data buildings, and sends telemetry to Observability.'),
   'atlas-tower.html':('All concepts: one building, in 3D','The whole system as one fully integrated building: every floor stacked in request order, component colours kept, Play climbs it.'),
   'story.html':('Agentic stories','One customer case with every agentic concept switched on, told step by step with official names.'),
   'qa.html':('Agentic Q&A','Learn every agentic step one at a time: a simple picture, the official concepts inside, our case, and questions with answers.')}
for f,(t,d) in P.items():
    try: s=open(J+f).read()
    except FileNotFoundError: continue
    s=re.sub(r'\n?<!--og-->.*?<!--/og-->','',s,flags=re.S)
    tags=(f'\n<!--og--><link rel="icon" href="favicon.svg" type="image/svg+xml">'
          f'<meta property="og:type" content="website"><meta property="og:site_name" content="jackofall.live">'
          f'<meta property="og:title" content="{html.escape(t)}"><meta property="og:description" content="{html.escape(d)}">'
          f'<meta property="og:url" content="https://jackofall.live/{"" if f=="index.html" else f}"><meta property="og:image" content="https://jackofall.live/og-image.jpg">'
          f'<meta name="twitter:card" content="summary_large_image"><!--/og-->')
    if 'name="description"' not in s: tags+=f'\n<meta name="description" content="{html.escape(d)}">'
    s=re.sub(r'(</title>)',r'\1'+tags.replace('\\','\\\\'),s,count=1)
    open(J+f,'w').write(s);print('tags',f)
