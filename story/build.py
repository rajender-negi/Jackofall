# Builds ../story.html from the markdown stories in this folder. Run: python3 story/build.py
import markdown, re, html, os, subprocess, tempfile, shutil
D = os.path.dirname(os.path.abspath(__file__))
STORIES = [
    ('plain', 'agentic-flow-in-plain-words.md', 'In Plain Words', 'The whole agentic flow as a shop help desk: 7 steps, 7 helpers, 5 rules. Start here.'),
    ('full', 'full-agentic-story-everything-on.md', 'Everything On', 'One customer case, every agentic concept and option switched on. The full detail for interviews.'),
    ('design', 'agentic-design-story.md', 'Agentic Design', 'T and 1·1 to 1·14, plus X1 to X4: official name, what, why, option chosen, other options.'),
    ('atlas', 'atlas-story-business-to-decision.md', 'Atlas: Business to Decision', 'How to read the five 3D cities: agentic, app, side by side, one city, one building.'),
]
def mer(code):
    # pre-render with mmdc when present, so the page needs no script; else let mermaid.js draw it
    if shutil.which('mmdc'):
        with tempfile.TemporaryDirectory() as t:
            i, o = os.path.join(t, 'a.mmd'), os.path.join(t, 'a.svg')
            open(i, 'w').write(code)
            if subprocess.run(['mmdc', '-i', i, '-o', o, '-t', 'neutral', '-b', 'white'], capture_output=True).returncode == 0:
                svg = re.sub(r'<\?xml[^>]*>', '', open(o).read())
                return '\n<div class="mmd">' + svg + '</div>\n'
    return '\n<pre class="mermaid">' + html.escape(code) + '</pre>\n'
