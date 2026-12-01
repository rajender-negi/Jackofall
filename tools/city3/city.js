// City engine: building = a part that runs, floor = an official concept, room = an official option that executes.
// Glass buildings, one slab per floor, room boxes on each slab. Roads between buildings. Play walks one request room by room.
(function(){
const cv=document.getElementById('scene');let renderer;
try{renderer=new THREE.WebGLRenderer({canvas:cv,antialias:true})}catch(e){document.getElementById('nogl').style.display='grid';return}
// iPhone and iPad close a tab that uses too much memory: only there, text is drawn at lower resolution and shared across a room's faces. Everywhere else: full quality.
const IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);const TS=IOS?0.4:1,TS2=IOS?0.5:1;
renderer.setPixelRatio(Math.min(IOS?1.5:2,devicePixelRatio));
const scene=new THREE.Scene();scene.background=new THREE.Color('#0A0D13');scene.fog=new THREE.Fog('#0A0D13',160,420);
const camera=new THREE.PerspectiveCamera(42,1,0.5,1200);const controls=new THREE.OrbitControls(camera,cv);controls.enableDamping=true;controls.maxPolarAngle=Math.PI*0.48;
scene.add(new THREE.HemisphereLight('#C7D2FE','#0A0D13',0.9));const sun=new THREE.DirectionalLight('#FFFFFF',0.8);sun.position.set(40,80,30);scene.add(sun);
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const U=11,FH=2.6,SLAB=0.55;
// ---------- text sprites ----------
function wrap(x,t,w){const L=[];let cur='';for(const word of String(t).split(' ')){const s=cur?cur+' '+word:word;if(x.measureText(s).width>w&&cur){L.push(cur);cur=word}else cur=s}if(cur)L.push(cur);return L}
function eqShort(e){const p=e.split(' | ');return p.length<2?e:p.map(x=>x.split(':')[0]).join(' · ')}
function eqList(e){const p=e.split(' | ');return p.length<2?' '+esc(e):'<ul class="eq">'+p.map(x=>{const i=x.indexOf(': ');return i<0?`<li>${esc(x)}</li>`:`<li><b>${esc(x.slice(0,i))}:</b> ${esc(x.slice(i+2))}</li>`}).join('')+'</ul>'}
function sprite(lines,o={}){const W=o.w||1024,pad=24;const c=document.createElement('canvas');const x=c.getContext('2d');const f=o.f||44;const SS=o.hi?1:TS2;
 x.font=`700 ${f}px Inter, sans-serif`;let L=[];lines.forEach((l,i)=>{x.font=`${i?500:700} ${i?f*0.72:f}px Inter, sans-serif`;wrap(x,l,W-2*pad).slice(0,o.max||3).forEach(s=>L.push([s,i]))});
 const lh=i=>i?f*0.72*1.3:f*1.25;const H=Math.ceil(L.reduce((a,[s,i])=>a+lh(i),0)+2*pad*0.7);c.width=Math.round(W*SS);c.height=Math.round(H*SS);x.scale(SS,SS);
 x.fillStyle=o.bg||'rgba(10,13,19,.86)';x.fillRect(0,0,W,H);if(o.col){x.fillStyle=o.col;x.fillRect(0,0,10,H)}
 let y=pad*0.7;L.forEach(([s,i])=>{x.font=`${i?500:700} ${i?f*0.72:f}px Inter, sans-serif`;x.fillStyle=i?'#AEB6C8':(o.fg||'#FFFFFF');x.textBaseline='top';x.fillText(s,pad+(o.col?8:0),y);y+=lh(i)});
 const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),depthWrite:false,transparent:true}));const sc=o.s||6;sp.scale.set(sc,sc*H/W,1);sp.center.set(0.5,0);return sp}
