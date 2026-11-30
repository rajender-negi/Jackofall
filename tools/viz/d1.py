import sys; sys.path.insert(0,'.')
from common import *; from card import card; from concepts import *
J={r[0]:r for r in JOURNEY}
def args(r): return (r[0], r[1], r[2], r[6], r[7])
W=1800; o=[]
LX,LW=40,500; CX,CW=600,600; RX,RW=1260,500; MID=CX+CW//2
y=120
o.append(text(40,46,'Agentic AI architecture: every concept, on and off',22,'#2C2C2A',bold=True))
o.append(text(40,72,'Generic pattern. Solid ✓ = the pattern we follow. Dashed Off = other options the sources name. Every item cites its source [tag]; "next" = worth adding later.',13.5,'#5F5E5A'))
o.append(text(40,94,'Order of a run: 1 → 2 → agent core (3 to 13) → 14 → 15 → 16. Cross-cutting controls apply to every layer.',13.5,'#5F5E5A'))
def stack_center(ids, y):
    for i,k in enumerate(ids):
        h=card(o,CX,y,CW,*args(J[k]),color='purple')
        if i<len(ids)-1: o.append(line(MID,y+h,MID,y+h+26))
        y+=h+28
    return y
y=stack_center(['1','2'],y)
core_top=y; o_core_idx=len(o); o.append('')  # placeholder for core rect
y+=58
cy=y
# center inside core
for k in ['7','8','9','13']:
    h=card(o,CX+20,cy,CW-40,*args(J[k]),color='purple'); cy+=h+16
# left and right columns
ly=y; lmids=[]
for k in ['3','4','5','6']:
    h=card(o,LX,ly,LW,*args(J[k]),color='blue'); lmids.append(ly+min(h/2,40)); ly+=h+16
ry=y; rmids=[]
for k in ['10','11','12']:
    h=card(o,RX,ry,RW,*args(J[k]),color='teal'); rmids.append(ry+min(h/2,40)); ry+=h+16
core_bot=max(cy,ly,ry)+4
o[o_core_idx]=(f'<rect x="{CX}" y="{core_top}" width="{CW}" height="{core_bot-core_top}" rx="16" fill="#F7F6FE" stroke="#7F77DD" stroke-width="1.5"/>'
  + text(CX+20,core_top+26,'Agent core',16,'#3C3489',bold=True)
  + text(CX+20,core_top+46,'One agent inside a simple design [A1, O1]',12.5,'#534AB7'))
for m in lmids: o.append(line(LX+LW+2,m,CX-2,m))
for m in rmids: o.append(line(CX+CW+2,m,RX-2,m,True))
o.append(line(MID,core_top-26,MID,core_top-2)) if False else None
y=core_bot+28
o.append(line(MID,core_bot,MID,y-2))
y=stack_center(['14','15','16'],y)
# cross-cutting
y+=10
o.append(text(40,y+16,'Cross-cutting: applies to every layer',16,'#2C2C2A',bold=True))
o.append(f'<line x1="40" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>')
y+=44
cw=(W-80-3*20)//4; cols=[40+i*(cw+20) for i in range(4)]
rowy=y; heights=[]
for i,r in enumerate(CROSS):
    if i==4: rowy+=max(heights)+20; heights=[]
    hh=card(o,cols[i%4],rowy,cw,*args(r),color='gray'); heights.append(hh)
y=rowy+max(heights)+24
o.append(f'<rect x="40" y="{y}" width="{W-80}" height="46" rx="10" fill="#FFFFFF" stroke="#888780" stroke-dasharray="5 4"/>')
o.append(f'<text x="58" y="{y+28}" font-size="13"><tspan font-weight="bold" fill="#2C2C2A">System concerns, not agentic concepts</tspan><tspan fill="#5F5E5A" dx="10">{e(SYSTEM_CONCERNS)}</tspan></text>')
y+=70
o.append(text(40,y,'Sources',14,'#2C2C2A',bold=True))
for i,(k,t,u) in enumerate(SOURCES):
    o.append(f'<text x="{40+(i%4)*430}" y="{y+22+(i//4)*20}" font-size="12.5"><tspan font-weight="bold" fill="#2C2C2A">{k}</tspan><tspan fill="#5F5E5A" dx="8">{e(t)}</tspan></text>')
y+=22+((len(SOURCES)+3)//4)*20+10
lx=40
for col,lab in [('blue','How the model is set up'),('purple','Agent control flow'),('teal','Tools, retrieval, memory'),('gray','Cross-cutting controls')]:
    f,s,_,_=C[col]; o.append(f'<rect x="{lx}" y="{y}" width="18" height="13" rx="3" fill="{f}" stroke="{s}"/>'); o.append(text(lx+26,y+11,lab,12.5,'#5F5E5A')); lx+=260
H=y+36
open('/home/claude/out/v2/d1-agentic-architecture.svg','w').write(svg_doc(W,H,''.join(o)))
print('H',H)