md = markdown.Markdown(extensions=['tables', 'fenced_code', 'sane_lists', 'toc'])
secs, tabs = [], []
for key, f, label, blurb in STORIES:
    src = open(os.path.join(D, f), encoding='utf-8').read()
    src = re.sub(r'```mermaid\n(.*?)```', lambda m: mer(m.group(1)), src, flags=re.S)
    md.reset(); body = md.convert(src)
    body = re.sub(r'<table>', '<div class="tw"><table>', body).replace('</table>', '</table></div>')
    body = re.sub(r'href="(?!https?:|#)([^"]+)\.md"', lambda m: f'href="#{next((k for k,ff,_,_ in STORIES if ff==m.group(1)+".md"), "full")}"', body)
    body = body.replace('href="../index.html"', 'href="index.html"')
    body = re.sub(r'<a href="(https?:[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
    tabs.append(f'<a href="#{key}" data-k="{key}"><b>{label}</b><span>{html.escape(blurb)}</span></a>')
    secs.append(f'<article id="{key}" hidden>{body}</article>')
out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Agentic Stories</title>
<meta name="description" content="Agentic design told as stories, with official names from Anthropic, OpenAI, OWASP, MCP and NIST.">
<style>
:root {{ --bg:#FFFFFF; --fg:#2C2C2A; --muted:#5F5E5A; --line:#D3D1C7; --accent:#534AB7; --tint:#F7F6FE; --code:#F1EFE8; color-scheme: light; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg:#1C1B19; --fg:#ECEAE3; --muted:#A9A69C; --line:#3A3934; --accent:#A99FF5; --tint:#26243A; --code:#2A2925; color-scheme: dark; }} }}
:root[data-theme="dark"] {{ --bg:#1C1B19; --fg:#ECEAE3; --muted:#A9A69C; --line:#3A3934; --accent:#A99FF5; --tint:#26243A; --code:#2A2925; color-scheme: dark; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--fg); font:16px/1.65 Inter, system-ui, -apple-system, "Segoe UI", sans-serif; }}
.wrap {{ max-width:900px; margin:0 auto; padding-block:20px 60px; padding-left:max(16px, env(safe-area-inset-left, 0px)); padding-right:max(16px, env(safe-area-inset-right, 0px)); }}
.top {{ display:flex; flex-wrap:wrap; gap:8px 16px; align-items:center; font-size:14px; }}
.top a {{ color:var(--accent); text-decoration:none; }}
h1.site {{ font-size:26px; margin:12px 0 4px; text-wrap:balance; }}
.lede {{ color:var(--muted); margin:0 0 16px; font-size:15px; }}
nav.tabs {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:10px; margin-bottom:24px; }}
nav.tabs a {{ display:flex; flex-direction:column; gap:2px; padding:12px 14px; border:1px solid var(--line); border-radius:12px; background:var(--tint); color:var(--fg); text-decoration:none; min-width:0; }}
nav.tabs a span {{ font-size:13px; color:var(--muted); line-height:1.4; }}
nav.tabs a[aria-current="true"] {{ border-color:var(--accent); box-shadow:inset 0 0 0 1px var(--accent); }}
nav.tabs b {{ color:var(--accent); }}
article {{ min-width:0; }}
article h1 {{ font-size:24px; line-height:1.25; text-wrap:balance; }}
article h2 {{ font-size:19px; margin-top:2em; padding-top:.6em; border-top:1px solid var(--line); text-wrap:balance; }}
article h3 {{ font-size:16px; }}
article p, article li {{ text-wrap:pretty; }}
article strong {{ color:var(--fg); }}
article a {{ color:var(--accent); }}
article blockquote {{ margin:1em 0; padding:8px 16px; border-left:3px solid var(--accent); background:var(--tint); border-radius:0 8px 8px 0; }}
article code {{ background:var(--code); padding:1px 5px; border-radius:4px; font-size:.9em; }}
.tw {{ overflow-x:auto; margin:1em 0; border:1px solid var(--line); border-radius:10px; }}
table {{ border-collapse:collapse; width:100%; font-size:14px; line-height:1.5; }}
th, td {{ text-align:left; vertical-align:top; padding:8px 10px; border-bottom:1px solid var(--line); }}
th {{ background:var(--tint); }}
tr:last-child td {{ border-bottom:0; }}
pre.mermaid {{ overflow-x:auto; background:var(--bg); }}
.vmenu {{ position:relative; }} .vmenu>summary {{ list-style:none; cursor:pointer; color:var(--accent); }} .vmenu>summary::-webkit-details-marker {{ display:none; }} .vmenu .vm {{ position:absolute; z-index:20; top:calc(100% + 6px); left:0; display:flex; flex-direction:column; gap:6px; min-width:170px; background:var(--bg); border:1px solid var(--line); border-radius:10px; padding:10px 12px; box-shadow:0 8px 24px rgba(0,0,0,.15); }}
.mmd {{ overflow-x:auto; background:#fff; border:1px solid var(--line); border-radius:10px; padding:12px; margin:1em 0; }}
.mmd svg {{ max-width:100%; height:auto; }}
.foot {{ margin-top:40px; font-size:13px; color:var(--muted); }}
</style>
</head>
<body>
<div class="wrap">
<div class="top"><a href="start.html">Start</a><a href="atlas.html">City</a><a href="story.html#plain" aria-current="page"><b>Stories</b></a><details class="vmenu"><summary>Views ▾</summary><div class="vm"><a href="atlas-agentic.html">Agentic city</a><a href="atlas-sd.html">App city</a><a href="atlas-both.html">Side by side</a><a href="atlas-tower.html">One building</a><a href="index.html">Index</a></div></details><a href="qa.html">Q&amp;A</a></div>
<h1 class="site">Agentic Stories</h1>
<p class="lede">Every concept told as one story. <b>Bold</b> names are official names from the sources; case names are only this story's labels.</p>
<nav class="tabs">{''.join(tabs)}</nav>
{''.join(secs)}
<p class="foot">Built from the markdown files in the story folder. Names follow index.html and its sources.</p>
</div>
{'<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>' if any('class="mermaid"' in x for x in secs) else ''}
<script>
const K = {[k for k,_,_,_ in STORIES]!r};
let drawn = false;
function show() {{
  const k = K.includes(location.hash.slice(1)) ? location.hash.slice(1) : K[0];
  for (const a of document.querySelectorAll('article')) a.hidden = a.id !== k;
  for (const t of document.querySelectorAll('nav.tabs a')) t.setAttribute('aria-current', t.dataset.k === k);
  if (window.mermaid && document.querySelector('#' + k + ' pre.mermaid:not([data-processed])')) {{
    try {{ mermaid.initialize({{ startOnLoad:false, theme: matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'neutral' }}); mermaid.run({{ querySelector:'#' + k + ' pre.mermaid' }}); }} catch (e) {{}}
  }}
}}
addEventListener('hashchange', () => {{ show(); scrollTo(0, 0); }});
show();
</script>
</body>
</html>
'''
open(os.path.join(D, '..', 'story.html'), 'w', encoding='utf-8').write(out)
print('story.html', len(out))
