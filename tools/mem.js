const {chromium,devices}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
for(const [dn,o] of [['iPhone',devices['iPhone 13']],['Mac',{viewport:{width:1440,height:900}}]])for(const f of ['atlas','atlas-both','atlas-tower','atlas-sd','atlas-agentic']){const c=await b.newContext(o);const p=await c.newPage();
await p.addInitScript(()=>{window.__C=[];const ce=document.createElement.bind(document);document.createElement=function(t,...a){const e=ce(t,...a);if(String(t).toLowerCase()==='canvas')window.__C.push(e);return e}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/claude/jackofall/'+f+'.html');await p.waitForTimeout(5000);
const mb=await p.evaluate(()=>window.__C.reduce((s,c)=>s+c.width*c.height*4,0)/1048576);console.log(dn,f,mb.toFixed(0),'MB canvas',errs.length?errs:'');await c.close()}
await b.close()})();
