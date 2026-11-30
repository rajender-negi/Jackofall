import sys; sys.path.insert(0,'.')
from common import *; from concepts import *; from generic import generic; from sd import SD_PATH, SD_PLATFORM, SD_SOURCES; from sd2 import ARCH, MSG, DATA, CACHE, REL
LH=18; PAD=13
from integ_data import *
MARK={ON:('✓','#085041'),OFF:('○','#5F5E5A'),NX:('○','#5F5E5A')}
W=2400; X0=40; widths=[200,440,470,190,220,360,370]; GAP=10
xs=[X0]
for w in widths[:-1]: xs.append(xs[-1]+w+GAP)
o=[]; y=170
heads=[('Agentic concept · source','#3C3489'),('System design: table 2 and 2B','#712B13'),('Cloud: AWS · Azure · Google Cloud (table 4)','#633806'),('In the Everything On case','#0C447C'),('Input → output','#27500A'),('Official options','#085041'),('Avoid: anti-patterns','#2C2C2A')]
for i,(h,c) in enumerate(heads): o.append(text(xs[i]+12,y-14,h,13.5,c,bold=True))
def status_lines(items,w):
    out=[]
    for t,st in items:
        m,col=MARK[st]; ls=wrap(t,w-30,7.0)
        for j,l in enumerate(ls):
            last=j==len(ls)-1
            out.append(((m+' ' if j==0 else '   ')+l,col if st==ON else '#4A4945', last and st==NX))
    return out
def cloud_lines(items,w):
    out=[]
    for key,st in items:
        name,a,z,g=CL[key]; m,col=MARK[st]
        out.append((f'{m} {name}',col if st==ON else '#4A4945',st==NX,True))
        for l in wrap(f'AWS: {a}  ·  Azure: {z}  ·  GCP: {g}',w-30,6.9): out.append(('   '+l,'#633806',False,False))
    return out
def draw_lines(x,y,lines,bold_first=False):
    for j,ln in enumerate(lines):
        t,col,nx=ln[0],ln[1],ln[2]; b=ln[3] if len(ln)>3 else False
        parts=f'<tspan{" font-weight=\"bold\"" if b else ""}>{e(t)}</tspan>'
        if nx: parts+=f'<tspan fill="{NEXT}" font-weight="bold" dx="6">next</tspan>'
        o.append(f'<text x="{x}" y="{y+PAD+10+j*LH}" font-size="12.5" fill="{col}" xml:space="preserve">{parts}</text>')
def row(r,y):
    ident,name,srcl,inp,outp,why,on,off=r
    nm=wrap(name,widths[0],8.9); sl=wrap(srcl,widths[0],6.6)
    sdl=status_lines(SDN[ident],widths[1]); cll=cloud_lines(CLN[ident],widths[2])
    appl=wrap(APPN[ident],widths[3]); io=wrap(f'{inp} → {outp}',widths[4])
    onr=card_lines(on,[],widths[5]); offr=[x for x in card_lines([],off,widths[6]) if x[0]!='offhead']
    n=max(len(sdl),len(cll) or 1,len(appl),len(io),len(onr),len(offr) or 1,len(nm)+len(sl)+1)
    h=n*LH+PAD*2-2
    f,s,t,st=C['purple']; o.append(f'<rect x="{xs[0]}" y="{y}" width="{widths[0]}" height="{h}" rx="8" fill="{f}" stroke="{s}"/>')
    o.append(text(xs[0]+12,y+PAD+10,ident,12,st)); yy=y+PAD+29
    for l in nm: o.append(text(xs[0]+12,yy,l,14,t,bold=True)); yy+=18
    for l in sl: o.append(text(xs[0]+12,yy,l,11.5,MUTED)); yy+=15
    c=C['coral']; o.append(f'<rect x="{xs[1]}" y="{y}" width="{widths[1]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.3"/>'); draw_lines(xs[1]+12,y,sdl)
    c=C['amber']; o.append(f'<rect x="{xs[2]}" y="{y}" width="{widths[2]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}"/>')
    if cll: draw_lines(xs[2]+12,y,cll)
    else: o.append(text(xs[2]+12,y+PAD+10,'None: runs inside the service',12.5,MUTED,italic=True))
    c=C['blue']; o.append(f'<rect x="{xs[3]}" y="{y}" width="{widths[3]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}"/>')
    for j,l in enumerate(appl): o.append(text(xs[3]+12,y+PAD+10+j*LH,l,12.5,c[2]))
    c=C['green']; o.append(f'<rect x="{xs[4]}" y="{y}" width="{widths[4]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}"/>')
    for j,l in enumerate(io): o.append(text(xs[4]+12,y+PAD+10+j*LH,l,12.5,c[2]))
    c=C['teal']; o.append(f'<rect x="{xs[5]}" y="{y}" width="{widths[5]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.3"/>')
    for j,(k,b,tag,bo,nx) in enumerate(onr): o.append(tag_line(xs[5]+12,y+PAD+10+j*LH,b,tag,c[2]))
    o.append(f'<rect x="{xs[6]}" y="{y}" width="{widths[6]}" height="{h}" rx="8" fill="#F6F5F1" stroke="#888780" stroke-dasharray="5 4"/>')
    if not offr: o.append(text(xs[6]+12,y+PAD+10,'None named in the sources',12.5,MUTED,italic=True))
    for j,(k,b,tag,bo,nx) in enumerate(offr): o.append(tag_line(xs[6]+12,y+PAD+10+j*LH,b,tag,'#4A4945',bold_prefix=bo,nxt=nx))
    return h