const BADGES=[];function badge(n,col){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.fillStyle='#FFFFFF';x.beginPath();x.arc(64,64,58,0,7);x.fill();x.lineWidth=8;x.strokeStyle=col||'#8B7CF6';x.stroke();
 x.fillStyle='#1E1B4B';x.font=`800 ${String(n).length>1?50:64}px Inter, sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillText(String(n),64,68);const s=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),depthWrite:false,depthTest:false}));s.renderOrder=998;s.scale.set(1.8,1.8,1);BADGES.push(s);return s}
function kindOf(w){return /^if:/.test(w)?'if':/^alt:/.test(w)?'alt':'always'}
function short(n){return String(n).split(': ')[0]}
function bandMat(text,col,w){const W=1024,H0=Math.round(W*SLAB/w);const c=document.createElement('canvas');c.width=Math.round(W*TS);c.height=Math.round(Math.max(40,H0)*TS);const x=c.getContext('2d');x.scale(TS,TS);c.lw=W;c.lh=Math.max(40,H0);
 x.fillStyle='#141A26';x.fillRect(0,0,W,c.lh);x.fillStyle=col;x.fillRect(0,0,14,c.lh);x.fillStyle='#FFFFFF';x.textBaseline='middle';let f=Math.floor(c.lh*0.62);x.font=`700 ${f}px Inter, sans-serif`;
 while(x.measureText(text).width>W-40&&f>12){f-=2;x.font=`700 ${f}px Inter, sans-serif`}x.fillText(text,28,c.lh/2+2);const t=new THREE.CanvasTexture(c);t.anisotropy=8;return new THREE.MeshBasicMaterial({map:t})}
function faceMat(name,col,w,h,when,st){const W=512,H=Math.max(140,Math.min(512,Math.round(W*h/w)));const c=document.createElement('canvas');c.width=Math.round(W*TS);c.height=Math.round(H*TS);const x=c.getContext('2d');x.scale(TS,TS);let TAG={always:['ALWAYS','#3DDC97'],if:['ONLY IF','#F5B942'],alt:['ALTERNATIVE','#A5B4FC']}[kindOf(when||'always')];if(st==='off'){TAG=['NOT USED HERE','#5B6475'];col='#3A4254'}else if(st==='next'){TAG=['RECOMMENDED','#F5B942']}else if(st==='risk'){TAG=['HAS IT · GAP','#F87171']}else if(st==='on'){TAG=['IN USE','#3DDC97']}if(DATA.usecase){col={on:'#1F7A55',risk:'#8B2C2C',next:'#7A5A10',off:'#3A4254'}[st]||col}
 const cc=new THREE.Color(col);x.fillStyle='#'+cc.clone().multiplyScalar(0.32).getHexString();x.fillRect(0,0,W,H);x.strokeStyle=col;x.lineWidth=10;x.strokeRect(5,5,W-10,H-10);
 x.fillStyle=TAG[1];x.fillRect(10,H-50,W-20,40);x.fillStyle='#0A0D13';x.font='800 30px Inter, sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(TAG[0],W/2,H-29);const top=0;x.fillStyle='#FFFFFF';let f=64,L;for(;;){x.font=`700 ${f}px Inter, sans-serif`;L=wrap(x,short(name),W-36);if((L.length*f*1.15<=H-70)||f<=22)break;f-=4}
 const maxL=Math.max(1,Math.floor((H-70)/(f*1.15)));if(L.length>maxL){L=L.slice(0,maxL);L[maxL-1]=L[maxL-1].replace(/\s*\S*$/,'')+'…'}
 L.forEach((l,i)=>x.fillText(l,W/2,(H-50)/2+(i-(L.length-1)/2)*f*1.15));const t=new THREE.CanvasTexture(c);t.anisotropy=IOS?4:8;
 return new THREE.MeshStandardMaterial({map:t,emissive:'#000000',emissiveMap:t,emissiveIntensity:0.25,transparent:true,opacity:.95,roughness:.7})}
// ---------- buildings ----------
const B={},ROOMS=[],picks=[];
DATA.buildings.forEach(b=>{const W=b.wide?11:b.big?8.4:6.2,D=b.wide?8:b.big?7.2:5.6;const x=b.pos[0]*U,z=b.pos[1]*U;const g=new THREE.Group();g.position.set(x,0,z);scene.add(g);
 const col=new THREE.Color(b.col);const pad=new THREE.Mesh(new THREE.BoxGeometry(W+1.6,0.12,D+1.6),new THREE.MeshStandardMaterial({color:'#161B26'}));pad.position.y=0.06;g.add(pad);
 const T={b,g,x,z,W,D,floors:[],col};B[b.id]=T;
 b.floors.forEach((f,k)=>{const y0=0.12+k*FH;const fl={f,y0,rooms:[],T};const fc=f.col?new THREE.Color(f.col):col,fcs=f.col||b.col;
  const sm=new THREE.MeshStandardMaterial({color:'#262D3D',roughness:.9});const sign=bandMat((f.idx&&f.idx!==f.id?f.idx+' ':(f.idx?f.id+' ':''))+f.n+`  ·  ${f.rooms.length} room${f.rooms.length>1?'s':''}`,fcs,W);const sideSign=bandMat((f.idx&&f.idx!==f.id?f.idx+' ':(f.idx?f.id+' ':''))+f.n,fcs,D);const slab=new THREE.Mesh(new THREE.BoxGeometry(W,SLAB,D),[sideSign,sideSign,sm,sm,sign,sign]);slab.position.y=y0+SLAB/2;g.add(slab);fl.slab=slab;
  const glass=new THREE.Mesh(new THREE.BoxGeometry(W,FH-SLAB,D),new THREE.MeshStandardMaterial({color:fc,transparent:true,opacity:b.wide?0.2:b.ours?0.05:0.08,depthWrite:false,side:THREE.DoubleSide}));glass.position.y=y0+FH/2+SLAB/2;g.add(glass);glass.userData.T=T;glass.userData.fl=fl;picks.push(glass);fl.glass=glass;
  glass.add(new THREE.LineSegments(new THREE.EdgesGeometry(glass.geometry),new THREE.LineBasicMaterial({color:fc,transparent:true,opacity:.55})));
  const n=f.rooms.length,cols=n,rows=1,rw=(W-0.6)/cols,rd=(D-0.9)/rows;
  f.rooms.forEach((r,i)=>{const cx=i%cols,cz=Math.floor(i/cols);const bw=rw*0.9,bh=FH*0.62,bd=Math.min(rd*0.6,3);const side=new THREE.MeshStandardMaterial({color:fc,emissive:fc.clone().multiplyScalar(0.18),transparent:true,opacity:kindOf(r.w||'')==='alt'?.45:.9,roughness:.6});const fr=faceMat(r.n,fcs,bw,bh,r.w,r.s),tp=IOS?fr:faceMat(r.n,fcs,bw,bd,r.w,r.s),lr=IOS?fr:faceMat(r.n,fcs,bd,bh,r.w,r.s);if(r.s==='off'){side.color.set('#1A1F2B');side.emissive.set('#000000');side.opacity=.35;fr.opacity=tp.opacity=lr.opacity=.45}else if(r.s==='next'){side.color.set('#F5B942');side.emissive.set('#F5B942').multiplyScalar(.35);side.opacity=.55}else if(r.s==='risk'){side.color.set('#F87171');side.emissive.set('#F87171').multiplyScalar(.45);side.opacity=.95}else if(r.s==='on'&&DATA.usecase){side.color.set('#3DDC97');side.emissive.set('#3DDC97').multiplyScalar(.4);side.opacity=.95}const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),[lr,lr,tp,side,fr,fr]);m.userData.mats=[...new Set([side,fr,tp,lr])];
   m.position.set(-W/2+0.4+rw*(cx+0.5),y0+SLAB+0.08+bh/2,D/2-0.45-rd*(rows-cz-0.5));g.add(m);
   const room={r,m,fl,T,lit:0,i:ROOMS.length,base:side.emissive.clone(),mats:[...new Set([side,fr,tp,lr])]};m.userData.room=room;picks.push(m);fl.rooms.push(room);ROOMS.push(room)});
  
  T.floors.push(fl)});
 T.top=0.12+b.floors.length*FH;const roof=new THREE.Mesh(new THREE.BoxGeometry(W,SLAB,D),new THREE.MeshStandardMaterial({color:col.clone().multiplyScalar(0.62),emissive:col.clone().multiplyScalar(0.18)}));roof.position.y=T.top;g.add(roof);T.roof=roof;
 const name=sprite([(b.step?b.step+' · ':'')+b.n,(b.dom?b.dom+(b.equip?' · ':''):'')+(b.equip?'Equipment: '+eqShort(b.equip):(b.ours?'Our label':''))],{s:Math.max(7,W*1.15),f:50,col:b.col,max:2});name.position.set(0,T.top+0.4,0);g.add(name);T.name=name});
// ---------- roads ----------
const RC={flow:'#D9D3FF',loop:'#C4B5FD',call:'#7DD3FC',approve:'#3DDC97',telemetry:'#F472B6',join:'#F8FAFC'};const RD=[];
scene.updateMatrixWorld(true);const RMF=(T,ft)=>{if(!ft)return null;const fl=T.floors.find(x=>x.f.id===ft[0]);if(!fl)return null;return fl.rooms.find(x=>x.r.n===ft[1])||null};
(DATA.roads||[]).forEach(e=>{const A=B[e.f],Z=B[e.t];if(!A||!Z)return;const col=RC[e.k]||'#D9D3FF';const RA=RMF(A,e.fr),RZ=RMF(Z,e.tr);
 const a=new THREE.Vector3(A.x,0,A.z),b=new THREE.Vector3(Z.x,0,Z.z);const d=b.clone().sub(a);const L=d.length();d.normalize();
 const ea=Math.max(A.W,A.D)/2+0.6,eb=Math.max(Z.W,Z.D)/2+0.6;const p0=a.clone().add(d.clone().multiplyScalar(ea)),p1=b.clone().sub(d.clone().multiplyScalar(eb));
 const blocked=Object.values(B).some(O=>{if(O===A||O===Z)return false;const v=new THREE.Vector3(O.x,0,O.z).sub(a);const t=Math.max(0,Math.min(L,v.dot(d)));const q=a.clone().add(d.clone().multiplyScalar(t));return q.distanceTo(new THREE.Vector3(O.x,0,O.z))<Math.max(O.W,O.D)/2+0.8});
 let c;if(RA&&RZ&&!e.stub){const nrm=new THREE.Vector3(-d.z,0,d.x),wa=new THREE.Vector3(),wz=new THREE.Vector3();RA.m.getWorldPosition(wa);RZ.m.getWorldPosition(wz);
  p0.add(nrm.clone().multiplyScalar(wa.clone().sub(a).dot(nrm)));p0.y=wa.y;p1.add(nrm.clone().multiplyScalar(wz.clone().sub(b).dot(nrm)));p1.y=wz.y;
  const side=new THREE.Vector3(-d.z,0,d.x).multiplyScalar(e.k==='loop'?2.2:blocked?-3:e.k==='flow'?0:0.8);const m=p0.clone().add(p1).multiplyScalar(.5).add(side);
  m.y=blocked?Math.max(A.top,Z.top,...Object.values(B).map(O=>O.top))+3:Math.max(p0.y,p1.y)+(e.k==='flow'?0.8+L*0.04:2+L*0.1);c=new THREE.QuadraticBezierCurve3(p0,m,p1);e.rooms=[RA,RZ]}
 else if(e.stub){d.set(0,0,1);p0.copy(a).add(d.clone().multiplyScalar(ea));p0.y=0.35;p1.copy(p0).add(d.clone().multiplyScalar(1.4));p1.y=0.35;c=new THREE.LineCurve3(p0,p1)}else if(e.k==='flow'&&!blocked){p0.y=p1.y=0.35;c=new THREE.LineCurve3(p0,p1)}else{const side=new THREE.Vector3(-d.z,0,d.x).multiplyScalar(e.k==='loop'?2.2:blocked?-3:0.8);p0.y=1.2;p1.y=1.2;const m=p0.clone().add(p1).multiplyScalar(.5).add(side);m.y=blocked?Math.max(A.top,Z.top,...Object.values(B).map(O=>O.top))+4:4+L*0.12;p0.add(side.clone().multiplyScalar(0.3));p1.add(side.clone().multiplyScalar(0.3));c=new THREE.QuadraticBezierCurve3(p0,m,p1)}
 const tube=new THREE.Mesh(new THREE.TubeGeometry(c,40,e.k==='flow'?0.18:0.1,8,false),new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:e.k==='flow'?0.95:0.8}));scene.add(tube);
 const tip=new THREE.Mesh(new THREE.ConeGeometry(0.42,1,12),new THREE.MeshBasicMaterial({color:col}));tip.position.copy(c.getPoint(0.97));tip.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),c.getTangent(0.97).normalize());scene.add(tip);
 const lb=sprite([e.w||e.l],{s:6.4,f:38,fg:col,bg:'rgba(10,13,19,.8)',max:1});lb.position.copy(c.getPoint(0.5)).add(new THREE.Vector3(0,0.5,0));scene.add(lb);
 let bd=null;if(e.n&&!DATA.hideNums){bd=badge(e.n,col);bd.position.copy(c.getPoint(e.k==='flow'&&!blocked?0.5:0.35)).add(new THREE.Vector3(0,2.3,0));scene.add(bd)}
 const dots=[];for(let i=0;i<(e.k==='flow'?3:2);i++){const s=new THREE.Mesh(new THREE.SphereGeometry(e.k==='flow'?0.28:0.2,10,8),new THREE.MeshBasicMaterial({color:col}));scene.add(s);dots.push({s,u:i/3})}
 RD.push({e,c,dots,tube,tip,lb,bd:e.n?bd:null})});
// districts (combined view)
(DATA.districts||[]).forEach(d=>{const w=d.box[2]*U,h=d.box[3]*U;const p=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:d.col,transparent:true,opacity:.07}));p.rotation.x=-Math.PI/2;p.position.set((d.box[0]+d.box[2]/2)*U,0.02,(d.box[1]+d.box[3]/2)*U);scene.add(p);
 const lb=sprite([d.n,d.sub||''],{s:14,f:56,col:d.col,max:2});lb.position.set(d.box[0]*U+7.5,0.2,d.box[1]*U+1);lb.center.set(0.5,0);scene.add(lb)});
// ground
const bb=new THREE.Box3();Object.values(B).forEach(T=>{bb.expandByPoint(new THREE.Vector3(T.x-T.W,0,T.z-T.D));bb.expandByPoint(new THREE.Vector3(T.x+T.W,T.top+3,T.z+T.D))});
const gw=bb.max.x-bb.min.x+26,gd=bb.max.z-bb.min.z+26;const gp=new THREE.Mesh(new THREE.BoxGeometry(gw,0.6,gd),new THREE.MeshStandardMaterial({color:'#1B2433'}));gp.position.set((bb.min.x+bb.max.x)/2,-0.3,(bb.min.z+bb.max.z)/2);scene.add(gp);
gp.add(new THREE.LineSegments(new THREE.EdgesGeometry(gp.geometry),new THREE.LineBasicMaterial({color:'#2A3350'})));
let GLS=null;if(DATA.ground){const gl=sprite(['Ground: '+DATA.ground.n],{s:16,f:46,col:'#64748B',max:1});gl.position.set(bb.min.x-6,0.1,bb.min.z-9);gl.center.set(0,0);scene.add(gl);GLS=gl}
// ---------- camera ----------
function hdrH(){return document.querySelector('header').offsetHeight}
let F=null;function fly(p,t,anim){if(!anim){camera.position.copy(p);controls.target.copy(t);controls.update();return}F={p0:camera.position.clone(),t0:controls.target.clone(),p1:p,t1:t,k:0}}
function fit(box,anim){const c=box.getCenter(new THREE.Vector3());const R=box.getBoundingSphere(new THREE.Sphere()).radius;const v=camera.fov*Math.PI/360,h=Math.atan(Math.tan(v)*camera.aspect);
 const sz=box.getSize(new THREE.Vector3());const tall=sz.y>1.5*Math.max(sz.x,sz.z);const dir=(tall?new THREE.Vector3(0.45,0.28,0.85):camera.aspect<1?new THREE.Vector3(0,0.85,0.6):new THREE.Vector3(0.05,0.5,0.86)).normalize();const dist=R/Math.sin(Math.min(v,h))*(tall?(camera.aspect<1?1.0:0.95):camera.aspect<1?0.92:0.7);if(tall)c.y+=sz.y*0.05;if(!fit.done){scene.fog.near=dist*1.4;scene.fog.far=dist*4;fit.done=1}c.z+=camera.aspect<1?0:R*0.08;fly(c.clone().add(dir.multiplyScalar(dist)),c,anim)}
function resize(){renderer.setSize(innerWidth,innerHeight,false);camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();document.documentElement.style.setProperty('--hdr',(hdrH()+6)+'px');const c=document.getElementById('card');c.style.top=innerWidth>640?(hdrH()+8)+'px':''}
addEventListener('resize',resize);resize();fit(bb,false);
function focusB(T){const b=new THREE.Box3(new THREE.Vector3(T.x-T.W,0,T.z-T.D),new THREE.Vector3(T.x+T.W,T.top+2,T.z+T.D));fit(b.expandByScalar(3),true)}
// ---------- card ----------
const card=document.getElementById('card');let SEL=null,roomLabels=[];
function qFor(R){const Q=(DATA.questions||{}).items||[];return Q.filter(q=>q.rooms.some(x=>x.b===R.T.b.id&&x.f===R.fl.f.id&&R.r.n.startsWith(x.r))).map(q=>q.q)}
function roomHtml(R){const r=R.r;const qs=qFor(R);return `<div class="opt on" id="rm${R.i}"><span class="n">${esc(r.n)}</span> <span class="g">(${esc(r.src)})</span>
 <div style="margin-top:4px">${whenTag(r.w||'always')}</div>${techLine(R)}${r.s?`<div class="uc ${r.s}">For this agent: <b>${({on:'IN USE',risk:'HAS IT, WITH A GAP',next:'RECOMMENDED',off:'NOT USED HERE'})[r.s]||r.s.toUpperCase()}</b>${r.uw?' · '+esc(r.uw):''}${r.ux?' <span class="g">('+esc(r.ux)+')</span>':''}</div>`:''}<div class="io"><span>In</span>${esc(r.i)}<span>Runs</span>${esc(r.run)}<span>Out</span>${esc(r.out)}<span>Why</span>${esc(r.y||'')}<span>Without</span>${esc(r.wo||'')}${r.ex?`<span>✓ Positive</span>${esc(r.ex)}`:''}${r.exn?`<span>✗ Negative</span>${esc(r.exn)}`:''}</div>${r.m?`<div class="w">Method: ${esc(r.m)}</div>`:''}${r.idx&&r.idx.length?`<div class="g">Index: ${esc(r.idx.join(', '))}</div>`:''}${qs.length?`<div class="qs"><b>Interview questions this room answers</b>${qs.map(q=>`<div>• ${esc(q)}</div>`).join('')}</div>`:''}</div>`}
function optsHtml(f){const O=(DATA.options||{})[f.idx];if(!O)return '';const lab={on:'ON',next:'NEXT',off:'OFF'};
 return `<details><summary>All official options for ${esc(f.idx)} (${O.length}): on, next, off for the RCA use case</summary>`+O.map(o=>`<div class="opt ${o.s}"><span class="s ${o.s}">${lab[o.s]}</span><span class="n">${esc(o.n)}</span>${o.w?`<div class="w">${esc(o.w)}</div>`:''}</div>`).join('')+'</details>'}
function homes(f){const H=(f.idx_rows||[]);return H.length?`<div class="meta"><b>Index rows homed here:</b> ${H.map(esc).join(' · ')}</div>`:''}
function openCard(T,R){SEL=T;const b=T.b;card.innerHTML=`<button class="btn x" aria-label="Close">✕</button><h2>${esc(b.n)}</h2>${b.dom?`<div class="meta"><i class="sw" style="background:${b.col}"></i><b>Area:</b> ${esc(b.dom)}</div>`:''}${b.ours?'<div class="meta">Our label</div>':''}${b.equip?`<div class="meta"><b>Equipment:</b>${eqList(b.equip)}</div>`:''}`+
 roadsHtml(b.id)+T.floors.map(fl=>`<h3>${fl.f.col?`<i class="sw" style="background:${fl.f.col}"></i>`:''}Floor ${esc(fl.f.idx&&fl.f.idx!==fl.f.id?fl.f.idx:(fl.f.idx||''))} ${esc(fl.f.n)} <span class="g">(${esc(fl.f.src)})</span></h3>`+homes(fl.f)+fl.rooms.map(roomHtml).join('')+optsHtml(fl.f)).join('');
 card.hidden=false;card.scrollTop=0;document.body.classList.add('carded');card.querySelector('.x').onclick=closeCard;
  Object.values(B).forEach(t=>t.floors.forEach(fl=>fl.glass.material.opacity=t===T?0.16:0.05));applySw();
 
 if(R)hlRoom(R)}
function roadsHtml(id){const E=(DATA.roads||[]).filter(e=>e.f===id||e.t===id);if(!E.length)return '';const nm=k=>B[k]?B[k].b.n:k;
 return '<h3>Roads</h3>'+E.map(e=>`<div class="meta">${e.f===id?'→ Out to <b>'+esc(nm(e.t))+'</b>':'← In from <b>'+esc(nm(e.f))+'</b>'}: <b>${esc(e.w||e.l)}</b>${e.fr&&e.tr?`<br><span class="g">from room ${esc(e.fr[0])} ${esc(e.fr[1])} → to room ${esc(e.tr[0])} ${esc(e.tr[1])}</span>`:''}</div>`).join('')}
function hlRoom(R){const el=card.querySelector('#rm'+R.i);if(el){el.classList.add('hl');el.scrollIntoView({block:'center',behavior:'smooth'});setTimeout(()=>el.classList.remove('hl'),1800)}R.lit=2}
function closeCard(){card.hidden=true;document.body.classList.remove('carded');SEL=null;roomLabels.forEach(s=>s.parent.remove(s));roomLabels=[];Object.values(B).forEach(t=>t.floors.forEach(fl=>fl.glass.material.opacity=t.b.ours?0.05:0.08));applySw()}
addEventListener('keydown',e=>{if(e.key==='Escape'){if(!card.hidden)closeCard();else if(document.body.classList.contains('focus'))setFocus(false)}});
// ---------- city panel: ground, layout switch, road properties, city rules ----------
const P=document.getElementById('city');
P.innerHTML=`<button class="btn" id="cityBtn" aria-expanded="false">City rules, layout, roads</button><div id="cityBody" hidden>`+
 (DATA.layout?`<h3>Layout: ${esc(DATA.layout.n)}${DATA.layout.idx?' ('+esc(DATA.layout.idx)+')':''} <span class="g">(${esc(DATA.layout.src)})</span></h3><div class="g">${esc(DATA.layout.note)}</div>`+DATA.layout.options.map((o,i)=>`<div class="meta">${i?'○':'●'} <b>${esc(o[0])}</b> <span class="g">(${esc(o[1])})</span>: ${esc(o[2])}</div>`).join(''):'')+
 (DATA.roadprops?'<h3>Roads carry</h3>'+DATA.roadprops.map(r=>`<div class="meta">${esc(r.n)}${r.idx.length?' <span class="g">· '+esc(r.idx.join(', '))+'</span>':''}</div>`).join(''):'<h3>Roads</h3><div class="meta">The control flow of 1·7 Orchestration.</div>')+
 (DATA.questions?`<h3>Interview questions (${DATA.questions.items.length})</h3><div class="g">Each maps to the rooms that answer it. Tap a building to see them on its rooms.</div>`+DATA.questions.items.map(q=>`<div class="meta"><b>${esc(q.q)}</b>${q.k==='OUT'?` <span class="g">· ${esc(DATA.questions.out)}</span>`:` <span class="g">→ ${esc([...q.rooms.map(x=>x.r),...q.rules].join(' · '))}</span>`}</div>`).join('')+`<div class="g">Questions: <a href="${DATA.questions.src[1]}" target="_blank" rel="noopener">${esc(DATA.questions.src[0])}</a></div>`:'')+'<h3>City rules: apply to every building</h3>'+DATA.rules.map(r=>`<div class="meta"><b>${esc(r.id)} ${esc(r.n)}</b> <span class="g">(${esc(r.src)})</span> → ${esc(r.applies)}${r.note?'. '+esc(r.note):''}${r.idx&&r.idx.length?' <span class="g">· '+esc(r.idx.join(', '))+'</span>':''}</div>`).join('')+
 (DATA.ground?`<h3>Ground</h3><div class="meta">${esc(DATA.ground.n)}${DATA.ground.note?'. '+esc(DATA.ground.note):''}</div>`+(DATA.ground.rooms||[]).map(r=>`<div class="meta">• <b>${esc(r.n)}</b> (${esc(r.src)}): ${esc(r.i)} → ${esc(r.run)} → ${esc(r.out)}</div>`).join(''):'')+
 `<div class="g" style="margin-top:8px">${esc(DATA.order_note||'')} City, building, floor, room and road are our labels; every name on them is official.</div></div>`;
document.getElementById('cityBtn').onclick=e=>{const b=document.getElementById('cityBody');b.hidden=!b.hidden;e.target.setAttribute('aria-expanded',!b.hidden)};
// ---------- search ----------
const qi=document.getElementById('q'),cnt=document.getElementById('count');
function apply(){const t=qi.value.toLowerCase().split(/\s+/).filter(Boolean);let n=0;ROOMS.forEach(R=>{const s=(R.r.n+' '+R.r.src+' '+R.fl.f.n+' '+(R.fl.f.idx||'')+' '+R.T.b.n+' '+R.r.run+' '+(R.r.m||'')+' '+(R.r.idx||[]).join(' ')).toLowerCase();R.hit=!t.length||t.every(k=>s.includes(k));R.mats.forEach(m=>m.opacity=R.hit?0.92:0.1);if(R.hit)n++});
 cnt.textContent=(DATA.build?`Build ${DATA.build} · `:'')+`${DATA.buildings.length} building${DATA.buildings.length>1?'s':''} · ${DATA.buildings.reduce((a,b)=>a+b.floors.length,0)} floors · ${ROOMS.length} rooms${t.length?' · '+n+' match':''}`}
qi.addEventListener('input',apply);qi.addEventListener('keydown',e=>{if(e.key==='Enter'){const h=ROOMS.filter(R=>R.hit);if(h.length){const Ts=[...new Set(h.map(R=>R.T))];if(Ts.length===1){focusB(Ts[0]);openCard(Ts[0],h[0])}}qi.blur()}});apply();
function setFocus(v){if(v)scrollTo(0,0);document.body.classList.toggle('focus',v);document.getElementById('focusBtn').setAttribute('aria-pressed',v);
 const d=document.documentElement;try{if(v&&d.requestFullscreen&&!document.fullscreenElement)d.requestFullscreen().catch(()=>{});else if(!v&&document.fullscreenElement)document.exitFullscreen().catch(()=>{})}catch(e){}
 setTimeout(()=>{resize();fit(bb,true)},120)}
if(DATA.build)document.getElementById('focusExit').textContent='✕ Exit focus · build '+DATA.build;
document.getElementById('focusBtn').onclick=()=>setFocus(true);document.getElementById('focusExit').onclick=()=>setFocus(false);
document.addEventListener('fullscreenchange',()=>{if(!document.fullscreenElement&&document.body.classList.contains('focus'))setFocus(false)});
addEventListener('keydown',e=>{if(e.key==='f'&&document.activeElement.tagName!=='INPUT')setFocus(!document.body.classList.contains('focus'))});
document.getElementById('reset').onclick=()=>{closeCard();fit(bb,true)};
// ---------- picking ----------
const ray=new THREE.Raycaster(),mv=new THREE.Vector2();let down=null;
// ---------- zoom to the pointer (mouse wheel, Mac trackpad pinch or two-finger scroll), keys, double-click ----------
controls.enableZoom=false;controls.zoomSpeed=1;
const GP=new THREE.Plane(new THREE.Vector3(0,1,0),0);
function pointAt(cx,cy){mv.set(cx/innerWidth*2-1,-cy/innerHeight*2+1);ray.setFromCamera(mv,camera);const h=ray.intersectObjects(picks,false)[0];if(h)return h.point.clone();const p=new THREE.Vector3();return ray.ray.intersectPlane(GP,p)?p:controls.target.clone()}
function zoomAt(P,f){if(typeof bb!=='undefined'){const _r=bb.getBoundingSphere(new THREE.Sphere()).radius;if(!P||!bb.clone().expandByScalar(_r*0.05).containsPoint(P))P=controls.target.clone()}const d=camera.position.distanceTo(P);const nd=Math.max(2.5,Math.min(900,d*f));f=nd/d;F=null;
 camera.position.sub(P).multiplyScalar(f).add(P);controls.target.sub(P).multiplyScalar(f).add(P);controls.update()}
cv.addEventListener('wheel',e=>{e.preventDefault();const px=e.deltaMode===1?e.deltaY*16:e.deltaY;
 const k=e.ctrlKey?0.012:0.0022;zoomAt(pointAt(e.clientX,e.clientY),Math.exp(Math.max(-60,Math.min(60,px))*k))},{passive:false});
function zoomBtn(f){zoomAt(controls.target.clone(),f)}
 /* pinch on phones and tablets (the library's own zoom is off so the wheel can zoom to the pointer) */
 {let pd=0;const T=e=>e.touches;const dist=t=>Math.hypot(t[0].clientX-t[1].clientX,t[0].clientY-t[1].clientY);
  cv.addEventListener('touchstart',e=>{if(T(e).length===2)pd=dist(T(e))},{passive:true});
  cv.addEventListener('touchmove',e=>{if(T(e).length!==2||!pd)return;e.preventDefault();const d=dist(T(e));if(d<1)return;
   const mx=(T(e)[0].clientX+T(e)[1].clientX)/2,my=(T(e)[0].clientY+T(e)[1].clientY)/2;zoomAt(pointAt(mx,my),Math.max(0.5,Math.min(2,pd/d)));pd=d},{passive:false});
  cv.addEventListener('touchend',e=>{if(T(e).length<2)pd=0},{passive:true});
 /* trackpad pinch in Safari on Mac sends gesture events, not ctrl+wheel */
  if(!('ontouchstart' in window)){let gs=1;cv.addEventListener('gesturestart',e=>{e.preventDefault();gs=1},{passive:false});
  cv.addEventListener('gesturechange',e=>{e.preventDefault();const s=e.scale||1;zoomAt(pointAt(e.clientX||innerWidth/2,e.clientY||innerHeight/2),Math.max(0.5,Math.min(2,gs/s)));gs=s},{passive:false});
  cv.addEventListener('gestureend',e=>{e.preventDefault()},{passive:false})}}
/* keep the camera near the city: a fast pinch or a zoom toward the sky can no longer fly it away */
function guard(){if(typeof bb==='undefined'||!bb)return;const c=bb.getCenter(new THREE.Vector3());const R=bb.getBoundingSphere(new THREE.Sphere()).radius;
 const t=controls.target;const lim=bb.clone().expandByScalar(R*0.25);if(!lim.containsPoint(t)){const n=lim.clampPoint(t,new THREE.Vector3());camera.position.add(n.clone().sub(t));t.copy(n)}
 const d=camera.position.distanceTo(c),mx=R*4;if(d>mx){camera.position.sub(c).multiplyScalar(mx/d).add(c)}
 if(camera.position.y<0.5)camera.position.y=0.5}
controls.addEventListener('change',guard);
/* iOS can unload the 3D view when memory is short: offer a reload instead of a black screen */
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();let m=document.getElementById('glLost');if(!m){m=document.createElement('button');m.id='glLost';m.className='btn ui';
 m.textContent='The browser unloaded the 3D view. Tap to reload it.';m.style.cssText='position:fixed;left:50%;top:45%;transform:translate(-50%,-50%);z-index:60;font-size:16px;padding:14px 18px';
 m.onclick=()=>location.reload();document.body.appendChild(m)}},false);
function pan(dx,dz){const d=camera.position.distanceTo(controls.target)*0.08;const fw=new THREE.Vector3().subVectors(controls.target,camera.position);fw.y=0;fw.normalize();const rt=new THREE.Vector3(-fw.z,0,fw.x);
 const m=rt.multiplyScalar(dx*d).add(fw.multiplyScalar(dz*d));camera.position.add(m);controls.target.add(m);controls.update()}
addEventListener('keydown',e=>{if(document.activeElement&&/INPUT|TEXTAREA/.test(document.activeElement.tagName))return;const k=e.key;
 if(k==='+'||k==='=')zoomBtn(0.8);else if(k==='-'||k==='_')zoomBtn(1.25);else if(k==='ArrowLeft')pan(-1,0);else if(k==='ArrowRight')pan(1,0);else if(k==='ArrowUp')pan(0,1);else if(k==='ArrowDown')pan(0,-1);else return;e.preventDefault()});
cv.addEventListener('dblclick',e=>{{const P=pointAt(e.clientX,e.clientY);const dir=camera.position.clone().sub(controls.target).normalize();fly(P.clone().add(dir.multiplyScalar(18)),P,true)}});
{const zi=document.getElementById('zin'),zo=document.getElementById('zout');if(zi)zi.onclick=()=>zoomBtn(0.7);if(zo)zo.onclick=()=>zoomBtn(1.4);const fr=document.getElementById('fzreset');if(fr)fr.onclick=()=>document.getElementById('reset').click();const fi=document.getElementById('fzin'),fo=document.getElementById('fzout');if(fi)fi.onclick=()=>zoomBtn(0.7);if(fo)fo.onclick=()=>zoomBtn(1.4)}

cv.addEventListener('pointerdown',e=>{down=[e.clientX,e.clientY]});
cv.addEventListener('pointerup',e=>{if(!down||Math.hypot(e.clientX-down[0],e.clientY-down[1])>6){down=null;return}down=null;mv.set(e.clientX/innerWidth*2-1,-e.clientY/innerHeight*2+1);ray.setFromCamera(mv,camera);
 const h=ray.intersectObjects(picks,false);const hr=h.find(x=>x.object.userData.room);if(hr){const R=hr.object.userData.room;pause();if(SEL!==R.T)openCard(R.T,R);else hlRoom(R);return}
 const hb=h.find(x=>x.object.userData.T);if(hb){pause();openCard(hb.object.userData.T)}});
// ---------- play: one request on its real path, room by room, with what it carries ----------
const WALK=(DATA.walk||[]).map(w=>{const T=B[w.b];if(!T)return null;const fl=T.floors.find(x=>x.f.id===w.f);if(!fl)return null;const R=fl.rooms.find(x=>x.r.n.startsWith(w.r));return R?{T,fl,R,p:w.p||'',x:w.x||''}:null}).filter(Boolean);
const bar=document.getElementById('play'),pbtn=document.getElementById('pplay'),ptx=bar.querySelector('.t'),pn=bar.querySelector('.n'),rng=document.getElementById('prange');
const pk=new THREE.Mesh(new THREE.SphereGeometry(0.6,20,16),new THREE.MeshBasicMaterial({color:'#FFFFFF'}));pk.add(new THREE.Mesh(new THREE.SphereGeometry(1.1,20,16),new THREE.MeshBasicMaterial({color:'#8B7CF6',transparent:true,opacity:.35})));pk.visible=false;scene.add(pk);
let pl=null;function payload(t){if(pl){pk.remove(pl);pl.material.map.dispose()}pl=sprite(['Carrying: '+t],{s:5,f:44,col:'#FFFFFF',bg:'rgba(83,74,183,.95)',max:2});pl.material.depthTest=false;pl.renderOrder=999;pl.position.set(0,2.2,0);pk.add(pl)}
let follow=true;const fb=document.getElementById('follow');if(fb){fb.onclick=()=>{follow=!follow;fb.setAttribute('aria-pressed',follow);fb.textContent=follow?'Follow: on':'Follow: off';if(!follow)fit(bb,true)}}
let on=false,si=-1,from=null,mt=0,hold=0,SPD=1;const HOLD=3.2,MOVE=1.0;
function setOn(v){document.body.classList.toggle('playing',v);on=v;pbtn.textContent=v?'❚❚ Pause':'▶ Play';pbtn.setAttribute('aria-pressed',v)}
function pause(){if(on)setOn(false)}pbtn.onclick=()=>{if(!on&&!card.hidden)closeCard();setOn(!on)};setOn(false);
const sb=document.getElementById('pspeed');sb.onclick=()=>{SPD=SPD===1?0.5:SPD===0.5?2:1;sb.textContent=SPD+'×'};
const rp=R=>{const p=R.m.getWorldPosition(new THREE.Vector3());p.y+=FH*0.45;return p};
const WL={always:['ALWAYS','#3DDC97'],if:['ONLY IF','#F5B942'],alt:['ALTERNATIVE','#A5B4FC']};
function whenTag(w){const k=kindOf(w),c=WL[k];return `<span class="wt" style="background:${c[1]}">${c[0]}</span>${k==='always'?'':' '+esc(w.replace(/^(if|alt): /,''))}`}
function show(k){const S=WALK[k];pn.textContent=`Step ${k+1} of ${WALK.length}`;rng.value=k+1;const f=S.fl.f,r=S.R.r;
 ptx.innerHTML=`<div><b>${esc(S.T.b.n)}</b> › ${esc(f.idx&&f.idx!==f.id?f.idx+' ':(f.idx?f.id+' ':''))}${esc(f.n)} › <b>${esc(r.n)}</b> <span class="g">(${esc(r.src)})</span> ${whenTag(r.w||'always')}${r.s&&r.s!=='on'?' <span class="wt" style="background:#5B6475;color:#fff">'+r.s.toUpperCase()+'</span>':''}</div>`+
 `<div><span class="lab">Carrying</span> ${esc(S.p)}</div><div><span class="lab">Runs</span> ${esc(r.run)} → ${esc(r.out)}</div><div><span class="lab">Why</span> ${esc(r.y||'')}</div>`+(r.ex?`<div><span class="lab">✓ Positive</span> ${esc(r.ex)}</div>`:'')+(r.exn?`<div><span class="lab">✗ Negative</span> ${esc(r.exn)}</div>`:'')+(S.x?`<div class="br"><span class="lab">Branch</span> ${esc(S.x)}</div>`:'');
 payload(S.p);S.R.lit=HOLD/SPD+0.6;if(follow){const t=S.R.m.getWorldPosition(new THREE.Vector3());const d=camera.position.clone().sub(controls.target);d.y=0;d.setLength(1);d.add(new THREE.Vector3(0,0.2,0)).setLength(innerWidth<640?20:15);fly(t.clone().add(d),t,true)}}
function go(k,anim){k=(k+WALK.length)%WALK.length;const S=WALK[k];from=anim&&pk.visible?pk.position.clone():null;si=k;mt=0;hold=0;if(!from){pk.position.copy(rp(S.R));pk.visible=true;show(si);hold=1e-6}}
function step(){go(si+1,true)}
document.getElementById('pprev').onclick=()=>{pause();go(si<0?0:si-1,false)};document.getElementById('pnext').onclick=()=>{pause();go(si+1,false)};
rng.max=WALK.length;rng.oninput=()=>{pause();go(+rng.value-1,false)};
if(!WALK.length)bar.hidden=true;
// ---------- key and first-visit tour ----------
const TOUR=[['The city','One system. Each building is a part that runs. Roads show what one building hands to the next; numbers are the order a request takes.',null],
 ['A building','Tap a building to open it. Its card lists every floor and room, the roads in and out, and the products (equipment) it is built with.','big'],
 ['A floor','Each floor is one official concept. Its name is on the floor plate, with the index id and how many rooms it has.','big'],
 ['A room','Each room is an official option that executes. Its tag says when it runs: ALWAYS, ONLY IF a condition holds, or as an ALTERNATIVE to another room. Open it for In, Runs, Out, Why and Without it.','big'],
 ['Play','Play walks one request on its real path. The dot shows what it carries; the bar shows the room, why it runs and any branch. Use ◀ ▶ to step, 1× to change speed, Follow to fly along.',null]];
const tv=document.getElementById('tour');let ti=0;
function tourShow(){const t=TOUR[ti];tv.innerHTML=`<div class="tb"><div class="g">Quick tour ${ti+1} of ${TOUR.length}</div><h3>${esc(t[0])}</h3><p>${esc(t[1])}</p><div class="tr"><button class="btn" id="tskip">Skip</button><button class="btn on" id="tnext">${ti<TOUR.length-1?'Next':'Start'}</button></div></div>`;tv.hidden=false;
 const T=t[2]==='big'?Object.values(B).find(x=>x.b.big):null;if(T)focusB(T);else fit(bb,true);
 document.getElementById('tskip').onclick=tourEnd;document.getElementById('tnext').onclick=()=>{if(++ti<TOUR.length)tourShow();else tourEnd()}}
function tourEnd(){tv.hidden=true;fit(bb,true);try{localStorage.setItem('cityTour','1')}catch(e){}}
document.getElementById('help').onclick=()=>{ti=0;closeCard();pause();tourShow()};
{const k=document.getElementById('key');const sp=document.createElement('div');sp.className='areas';
 sp.innerHTML='<details'+(innerWidth>1100?' open':'')+'><summary><b>Colour = component</b> '+(DATA.legend||[]).map(g=>`<i style="background:${g.items[0].col}"></i>`).join('')+'</summary>'+(DATA.legend||[]).map(g=>`<div class="lg"><span class="g">${esc(g.n)}</span>${g.items.map(i=>`<span><i style="background:${i.col}"></i>${esc(i.n)}</span>`).join('')}</div>`).join('')+
 (DATA.floorcats?'<div class="lg"><span class="g">Floor colours</span>'+DATA.floorcats.map(d=>`<span><i style="background:${d.col}"></i>${esc(d.n)}</span>`).join('')+'</div>':'')+'</details>';k.insertBefore(sp,k.firstChild)}
if(DATA.usecase){const k=document.getElementById('key');const sp=document.createElement('span');sp.innerHTML='<i style="background:#3DDC97"></i>In use <i style="background:#F87171"></i>Has it, with a gap <i style="background:#F5B942"></i>Recommended <i style="background:#1A1F2B;outline:1px solid #5B6475"></i>Not used here';k.insertBefore(sp,document.getElementById('help'))}
let seen=false;try{seen=!!localStorage.getItem('cityTour')}catch(e){}if(!seen)setTimeout(()=>{ti=0;tourShow()},600);

// step badges sit on their own building (front-left corner of the roof), so the number never drifts to another building when the view turns
Object.values(B).forEach(T=>{const st=T.b.step;if(!st)return;const n=parseInt(String(st).replace(/\D/g,''),10);if(!n)return;const bd=badge(n,T.col||'#8B7CF6');bd.position.set(T.x-T.W/2+0.2,T.top+1.3,T.z+T.D/2-0.2);bd.scale.set(2.1,2.1,1);scene.add(bd);T.badge=bd});
// ---------- switches: a family or technology switched off turns its rooms dark; rooms stay in place ----------
const FAMS=DATA.switches||[],CLOUD='Cloud (AWS)';let SWS={};try{SWS=JSON.parse(localStorage.getItem('jaSw')||'{}')||{}}catch(e){}
const ROADK=[['call','Calls and data'],['approve','Approval'],['loop','Feedback'],['telemetry','Telemetry'],['join','Joins']].filter(k=>(DATA.roads||[]).some(e=>e.k===k[0]));
const swOn=k=>SWS[k]!==false,TSRC={};FAMS.forEach(F=>F.techs.forEach(t=>TSRC[t.n]=t.src));
const roomOn=R=>!R.r.fam||(swOn('f:'+R.r.fam)&&swOn('t:'+R.r.tech));
function techLine(R){const r=R.r;if(!r.tech)return '';const cl=swOn('f:'+CLOUD);const ro=cl?(r.aws||r.dflt):(r.dflt||r.aws);
 return `<div class="g" style="margin-top:4px"><b>Technology:</b> ${esc(r.tech)} (${esc(TSRC[r.tech]||'')}) · ${esc(r.fam)}${ro?` · <b>Runs on:</b> ${esc(ro)}${cl&&r.aws&&r.aws!==r.dflt?' (AWS)':''}`:''}${roomOn(R)?'':' · <b>Switched off</b>'}</div>`}
const BLK=new THREE.Color('#000000');
function dk(m,d,op){if(!m.userData.o)m.userData.o={c:m.color.clone(),op:m.opacity,e:m.emissive?m.emissive.clone():null};const o=m.userData.o;if(d){m.color.copy(BLK);if(m.emissive)m.emissive.copy(BLK);if(op!=null){m.transparent=true;m.opacity=op}}else{m.color.copy(o.c);if(m.emissive&&o.e)m.emissive.copy(o.e);m.opacity=o.op}m.needsUpdate=true}
function darken(R,d){if(!!R.dark===d)return;R.dark=d;R.mats.forEach(m=>dk(m,d,d?1:null))}
function applySw(){let off=0;ROOMS.forEach(R=>{const d=!roomOn(R);darken(R,d);if(d)off++});
 Object.values(B).forEach(T=>T.floors.forEach(fl=>{const d=fl.rooms.length&&fl.rooms.every(R=>R.dark);fl.dark=d;const gm=fl.glass.material;if(!gm.userData.o)gm.userData.o={c:gm.color.clone()};if(d){gm.color.copy(BLK);gm.opacity=0.9}else gm.color.copy(gm.userData.o.c);
  fl.glass.children.forEach(c=>c.material&&dk(c.material,d,d?1:null));if(fl.slab)[...new Set([].concat(fl.slab.material))].forEach(m=>dk(m,d,d?1:null))}));
 Object.values(B).forEach(T=>{const rs=T.floors.flatMap(f=>f.rooms),all=rs.length&&rs.every(R=>R.dark);T.dark=all;if(T.badge)T.badge.visible=!all;if(T.name)dk(T.name.material,all,null);if(T.roof)dk(T.roof.material,all,null)});
 const cl=swOn('f:'+CLOUD);gp.material.color.set(cl?'#1B2433':'#000000');if(GLS)dk(GLS.material,!cl,null);
 RD.forEach(r=>{const k=r.e.k,shown=k==='flow'||swOn('r:'+k);const A=B[r.e.f],Z=B[r.e.t];const blk=!!((A&&A.dark)||(Z&&Z.dark)),dim=!blk&&SEL&&r.e.f!==SEL.b.id&&r.e.t!==SEL.b.id;
  [r.tube,r.tip,r.lb].forEach(o=>o.visible=shown);if(r.bd)r.bd.visible=shown&&!dim&&!blk;r.dots.forEach(d=>d.s.visible=shown&&!dim&&!blk);
  [r.tube.material,r.tip.material,r.lb.material].forEach(m=>dk(m,blk,null));
  r.tube.material.opacity=dim?0.12:(k==='flow'?0.95:0.8);r.tip.material.transparent=true;r.tip.material.opacity=dim?0.15:1;r.lb.material.opacity=dim?0.15:1;r.lb.material.transparent=true});
 const J=document.getElementById('journey');if(J){J.querySelectorAll('li[data-r]').forEach(li=>{li.hidden=!!ROOMS[+li.dataset.r].dark});J.querySelectorAll('ol').forEach(ol=>{const h=ol.previousElementSibling;const any=[...ol.children].some(li=>!li.hidden);ol.hidden=!any;if(h&&h.tagName==='H3')h.hidden=!any});
  const nt=document.getElementById('swNote');if(nt){nt.hidden=!off;nt.textContent=`Switched off: ${off} room${off>1?'s':''} hidden. Turn them back on with the switches at the top.`}}
 const sc=document.getElementById('swCount');if(sc)sc.textContent=off?`${ROOMS.length-off}/${ROOMS.length} lit`:'all on';const ss=document.getElementById('swSum');if(ss)ss.classList.toggle('on',!!off||Object.keys(SWS).length>0);
 document.querySelectorAll('#sw [data-k]').forEach(b=>b.setAttribute('aria-pressed',swOn(b.dataset.k)?'true':'false'));
 if(SEL&&!card.hidden){card.querySelectorAll('.opt[id^=rm]').forEach(el=>{const R=ROOMS[+el.id.slice(2)];el.style.opacity=R&&R.dark?0.45:1})}}
(function(){const el=document.getElementById('sw');if(!el||!FAMS.length)return;const cnt=f=>ROOMS.filter(R=>R.r.fam===f).length,tcnt=t=>ROOMS.filter(R=>R.r.tech===t).length;
 const chip=(k,n,c)=>`<button class="btn sc" data-k="${esc(k)}" aria-pressed="true">${esc(n)}${c!=null?` <span class="g">${c}</span>`:''}</button>`;
 const fams=FAMS.filter(F=>cnt(F.n)||F.n===CLOUD);
 el.innerHTML=`<details><summary class="btn" id="swSum">Switches · <span id="swCount"></span></summary><div class="swp"><div class="swh"><b>Switch parts of the system on or off</b><button class="btn" id="swDone">Done</button></div>`+
  `<div class="swr"><span class="g swl">Families</span>${fams.map(F=>chip('f:'+F.n,F.n,F.n===CLOUD?null:cnt(F.n))).join('')}<button class="btn" id="swAll">All on</button></div>`+
  fams.map(F=>{const ts=F.techs.filter(t=>tcnt(t.n));return ts.length?`<div class="swr"><span class="g swl">${esc(F.n)}: technologies</span>${ts.map(t=>chip('t:'+t.n,t.n,tcnt(t.n))).join('')}</div>`:''}).join('')+
  (ROADK.length?`<div class="swr"><span class="g swl">Connectors (the request path always shows; tap a building to see only its connectors)</span>${ROADK.map(k=>chip('r:'+k[0],k[1])).join('')}</div>`:'')+
  `<div class="g swn">Off: rooms, floors and buildings turn black but stay in place. Cloud (AWS) off: the ground turns black and each room's "Runs on" shows the default technology instead of the AWS service. Sources: AWS product categories, OpenAI (A practical guide to building agents), Anthropic, AWS Well-Architected, OpenTelemetry, FinOps Foundation.</div></div></details>`;
 el.querySelector('#swDone').onclick=()=>el.querySelector('details').open=false;
 el.querySelector('details').addEventListener('toggle',e=>document.body.classList.toggle('swopen',e.target.open));
 el.addEventListener('click',e=>{const b=e.target.closest('[data-k]');if(b){const k=b.dataset.k;if(swOn(k))SWS[k]=false;else delete SWS[k]}else if(e.target.id==='swAll')SWS={};else return;
  try{localStorage.setItem('jaSw',JSON.stringify(SWS))}catch(x){}applySw();if(SEL&&!card.hidden){const T=SEL,st=card.scrollTop;openCard(T);card.scrollTop=st}})})();
