# Writes index.html section "rooms": every room of city 1, generated from atlas.html, so index and atlas match one to one.
import json, re, html, sys
J = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/jackofall'
a = open(J + '/atlas.html').read()
D = json.loads(re.search(r'const DATA=(.*?);</script>', a, re.S).group(1))
e = lambda s: html.escape(str(s or ''))
KIND = lambda w: 'Always' if (w or 'always') == 'always' else ('Only if: ' + w[4:] if w.startswith('if:') else ('Alternative: ' + w[5:] if w.startswith('alt:') else w))
n = 0; out = []
for b in D['buildings']:
    rows = []
    for f in b['floors']:
        for r in f['rooms']:
            n += 1
            rows.append(f'<tr><td>{e(f.get("idx") or "")} {e(f["n"])}</td><td><b>{e(r["n"])}</b><br><span class="s">{e(r.get("src"))}</span></td>'
                        f'<td>{e(KIND(r.get("w")))}</td><td>{e(r.get("i"))} → {e(r.get("run"))} → {e(r.get("out"))}</td>'
                        f'<td>{e(r.get("y"))}<br><span class="s">Without it: {e(r.get("wo"))}</span></td>'
                        f'<td>✓ {e(r.get("ex"))}<br>✗ {e(r.get("exn"))}</td></tr>')
    eq = b.get('equip') or ''
    eqh = ''.join(f'<li>{e(x)}</li>' for x in eq.split(' | ')) if eq else ''
    out.append(f'<details><summary><b>{e(b["n"])}</b> · {e(b.get("dom"))} · {len(rows)} rooms</summary>'
               + (f'<ul class="eq">{eqh}</ul>' if eqh else '')
               + '<div class="tw"><table class="rc"><thead><tr><th>Floor</th><th>Room · source</th><th>When</th><th>In → runs → out</th><th>Why</th><th>Example (Everything On story)</th></tr></thead><tbody>'
               + ''.join(rows) + '</tbody></table></div></details>')
sec = ('<section id="rooms">\n  <div class="bar"><div class="h"><h2>Atlas catalogue: every room</h2>'
       f'<p>All {n} rooms of the 3D atlas (1 One city), building by building: official name and source, when it runs, in → runs → out, why, and a ✓/✗ example. '
       'Generated from the atlas on every build, so this list and the atlas always match.</p></div></div>\n'
       '<style>#rooms details{border:1px solid var(--line);border-radius:8px;padding:8px 12px}#rooms summary{cursor:pointer;font-size:15px}'
       '#rooms .tw{overflow-x:auto}#rooms table.rc{border-collapse:collapse;font-size:13px;min-width:1100px;margin-top:8px}'
       '#rooms th,#rooms td{border-top:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}#rooms .s{color:var(--muted);font-size:12px}'
       '#rooms ul.eq{margin:6px 0;padding-left:18px;font-size:13px;color:var(--muted)}</style>\n'
       + '\n'.join(out) + '\n</section>\n')
# table 8: every atlas floor that has no row in index tables 1 to 6 (generated, so it cannot drift)
NEW = ('api', 'front', 'mobile', 'apidesign', 'integ', 'dpat', 'gov', 'analytics', 'itsm', 'gitops', 'iac', 'images', 'secscan', 'flags', 'req', 'decide', 'ea', 'found')  # floors added after tables 1 to 6
t8 = []; k = 0
_src = [(b, f) for b in D['buildings'] for f in b['floors'] if f['id'] in NEW] + [(dict(n=x['b'] + ' (index only)'), f) for x in D.get('reference', []) for f in x['floors']]
for b, f in [(b, f) for b, f in _src]:
        if False: continue
        k += 1
        opts = '<br>'.join(f'{e(r["n"])} <span class="s">[{e(r.get("src"))}]</span>' for r in f['rooms'])
        t8.append(f'<tr><td>8·{k}</td><td><b>{e(f["n"])}</b><br><span class="s">{e(f.get("src"))}</span></td><td>{e(b["n"])}</td><td>{opts}</td></tr>')
sec8 = ('<section id="beyond">\n  <div class="bar"><div class="h"><h2>8 · Concepts beyond tables 1 to 6</h2>'
        f'<p>{k} concepts with no row in tables 1 to 6. Rows marked "(index only)" were moved out of the 3D city to keep it lean: networking, API design, data patterns and governance, delivery practices, IT service management, frontend, architecture practice and more. '
        'Each is a floor in the atlas and its rooms are the official options. Generated from the atlas on every build.</p></div></div>\n'
        '<style>#beyond .tw{overflow-x:auto}#beyond table{border-collapse:collapse;font-size:13px;min-width:900px}#beyond th,#beyond td{border-top:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}#beyond .s{color:var(--muted);font-size:12px}</style>\n'
        '<div class="tw"><table><thead><tr><th>Row</th><th>Concept · source</th><th>Building</th><th>Official options (rooms)</th></tr></thead><tbody>'
        + ''.join(t8) + '</tbody></table></div>\n</section>\n')
p = J + '/index.html'; s = open(p).read()
s = re.sub(r'<section id="rooms">.*?</section>\n', '', s, flags=re.S)
s = re.sub(r'<section id="beyond">.*?</section>\n', '', s, flags=re.S)
s = s.replace('<section id="glossary">', sec8 + sec + '<section id="glossary">', 1)
if 'href="#rooms"' not in s:
    s = s.replace('<a href="#glossary">', '<a href="#rooms">Atlas catalogue: every room</a><a href="#glossary">', 1)
if 'href="#beyond"' not in s:
    s = s.replace('<a href="#rooms">', '<a href="#beyond">8 · Beyond tables 1 to 6</a><a href="#rooms">', 1)
open(p, 'w').write(s)
print('rooms in index:', n, '· table 8 rows:', k)
