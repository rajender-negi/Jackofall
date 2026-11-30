import sys; sys.path.insert(0,'.')
from common import *
LH=18; PAD=13
def render(title, sub1, sub2, groups, heads, out, srcs, footer=None, principles=None, scols=4, W=1890, widths=(210,215,230,250,400,445), app=False):
    """groups: [(group title, rows)], row = (id, name, srcline, input, output, why, on[(t,tag)], off[(n,why,tag,next?)])"""
    X0=40; GAP=10; xs=[X0]
    for w in widths[:-1]: xs.append(xs[-1]+w+GAP)
    o=[]; y=150; non=noff=nnext=nl=0
    hc=['#3C3489','#0C447C','#27500A','#633806','#085041','#2C2C2A']
    if app: hc=['#3C3489','#712B13','#0C447C','#27500A','#633806','#085041','#2C2C2A']
    off=1 if app else 0
    for i,h in enumerate(heads): o.append(text(xs[i]+12,y-14,h,13.5,hc[i],bold=True))
    for g,rows in groups:
        o.append(text(X0,y+18,g,15.5,'#2C2C2A',bold=True)); o.append(f'<line x1="{X0}" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=40
        for r in rows:
            ident,name,srcl,inp,outp,why,on,off_items=r[:8]; appv=r[8] if app else None; nl+=1; non+=len(on); noff+=len(off_items); nnext+=sum(1 for x in off_items if len(x)>3)
            nm=wrap(name,widths[0],8.9); sl=wrap(srcl,widths[0],6.6)
            cols=[]
            for k,v in enumerate([inp,outp,why]):
                cols.append(['• '+l if j==0 else '   '+l for j,l in enumerate(wrap(v,widths[k+1+off]))])
            onrows=[x for x in card_lines(on,[],widths[4+off])]
            offrows=[x for x in card_lines([],off_items,widths[5+off]) if x[0]!='offhead']
            appl=[]
            if app:
                for item in appv:
                    for j,l in enumerate(wrap(item,widths[1])): appl.append(('▸ ' if j==0 else '   ')+l)
            n=max(len(cols[0]),len(cols[1]),len(cols[2]),len(onrows),len(offrows) or 1,len(nm)+len(sl)+1,len(appl))
            h=n*LH+PAD*2-2
            f,s,t,st=C['purple']
            o.append(f'<rect x="{xs[0]}" y="{y}" width="{widths[0]}" height="{h}" rx="8" fill="{f}" stroke="{s}"/>')
            o.append(text(xs[0]+12,y+PAD+10,ident,12,st))
            yy=y+PAD+29
            for l in nm: o.append(text(xs[0]+12,yy,l,14,t,bold=True)); yy+=18
            for l in sl: o.append(text(xs[0]+12,yy,l,11.5,MUTED)); yy+=15
            if app:
                c=C['coral']
                o.append(f'<rect x="{xs[1]}" y="{y}" width="{widths[1]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.3"/>')
                for j,l in enumerate(appl): o.append(text(xs[1]+12,y+PAD+10+j*LH,l,12.5,c[2]))
            for k,ls in enumerate(cols):
                c=C[['blue','green','amber'][k]]; X=xs[k+1+off]; Wd=widths[k+1+off]
                o.append(f'<rect x="{X}" y="{y}" width="{Wd}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}"/>')
                for j,l in enumerate(ls): o.append(text(X+12,y+PAD+10+j*LH,l,12.5,c[2]))
            c=C['teal']; X=xs[4+off]; Wd=widths[4+off]
            o.append(f'<rect x="{X}" y="{y}" width="{Wd}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.3"/>')
            for j,(kind,body,tag,bold,nx) in enumerate(onrows): o.append(tag_line(X+12,y+PAD+10+j*LH,body,tag,c[2]))
            X=xs[5+off]; Wd=widths[5+off]
            o.append(f'<rect x="{X}" y="{y}" width="{Wd}" height="{h}" rx="8" fill="#F6F5F1" stroke="#888780" stroke-dasharray="5 4"/>')
            if not offrows: o.append(text(X+12,y+PAD+10,'None named in the sources',12.5,MUTED,italic=True))
            for j,(kind,body,tag,bold,nx) in enumerate(offrows): o.append(tag_line(X+12,y+PAD+10+j*LH,body,tag,'#4A4945',bold_prefix=bold,nxt=nx))
            y+=h+10
    if principles:
        y+=8; ph=40+len(principles[1])*22
        o.append(f'<rect x="{X0}" y="{y}" width="{W-80}" height="{ph}" rx="10" fill="#EEEDFE" stroke="#534AB7"/>')
        o.append(text(X0+18,y+26,principles[0],14,'#3C3489',bold=True))
        for j,(t,tag) in enumerate(principles[1]): o.append(tag_line(X0+18,y+50+j*22,'• '+t,tag,'#3C3489',size=13))
        y+=ph+14
    if footer:
        y+=8; o.append(f'<rect x="{X0}" y="{y}" width="{W-80}" height="44" rx="10" fill="#FFFFFF" stroke="#888780" stroke-dasharray="5 4"/>')
        o.append(f'<text x="{X0+18}" y="{y+27}" font-size="13"><tspan font-weight="bold" fill="#2C2C2A">{e(footer[0])}</tspan><tspan fill="#5F5E5A" dx="10">{e(footer[1])}</tspan></text>'); y+=60
    y+=14; o.append(text(X0,y,'Official sources',14,'#2C2C2A',bold=True))
    for i,(k,t,u) in enumerate(srcs):
        o.append(f'<text x="{X0+(i%scols)*((W-80)//scols)}" y="{y+22+(i//scols)*20}" font-size="12.5"><tspan font-weight="bold" fill="#2C2C2A">{k}</tspan><tspan fill="#5F5E5A" dx="8">{e(t)}</tspan></text>')
    H=y+22+((len(srcs)+scols-1)//scols)*20+16
    hdr=(text(X0,40,title,22,'#2C2C2A',bold=True)+text(X0,66,sub1.format(nl=nl,non=non,noff=noff,nnext=nnext),13.5,'#5F5E5A')+text(X0,88,sub2,13.5,'#5F5E5A')
         +f'<text x="{W-40}" y="112" font-size="12.5" text-anchor="end"><tspan fill="{NEXT}" font-weight="bold">next</tspan><tspan fill="#5F5E5A" dx="6">= worth adding later</tspan><tspan fill="{MUTED}" dx="16">[tag] = official source</tspan></text>')
    open(out,'w').write(svg_doc(W,H,hdr+''.join(o),defs=False))
    return H
