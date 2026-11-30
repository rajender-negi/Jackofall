import re
p='/home/claude/jackofall/index.html';s=open(p).read()
O=['0-big-picture','1-agentic-table','2-app-system-design','2b-system-design-catalogue','3-integrated','4-cloud-db-languages','5-models-agents','6-operate-govern','6m-master-flow','7-glossary']
blocks=list(re.finditer(r'<svg\b.*?</svg>',s,re.S));assert len(blocks)>=len(O),len(blocks)
out=[];last=0
for i,m in enumerate(blocks[:len(O)]):
    svg=open(f'/home/claude/out/v2/{O[i]}.svg').read();svg=svg[svg.index('<svg'):]
    out.append(s[last:m.start()]);out.append(svg.strip());last=m.end()
out.append(s[last:]);open(p,'w').write(''.join(out));print('spliced',len(O),'of',len(blocks))