applySw();
(function(){const pl=document.getElementById('play');if(!pl||!window.ResizeObserver)return;new ResizeObserver(()=>document.documentElement.style.setProperty('--playh',pl.offsetHeight+'px')).observe(pl)})();
// ---------- loop ----------
let LT=0;(function tick(){requestAnimationFrame(tick);if(document.hidden)return;const now=performance.now()/1000,dt=LT?Math.min(0.25,now-LT):0.016;LT=now;
 if(F){F.k=Math.min(1,F.k+dt*2.2);const e=1-Math.pow(1-F.k,3);camera.position.lerpVectors(F.p0,F.p1,e);controls.target.lerpVectors(F.t0,F.t1,e);if(F.k>=1)F=null}
 {const near=camera.position.distanceTo(controls.target)<45;BADGES.forEach(b=>{b.material.opacity=near?0.12:1;b.material.transparent=true})}
 RD.forEach(r=>r.dots.forEach(d=>{d.u=(d.u+dt*(r.e.k==='flow'?0.22:0.15))%1;d.s.position.copy(r.c.getPoint(d.u))}));
 ROOMS.forEach(R=>{const sd=R.mats[0],tx=R.mats.slice(1);if(R.dark){sd.emissive.set('#000000');tx.forEach(m=>{m.emissiveIntensity=0;m.emissive.set('#000000')});R.m.scale.set(1,1,1);return}if(R.lit>0){R.lit-=dt;const k=0.45+0.3*Math.sin(now*10);sd.emissive.set('#FFFFFF').multiplyScalar(k);tx.forEach(m=>{m.emissiveIntensity=2.4+Math.sin(now*10);m.emissive.set('#FFFFFF')});R.m.scale.set(1.06,1.15,1.06)}else{sd.emissive.copy(R.base).multiplyScalar(0.8+0.35*Math.sin(now*1.6+R.i));tx.forEach(m=>{m.emissiveIntensity=0.35;m.emissive.set('#000000')});R.m.scale.set(1,1,1)}});
 if(on&&WALK.length){if(si<0)step();else{const S=WALK[si];if(from&&hold===0){mt+=dt/MOVE;const k=Math.min(1,mt),to=rp(S.R),p=from.clone().lerp(to,k);const far=from.distanceTo(to)>3;if(far)p.y+=Math.sin(k*Math.PI)*4;pk.position.copy(p);if(k>=1){show(si);hold=1e-6}}else{hold+=dt;pk.scale.setScalar(1+0.12*Math.sin(now*8));if(hold>HOLD)step()}}}
 controls.update();renderer.render(scene,camera)})();
