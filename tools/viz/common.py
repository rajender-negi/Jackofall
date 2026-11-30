from xml.sax.saxutils import escape as e
FONT = 'DejaVu Sans, Arial, sans-serif'
C = {
    'purple': ('#EEEDFE', '#534AB7', '#3C3489', '#534AB7'),
    'blue':   ('#E6F1FB', '#185FA5', '#0C447C', '#185FA5'),
    'green':  ('#EAF3DE', '#3B6D11', '#27500A', '#3B6D11'),
    'amber':  ('#FAEEDA', '#854F0B', '#633806', '#854F0B'),
    'teal':   ('#E1F5EE', '#0F6E56', '#085041', '#0F6E56'),
    'coral':  ('#FAECE7', '#993C1D', '#712B13', '#993C1D'),
    'gray':   ('#F6F5F1', '#888780', '#2C2C2A', '#5F5E5A'),
    'core':   ('#F7F6FE', '#7F77DD', '#3C3489', '#534AB7'),
}
NEXT = '#633806'
MUTED = '#888780'

def wrap(t, w, cpp=7.1, pad=28):
    maxc = max(8, int((w - pad) / cpp)); out = []; line = ''
    for word in str(t).split(' '):
        if line and len(line) + 1 + len(word) > maxc:
            out.append(line); line = word
        else:
            line = (line + ' ' + word) if line else word
    out.append(line)
    return out

def svg_doc(W, H, body, defs=True):
    d = ('<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M2 1L8 5L2 9" fill="none" stroke="#73726c" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>') if defs else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">{d}<rect width="100%" height="100%" fill="#FFFFFF"/>{body}</svg>'

A = 'stroke="#73726c" stroke-width="1.6" fill="none" marker-end="url(#a)"'
def line(x1, y1, x2, y2, both=False):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {A}{" marker-start=\"url(#a)\"" if both else ""}/>'
def path(pts):
    return '<path d="M ' + ' L '.join(f'{x} {y}' for x, y in pts) + f'" {A}/>'

def text(x, y, s, size=12.5, fill='#2C2C2A', bold=False, anchor=None, italic=False):
    a = f' text-anchor="{anchor}"' if anchor else ''
    return f'<text x="{x}" y="{y}" font-size="{size}"{" font-weight=\"bold\"" if bold else ""}{" font-style=\"italic\"" if italic else ""} fill="{fill}"{a} xml:space="preserve">{e(s)}</text>'

def tag_line(x, y, body, tag, fill, size=12.5, bold_prefix=None, nxt=False, indent=''):
    """One line: optional bold name, body text, then a muted [tag] and a 'next' marker."""
    parts = []
    if bold_prefix:
        parts.append(f'<tspan font-weight="bold">{e(bold_prefix)}</tspan>')
    parts.append(f'<tspan>{e(indent + body)}</tspan>')
    if tag:
        parts.append(f'<tspan fill="{MUTED}" dx="6">[{e(tag)}]</tspan>')
    if nxt:
        parts.append(f'<tspan fill="{NEXT}" font-weight="bold" dx="6">next</tspan>')
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" xml:space="preserve">{"".join(parts)}</text>'

def _wrap_with_tail(body, tail_len, w, cpp):
    ls = wrap(body, w, cpp)
    maxc = max(8, int((w - 28) / cpp))
    if len(ls[-1]) + tail_len > maxc:
        ls.append('')
    return ls

def card_lines(on, off, w, cpp=7.1):
    """Rows: (kind, text, tag, bold_prefix, next). Tags and 'next' ride on the last line only."""
    rows = []
    for t, tag in on:
        ls = _wrap_with_tail(t, len(tag) + 4, w, cpp)
        for j, l in enumerate(ls):
            last = j == len(ls) - 1
            rows.append(('on', ('✓ ' if j == 0 else '   ') + l, tag if last else None, None, False))
    if off:
        rows.append(('offhead', 'Off', None, None, False))
    for item in off:
        name, why, tag = item[0], item[1], item[2]; nx = len(item) > 3
        ls = _wrap_with_tail(f'{name} · {why}', len(tag) + 4 + (6 if nx else 0), w, cpp)
        for j, l in enumerate(ls):
            last = j == len(ls) - 1
            if j == 0 and l.startswith(name):
                rows.append(('off', l[len(name):], tag if last else None, name, nx and last))
            else:
                rows.append(('off', '   ' + l, tag if last else None, None, nx and last))
    return rows
