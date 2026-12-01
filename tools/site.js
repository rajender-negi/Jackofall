const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
const pages=['start.html','index.html','atlas.html','atlas-agentic.html','atlas-sd.html','atlas-both.html','atlas-tower.html','agent-refund.html','story.html','story.html#design','story.html#atlas','qa.html'];
for(const pg of pages)for(const [w,h] of [[1440,900],[390,844]]){const p=await b.newPage({viewport:{width:w,height:h}});const e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>{if(m.type()==='error')e.push(m.text())});
 const fails=[];p.on('requestfailed',r=>fails.push(r.url().slice(0,80)));
 await p.goto('file:///home/claude/jackofall/'+pg);await p.waitForTimeout(pg.startsWith('atlas')?2500:600);
 const r=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,h1:(document.querySelector('h1')||{}).textContent}));
 console.log(pg.padEnd(20),w,'overflow',r.sw>r.iw,'errors',e.length?e:'none','failed',fails.length?fails:'none');await p.close()}
const p=await b.newPage({viewport:{width:1440,height:900}});await p.goto('file:///home/claude/jackofall/index.html');
const ids=await p.$$eval('section[id]',s=>s.map(x=>x.id));for(const id of ['agentic','master','trust']){const el=await p.$('#'+id);await el.screenshot({path:'sec-'+id+'.png'})}
console.log(ids.join(','));await b.close()})();