resize();setTimeout(resize,300);// ---------- the journey below the city: every room, in the order the request reaches its building ----------
(function(){const J=document.getElementById('journey');if(!J)return;const W={always:['ALWAYS','#3DDC97'],if:['ONLY IF','#F5B942'],alt:['ALTERNATIVE','#A5B4FC']};
 let n=0;const rooms=ROOMS.reduce((m,R)=>{(m[R.T.b.id]=m[R.T.b.id]||[]).push(R);return m},{});
 const total=ROOMS.length;let html=`<h2>The journey, room by room</h2><p class="lede">All ${total} rooms of this city, top to bottom in the order they run for one request. A building appears again when the request comes back to it; rooms that run only in some cases sit next to the room they belong with. For each room: what it does, why, what goes in, what comes out, a ✓ positive example (the normal case) and a ✗ negative one (what the room catches, or what goes wrong).${DATA.scenario?' <b>The example throughout:</b> '+esc(DATA.scenario):''} Tags: <span class="wt" style="background:#3DDC97">ALWAYS</span> runs on every request, <span class="wt" style="background:#F5B942">ONLY IF</span> runs when its condition holds, <span class="wt" style="background:#A5B4FC">ALTERNATIVE</span> replaces another room.</p>`;
 const RIX={};ROOMS.forEach(R=>{RIX[R.T.b.id+'|'+R.fl.f.id+'|'+R.r.n]=R});const ONPATH=new Set((DATA.walk||[]).map(w=>w.b));const visits={};let prev=null;
 const order=DATA.jroom||ROOMS.map(R=>[R.T.b.id,R.fl.f.id,R.r.n]);
 order.forEach(([id,fid,rn])=>{const r=RIX[id+'|'+fid+'|'+rn];if(!r)return;const T=r.T;
  if(id!==prev){if(prev)html+='</ol>';visits[id]=(visits[id]||0)+1;const again=visits[id]>1;
   html+=`<h3 style="--b:${T.b.col}">${esc(T.b.n)}${again?' <span class="g">(back again)</span>':''}${ONPATH.has(id)?'':' <span class="g">(not on this request\'s path: used by other requests)</span>'} <span class="g">· ${esc(T.b.dom||'')}${!again&&T.b.equip?' · Equipment: '+esc(T.b.equip.split(' | ').join('; ')):''}</span></h3><ol>`;prev=id}
  n++;const x=r.r,f=r.fl.f,k=kindOf(x.w||'always'),tg=W[k];const cond=k==='always'?'':esc((x.w||'').replace(/^(if|alt): /,''));
  html+=`<li data-r="${r.i}"><span class="num">${n}</span><div><span class="t">${esc(x.n)}</span><span class="wt" style="background:${tg[1]}">${tg[0]}</span>${x.s&&x.s!=='on'?` <span class="wt" style="background:#5B6475;color:#fff">${x.s.toUpperCase()}</span>`:''}
   <div class="part">Part of <b>${esc(T.b.n)}</b> › ${esc(f.idx&&f.idx!==f.id?f.idx+' ':'')}${esc(f.n)}</div><div class="fl">source: ${esc(x.src)}${cond?' · when: '+cond:''}</div>
   <div class="kv"><b>What it does</b><span>${esc(x.run)}</span><b>Why</b><span>${esc(x.y||'')}</span><b>In</b><span>${esc(x.i)}</span><b>Out</b><span>${esc(x.out)}</span>${x.ex?`<b class="ok">✓ Positive</b><span class="ex">${esc(x.ex)}</span>`:''}${x.exn?`<b class="no">✗ Negative</b><span class="exn">${esc(x.exn)}</span>`:''}</div></div></li>`});
 if(prev)html+='</ol>';
 html+='<p class="lede" id="swNote" hidden></p><a class="up" href="#" id="backUp">↑ Back to the 3D city</a>';J.innerHTML=html;applySw();
 const top=()=>scrollTo({top:0,behavior:'smooth'});document.getElementById('backUp').onclick=e=>{e.preventDefault();top()};
 const tj=document.getElementById('toJourney');if(tj)tj.onclick=()=>J.scrollIntoView({behavior:'smooth'});
})();
window.__city={B,ROOMS,WALK,openCard,fit,bb,camera,controls};
})();