for g,rows in [('Journey: request to result',generic(JOURNEY)),('Cross-cutting: applies to every layer',generic(CROSS))]:
    o.append(text(X0,y+18,g,15.5,'#2C2C2A',bold=True)); o.append(f'<line x1="{X0}" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=40
    for r in rows: y+=row(r,y)+10
o.append(text(X0,y+18,'Platform: system design outside the agent loop, with its cloud services',15.5,'#2C2C2A',bold=True)); o.append(f'<line x1="{X0}" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=40
pw=(W-80-2*20)//3; rowh=[]
cells=[]
for name,items,key in PLATFORM:
    ls=[(name,'#712B13',False,True)]+status_lines(items,pw)
    if key:
        cn,a,z,g=CL[key]; ls.append((f'{cn}:','#633806',False,True))
        for l in wrap(f'AWS: {a} · Azure: {z} · GCP: {g}',pw-10,6.9): ls.append((l,'#633806',False,False))
    cells.append(ls)
for i in range(0,len(cells),3):
    hh=max(len(c) for c in cells[i:i+3])*LH+PAD*2
    for k,ls in enumerate(cells[i:i+3]):
        x=X0+k*(pw+20); c=C['coral']
        o.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{hh}" rx="8" fill="#FFFFFF" stroke="{c[1]}"/>')
        draw_lines(x+12,y,ls)
    y+=hh+10
y+=10
src=[s for s in SOURCES if s[0] in ('A1','A2','A3','A4','A6','A7','O1','W1','M1','N1')]+[s for s in SD_SOURCES if s[0] in ('Z1','W2','F1','S2','C1')]+[("2B","Table 2B sources: Kafka, RabbitMQ, SQS, Redis, PostgreSQL, Dynamo, PACELC, Raft, AWS Builders' Library",""),("4","Table 4 sources: Google Cloud and Microsoft comparison pages, AWS and Google Cloud database catalogues",""),("DC","Our design choice, not from a source","")]
o.append(text(X0,y,'Official sources',14,'#2C2C2A',bold=True))
for i,(k,t,u) in enumerate(src):
    o.append(f'<text x="{X0+(i%3)*780}" y="{y+22+(i//3)*20}" font-size="12.5"><tspan font-weight="bold" fill="#2C2C2A">{k}</tspan><tspan fill="#5F5E5A" dx="8">{e(t)}</tspan></text>')
H=y+22+((len(src)+2)//3)*20+16
hdr=(text(X0,40,'3 · Integrated: app system design and cloud inside the agentic system design',22,'#2C2C2A',bold=True)
     +text(X0,66,'Each agentic step (table 1) with the system design concepts that serve it (tables 2 and 2B, same names and numbers), the cloud service for each (table 4), and what it does in the Everything On case.',13.5,'#5F5E5A')
     +text(X0,88,'Generic: no use case decides on or off. The example is the Everything On story: a customer\'s broken order, double charge, refund and policy question.',13.5,'#5F5E5A')
     +text(X0,110,'"2·9" = table 2 row 9, "2B·19" = table 2B row 19. Products named: Redis, Amazon SQS, RabbitMQ, Kafka, PostgreSQL, OpenSearch, Flink.',13.5,'#5F5E5A')
     +f'<text x="{W-40}" y="132" font-size="12.5" text-anchor="end"><tspan fill="{NEXT}" font-weight="bold">next</tspan><tspan fill="#5F5E5A" dx="6">= worth adding later</tspan><tspan fill="{MUTED}" dx="16">[tag] = official source</tspan></text>')
open('/home/claude/out/v2/3-integrated.svg','w').write(svg_doc(W,H,hdr+''.join(o),defs=False)); print(H)
