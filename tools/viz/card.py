from common import *
LH=18
def card(o, x, y, w, ident, name, src, on, off, color, draw=True, extra=None):
    """Card: id + name, source line, on items, dashed off block. Returns height."""
    f,s,t,st = C[color]
    rows = card_lines(on, off, w - 8)
    nl = wrap(f'{ident}  {name}', w, 8.9) if ident else wrap(name, w, 8.9)
    sl = wrap(f'Source: {src}', w, 6.6) if src else []
    ex = []
    if extra:
        for lab, val in extra:
            for j,l in enumerate(wrap(f'{lab}: {val}', w - 8, 7.0)): ex.append(l if j==0 else '   '+l)
    head = 16 + len(nl)*19 + len(sl)*16 + 6
    exh = (len(ex)*LH + 10) if ex else 0
    nrows = len(rows)
    h = head + exh + nrows*LH + 14
    if not draw: return h
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{f}" stroke="{s}" stroke-width="1.2"/>')
    yy = y + 22
    for l in nl: o.append(text(x+14, yy, l, 14.5, t, bold=True)); yy += 19
    for l in sl: o.append(text(x+14, yy-2, l, 11.5, MUTED)); yy += 16
    yy += 6
    if ex:
        o.append(f'<rect x="{x+8}" y="{yy-14}" width="{w-16}" height="{len(ex)*LH+6}" rx="6" fill="#FFF7E8" stroke="#BA7517" stroke-width="0.8"/>')
        for l in ex: o.append(text(x+16, yy, l, 12.5, '#633806')); yy += LH
        yy += 10
    # dashed off block first, so the text sits on top of it
    on_n = sum(1 for r in rows if r[0] == 'on')
    if any(r[0] == 'offhead' for r in rows):
        oy = yy + on_n*LH
        off_n = len(rows) - on_n
        o.append(f'<rect x="{x+8}" y="{oy-13}" width="{w-16}" height="{off_n*LH+6}" rx="6" fill="#FFFFFF" stroke="#888780" stroke-width="0.9" stroke-dasharray="5 4"/>')
    for kind, body, tag, bold, nx in rows:
        if kind == 'offhead':
            o.append(text(x+16, yy, 'Off', 12, '#5F5E5A', bold=True)); yy += LH; continue
        if kind == 'on':
            o.append(tag_line(x+14, yy, body, tag, t)); yy += LH
        else:
            o.append(tag_line(x+22, yy, body, tag, '#4A4945', bold_prefix=bold, nxt=nx)); yy += LH
    return h
