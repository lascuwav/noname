/* District 420 — Instagram assets.
   Every asset is drawn as SVG at its native pixel size, in the v2 identity:
   block wordmark, circled numerals, Mr Dafoe script, Inter Tight, Green / Dark Green / Yellowish White / Black.
   render.html draws them; shoot.mjs exports them. */
const C={g:'#088306',dg:'#133F3B',w:'#FCFFF3',k:'#121212',lg:'#58B04C'};
const WALL='DISTRICT 420° EXISTS WHERE THE CITY CLOSES ITS DOOR AND THE EVENING BEGINS. IT IS NOT A SHOP AND IT IS NOT A BAR. IT IS A PRIVATE SOCIAL CLUB, HELD IN COMMON BY ITS MEMBERS, WHERE EVERY NAME IS WRITTEN IN THE LEDGER AND EVERY GUEST IS SIGNED IN BY HAND. NOTHING HERE IS DECORATIVE, EVERYTHING IS RITUAL. SLOW EVENINGS, LOW VOICES, LONG CONVERSATIONS. MEMBERS, NOT CUSTOMERS. A DISTRICT, NOT A DISPENSARY. A RITUAL, NOT A HABIT.';
const MATCHWALL='THE MATCH IS BETTER IN COMPANY. FIVE MINUTES FROM THE BERNABÉU, THE DISTRICT KEEPS A BIG SCREEN, LONG TABLES AND LOW VOICES UNTIL THE FINAL WHISTLE. MEMBERS AND THEIR GUESTS, SIGNED IN BY HAND. NO TICKETS, NO QUEUES, NO STREET. ONE ROOM, ONE SCREEN, ONE EVENING. WHOEVER WINS, THE CONVERSATION GOES ON AFTER. MEMBERS, NOT CUSTOMERS. A DISTRICT, NOT A DISPENSARY. NOTHING LEAVES THE DISTRICT.';

/* ---------- type and drawing helpers (from the identity page) ---------- */
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const f1=n=>Math.round(n*10)/10;
const cv=document.createElement('canvas').getContext('2d');
const FF={G:['Inter Tight',500],GS:['Inter Tight',600],GB:['Inter Tight',700],R:['Inter Tight',400],SC:['Mr Dafoe',400]};
const LS={GS:-.025,GB:-.035};
const mt=(t,f,s)=>{const[fa,w]=FF[f];cv.font=w+' '+s+'px "'+fa+'"';return cv.measureText(t)};
const mw=(t,f,s)=>mt(t,f,s).width+(LS[f]||0)*s*[...t].length;
const fs=(t,f,W,max=999)=>Math.min(max,W/mw(t,f,100)*100);
let uid=0,CAP=.727;
function T(x,y,t,f,s,fill,o={}){return`<text x="${f1(x)}" y="${f1(y)}" class="${f}" font-size="${f1(s)}" fill="${fill}"`+(o.a?` text-anchor="${o.a}"`:'')+(o.tl?` textLength="${f1(o.tl)}" lengthAdjust="${o.sp?'spacing':'spacingAndGlyphs'}"`:'')+(o.op?` opacity="${o.op}"`:'')+(o.tr?` transform="${o.tr}"`:'')+(o.st?` style="${o.st}"`:'')+`>${esc(t)}</text>`}
function wrap(t,f,s,w){const out=[];for(const para of t.split('\n')){let line='';for(const wd of para.split(' ')){const tr=line?line+' '+wd:wd;if(line&&mw(tr,f,s)>w){out.push([line,1]);line=wd}else line=tr}out.push([line,0])}return out}
function P(x,y,w,t,f,s,lh,fill,o={}){const A=wrap(t,f,s,w),L=A.slice(0,o.max||999),cut=A.length>L.length;return{h:L.length*lh,n:L.length,s:L.map(([l,j],i)=>T(o.a==='end'?x+w:o.a==='middle'?x+w/2:x,y+i*lh,l,f,s,fill,{a:o.a,op:o.op,tl:o.j&&(j||cut&&i===L.length-1)?w:0,sp:1})).join('')}}
const HL=(x,y,lines,f,s,fill,o={})=>lines.map((l,i)=>T(x,y+i*s*(o.lh||.86),l,f,s,fill,o)).join('');
const Ln=(x1,y1,x2,y2,c,sw=1)=>`<line x1="${f1(x1)}" y1="${f1(y1)}" x2="${f1(x2)}" y2="${f1(y2)}" stroke="${c}" stroke-width="${sw}" stroke-linecap="round"/>`;
const Rc=(x,y,w,h,r,fill,ex='')=>`<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" rx="${r}" fill="${fill}" ${ex}/>`;
const rot=(a,x,y,s)=>`<g transform="rotate(${a} ${f1(x)} ${f1(y)})">${s}</g>`;

/* the block wordmark: rounded rectangles, counters as slits and a keyhole */
const GL={d:{w:120,r:[[0,0,120,100],[68,0,120,150]],c:[['k',40,58]]},i:{w:46,r:[[0,0,46,100],[0,114,46,150,14]]},s:{w:112,r:[[0,0,112,100]],c:[['s',38,58,126,70],['s',-14,30,74,42]]},t:{w:100,r:[[16,0,72,136],[0,70,100,102,12]]},r:{w:104,r:[[0,0,52,100],[0,52,104,100]]},c:{w:110,r:[[0,0,110,100]],c:[['s',46,43,124,57]]}};
const GAP=10,RAD=20;
const BU=(wd='district')=>[...wd].reduce((a,ch,i)=>a+GL[ch].w+(i?GAP:0),0);
function BW(x,y,k,fill,o={}){const wd=o.word||'district',id='bm'+(++uid);let rs='',cs='',ox=0;
  for(const ch of wd){const g=GL[ch];
    for(const r of g.r){const[u0,v0,u1,v1,rd=RAD]=r,R=Math.min(rd,(u1-u0)/2,(v1-v0)/2)*k;rs+=`<rect x="${f1(x+(ox+u0)*k)}" y="${f1(y-v1*k)}" width="${f1((u1-u0)*k)}" height="${f1((v1-v0)*k)}" rx="${f1(R)}"/>`}
    for(const c of g.c||[]){if(c[0]==='s'){const[,u0,v0,u1,v1]=c;cs+=`<rect x="${f1(x+(ox+u0)*k)}" y="${f1(y-v1*k)}" width="${f1((u1-u0)*k)}" height="${f1((v1-v0)*k)}" rx="${f1((v1-v0)/2*k)}"/>`}
      else{const[,cu,cw]=c,cx=x+(ox+cu)*k,cy=y-cw*k,r=10*k,h=8.66*k;cs+=`<path d="M${f1(cx-5*k)} ${f1(cy+h)}V${f1(cy+26*k)}H${f1(cx+5*k)}V${f1(cy+h)}A${f1(r)} ${f1(r)} 0 1 0 ${f1(cx-5*k)} ${f1(cy+h)}Z"/>`}}
    ox+=g.w+GAP}
  const W=(ox-GAP)*k,m=`<mask id="${id}" maskUnits="userSpaceOnUse" x="${f1(x-40)}" y="${f1(y-170*k)}" width="${f1(W+80)}" height="${f1(200*k)}"><rect x="${f1(x-40)}" y="${f1(y-170*k)}" width="${f1(W+80)}" height="${f1(200*k)}" fill="#fff"/><g fill="#000">${cs}</g></mask>`;
  return{w:W,s:m+`<g mask="url(#${id})" fill="${fill}">${rs}</g>`}}
const BF=(x,y,W,fill,o={})=>BW(x,y,W/BU(o.word),fill,o);
const BV=(x,y,W,fill)=>rot(-90,x,y,BF(x,y,W,fill).s);
function CIRC(x,cy,d,ch,col,o={}){const sw=o.sw||d*.06,s=d*(o.fs||.56);return ch.map((c,i)=>{const cx=x+d/2+i*d;return`<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(d/2-sw/2)}" fill="none" stroke="${col}" stroke-width="${f1(sw)}"/>`+T(cx,cy+CAP*s/2,c,'G',s,col,{a:'middle'})}).join('')}
const N420=['4','2','0'];
/* the d monogram, centred on cx,cy at height h */
const MONO=(cx,cy,h,fill)=>{const k=h/150;return BW(cx-60*k,cy+75*k,k,fill,{word:'d'}).s};

/* ---------- generated photographs (placeholders for a real shoot of the room) ---------- */
function mk(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]}
let seed=1;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
function noise(sd){const p=new Uint8Array(512),q=[...Array(256).keys()];let s=sd*9973%2147483647||7;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=255;i>0;i--){const j=Math.floor(r()*(i+1));[q[i],q[j]]=[q[j],q[i]]}for(let i=0;i<512;i++)p[i]=q[i&255];
  const g=(h,x,y)=>{switch(h&7){case 0:return x+y;case 1:return -x+y;case 2:return x-y;case 3:return -x-y;case 4:return x;case 5:return -x;case 6:return y;default:return -y}};const fd=t=>t*t*t*(t*(t*6-15)+10);
  return(x,y)=>{const xf=Math.floor(x),yf=Math.floor(y),X=xf&255,Y=yf&255;x-=xf;y-=yf;const u=fd(x),v=fd(y),a=p[X]+Y,b=p[X+1]+Y,l=(m,n,t)=>m+t*(n-m);return l(l(g(p[a],x,y),g(p[b],x-1,y),u),l(g(p[a+1],x,y-1),g(p[b+1],x-1,y-1),u),v)}}
function finish(c,W,H,o){const[C2,X]=mk(W,H);X.imageSmoothingQuality='high';X.drawImage(c,0,0,W,H);
  const vg=X.createRadialGradient(W/2,H*.48,Math.min(W,H)*.25,W/2,H/2,Math.max(W,H)*.75);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,`rgba(0,0,0,${o.vig??.45})`);X.fillStyle=vg;X.fillRect(0,0,W,H);
  const im=X.getImageData(0,0,W,H),d=im.data,gs=o.grain??20;for(let i=0;i<d.length;i+=4){const n=(Math.random()-.5)*gs;d[i]+=n;d[i+1]+=n;d[i+2]+=n}X.putImageData(im,0,0);
  return new Promise(res=>C2.toBlob(bl=>res(URL.createObjectURL(bl)),'image/jpeg',.9))}
async function smokeGen(W,H,sd,o){const w=W>>1,h=H>>1,[c,x]=mk(w,h),im=x.createImageData(w,h),d=im.data,n=noise(sd),bg=o.bg,col=o.col,asp=w/h;
  const fb=(a,b,oc)=>{let s=0,amp=.5,f=1;for(let i=0;i<oc;i++){s+=amp*n(a*f,b*f);f*=2.03;amp*=.5}return s};
  for(let j=0;j<h;j++){const v=j/h,t=1-v;for(let i=0;i<w;i++){const u=i/w;
    const qx=fb(u*2*asp+sd,v*2,3),qy=fb(u*2*asp+5.2,v*2+1.3+sd,3);
    const cx=(o.cx??.5)+(o.lean||0)*t+.12*Math.sin(t*4+sd)*t;
    const wd=(o.wd||1)*(.045+.34*t**1.2),dd=(u-cx+qx*.45*t)/wd,base=Math.exp(-dd*dd);
    const r=1-Math.abs(fb(u*3.4*asp+qx*2.2,v*3.4+qy*2.2-sd,5));
    let a=base*(r**5)*2.2*(1-.45*t)*Math.min(1,t/.05)+base*.1*(1-t)+(o.haze||0)*(fb(u*1.2+9,v*1.2,2)+.5);
    a=Math.max(0,Math.min(1,a));const p=(j*w+i)*4;for(let k=0;k<3;k++)d[p+k]=bg[k]+(col[k]-bg[k])*a;d[p+3]=255}}
  x.putImageData(im,0,0);return finish(c,W,H,o)}
async function loungeGen(W,H,sd,o){const w=Math.round(W/6),h=Math.round(H/6),[c,x]=mk(w,h);seed=sd;
  let g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,o.top);g.addColorStop(.62,o.mid);g.addColorStop(1,o.bot);x.fillStyle=g;x.fillRect(0,0,w,h);
  for(let i=0;i<(o.lamps||8);i++){const lx=rnd()*w,ly=rnd()*h*.6,lr=(.05+rnd()*.14)*w,rg=x.createRadialGradient(lx,ly,0,lx,ly,lr);rg.addColorStop(0,o.lamp+'dd');rg.addColorStop(1,o.lamp+'00');x.fillStyle=rg;x.fillRect(0,0,w,h)}
  for(let i=0;i<7;i++){x.fillStyle=`rgba(0,0,0,${.18+rnd()*.35})`;x.fillRect(rnd()*w,0,(.015+rnd()*.06)*w,h)}
  x.fillStyle='rgba(0,0,0,.35)';x.fillRect(0,h*.78,w,h*.22);
  for(const p of o.people||[]){const px=p[0]*w,py=p[1]*h,sc=p[2]*Math.min(w,h)*1.25;x.fillStyle=p[3];x.beginPath();x.ellipse(px,py+sc*.62,sc*.34,sc*.52,0,0,7);x.fill();x.beginPath();x.ellipse(px+sc*.3,py+sc*.55,sc*.1,sc*.4,-.5,0,7);x.fill();
    x.fillStyle='#120c08';x.beginPath();x.arc(px,py+sc*.02,sc*.17,0,7);x.fill();x.fillRect(px-sc*.22,py+sc*1.05,sc*.16,sc*.9);x.fillRect(px+sc*.06,py+sc*1.05,sc*.16,sc*.9)}
  const[m,mx]=mk(w,h),N=16,dx=(o.mb??.09)*w;for(let i=0;i<N;i++){mx.globalAlpha=1/(i+1);mx.drawImage(c,-dx/2+dx*i/(N-1),0)}
  return finish(m,W,H,o)}
const SPEC={
  lounge:()=>loungeGen(1080,1350,3,{top:'#1a130e',mid:'#3a2a1c',bot:'#140e0a',lamp:'#ffb469',people:[[.24,.36,.36,'#1c1510'],[.52,.32,.4,'#0f5a24'],[.78,.38,.34,'#2a1d14']],vig:.5}),
  lounge2:()=>loungeGen(1080,1350,11,{top:'#0d1513',mid:'#23302a',bot:'#0b100e',lamp:'#ffd59a',lamps:6,people:[[.34,.38,.38,'#0c4f22'],[.6,.44,.3,'#17120e'],[.84,.32,.4,'#1d1914']],mb:.12,vig:.55}),
  loungeS:()=>loungeGen(1080,1920,5,{top:'#18120d',mid:'#3d2c1d',bot:'#100b08',lamp:'#ffbd75',people:[[.42,.4,.34,'#0f5a24'],[.74,.46,.28,'#21180f']],mb:.12,vig:.5}),
  loungeS2:()=>loungeGen(1080,1920,17,{top:'#0d1513',mid:'#26332c',bot:'#0b100e',lamp:'#ffd59a',lamps:7,people:[[.3,.42,.3,'#17120e'],[.62,.38,.36,'#0c4f22']],mb:.1,vig:.55}),
  smoke:()=>smokeGen(1080,1350,7,{bg:[7,18,16],col:[96,112,106],cx:.52,lean:-.06,wd:.8,haze:.05,vig:.5,grain:22})};
const PH={};
const IM=(x,y,w,h,key)=>PH[key]?`<image href="${PH[key]}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice"/>`:Rc(x,y,w,h,0,'#222');

/* ---------- the post template ----------
   1080 × 1350. The profile grid shows posts at 3:4, cutting about 34 px from each side,
   so nothing sits within M of the sides. Small labels sit in the corners. */
const M=76,LB=26;
const SV=(W,H,inner,bg)=>`<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" xmlns="http://www.w3.org/2000/svg">${bg?Rc(0,0,W,H,0,bg):''}${inner}</svg>`;
const TOP=(W,ink,l,r,y=96)=>(l?T(M,y,l,'G',LB,ink):'')+(r?T(W-M,y,r,'G',LB,ink,{a:'end'}):'');
const BOT=(W,H,ink,l,r,y)=>(l?T(M,y??H-74,l,'G',LB,ink):'')+(r?T(W-M,y??H-74,r,'G',LB,ink,{a:'end'}):'');
const DASH=(cx,y,col)=>Rc(cx-36,y-3,72,6,3,col);

const ART={
/* --- pinned triptych: the front door --- */
pinL(){const W=1080,H=1350;return SV(W,H,TOP(W,C.w,'DISTRICT 420°','')+HL(540,640,['A DISTRICT,','NOT A DISPENSARY.'],'GS',50,C.w,{a:'middle',lh:1.16})+DASH(540,760,C.g)+BOT(W,H,C.w,'MADRID','',H-74),C.k)},
pinC(){const W=1080,H=1350;let s=T(540,330,'WELCOME TO','G',28,C.w,{a:'middle',op:.7,st:'letter-spacing:.34em'});
  s+=`<circle cx="540" cy="620" r="196" fill="none" stroke="${C.g}" stroke-width="10"/>`+MONO(540,620,250,C.g);
  s+=T(540,935,'DISTRICT 420°','GS',68,C.w,{a:'middle'})+T(540,990,'PRIVATE SOCIAL CLUB · MADRID','G',26,C.w,{a:'middle',op:.6,st:'letter-spacing:.2em'});
  return SV(W,H,s,C.k)},
pinR(){const W=1080,H=1350;return SV(W,H,TOP(W,C.w,'','MEMBERS ONLY')+HL(540,640,['NOTHING FOR SALE.','ONLY FOR MEMBERS.'],'GS',50,C.w,{a:'middle',lh:1.16})+DASH(540,760,C.g)+BOT(W,H,C.w,'','18+',H-74),C.k)},

/* --- the nine posts, redrawn from the current grid --- */
matchday(){const W=1080,H=1350,z=fs('MATCH','GB',W-2*M+10);let s=TOP(W,C.k,'DISTRICT 420°','MATCHDAY');
  s+=HL(M,250,['REAL MADRID — VALENCIA','ON THE BIG SCREEN, FIVE MINUTES','FROM THE BERNABÉU.'],'GS',38,C.k,{lh:1.2});
  s+=HL(M,450,['MEMBERS + ONE GUEST','SIGNED IN AT THE DOOR'],'G',LB,C.k,{lh:1.35});
  s+=CIRC(W-M-3*64,470,64,N420,C.k,{sw:3});
  return SV(W,H,s+HL(M-8,H-z*.86+z*.12,['MATCH','DAY.'],'GB',z,C.k,{lh:.86}),C.g)},
halloween(){const W=1080,H=1350;let s=IM(0,0,W,H,'smoke')+TOP(W,C.w,'DISTRICT 420°','HALLOWEEN · 31.10');
  s+=HL(540,430,['{SMOKE}','AND','MIRRORS.'],'GS',128,C.w,{a:'middle',lh:.92});
  s+=T(540,800,'DM FOR THE LIST · MEMBERS + ONE GUEST','G',LB,C.w,{a:'middle'});
  return SV(W,H,s+CIRC(-60,1290,300,['3','1','1','0'],C.g,{sw:10}))},
clasico(){const W=1080,H=1350,z=fs('Clásico','SC',1240);let s=TOP(W,C.w,'DISTRICT 420°','EL CLÁSICO');
  s+=T(530,760,'Clásico','SC',z,C.g,{a:'middle',tr:'rotate(-7 540 700)'});
  s+=HL(M,1110,['BARCELONA — REAL MADRID','25.10.2026'],'GS',38,C.w,{lh:1.2});
  s+=BOT(W,H,C.w,'ON THE BIG SCREEN','MEMBERS ONLY');return SV(W,H,s,C.k)},
final(){const W=1080,H=1350,z=fs('FINAL.','GB',W-2*M+30);let s=TOP(W,C.w,'DISTRICT 420°','LA FINAL · 2026');
  s+=P(M,170,W-2*M,MATCHWALL,'G',22.5,26,C.w,{j:1,op:.85}).s;
  s+=HL(M,640,['ARGENTINA — ESPAÑA','DOMINGO 19.07.2026'],'GS',38,C.g,{lh:1.2});
  return SV(W,H,s+T(M-10,H+z*.06,'FINAL.','GB',z,C.g),C.k)},
marcha(){const W=1080,H=1350;let s=TOP(W,C.k,'DISTRICT 420°','9 DE MAYO 2026');
  s+=T(M,300,'Marcha de la','SC',112,C.k)+T(M,450,'Marihuana','SC',fs('Marihuana','SC',W-2*M,190),C.k);
  [['TARTAS',0],['PASTELES',90],['GANCHITOS',180],['MÚSICA',90],['¡VEN Y DISFRUTA!',0]].forEach(([t,x],i)=>s+=T(M+x,620+i*92,t,'GB',78,i===4?C.w:C.lg));
  s+=HL(M,1170,['DESPUÉS DE LA MARCHA, NOS ENCONTRAMOS EN DISTRICT 420.','C. DE TRUEBA Y FERNÁNDEZ, 16 · CHAMARTÍN · 28016 MADRID'],'G',LB,C.k,{lh:1.5});
  return SV(W,H,s+BOT(W,H,C.k,'SOLO SOCIOS','18+'),C.g)},
magneto(){const W=1080,H=1350,z=fs('MAGNETO','GB',W-2*M+20);let s=IM(0,0,W,H,'lounge2')+Rc(0,0,W,H,0,'#000','opacity=".3"')+TOP(W,C.w,'DISTRICT 420°','EXCLUSIVO PARA SOCIOS');
  s+=HL(M,250,['SÁBADO 16 MAYO · 20H','LIVE IN THE ROOM'],'GS',44,C.w,{lh:1.18});
  s+=HL(M,390,['C. DE TRUEBA Y FERNÁNDEZ, 16','CHAMARTÍN · 28016 MADRID'],'G',LB,C.w,{lh:1.4});
  return SV(W,H,s+HL(M-8,H-z*.86-z*.08,['KING','MAGNETO'],'GB',z,C.w,{lh:.86}))},
day420(){const W=1080,H=1350;let s=TOP(W,C.k,'DISTRICT 420°','20.04');
  s+=HL(540,330,['{HAPPY}','420 DAY.'],'GS',132,C.k,{a:'middle',lh:.92});
  s+=T(540,560,'THE ROOM AT 16:20 · MEMBERS + ONE GUEST','G',LB,C.k,{a:'middle'});
  return SV(W,H,s+CIRC(-30,1290,380,N420,C.k,{sw:13}),C.g)},
room(){const W=1080,H=1350;let s=IM(0,0,W,H,'lounge')+TOP(W,C.w,'DISTRICT 420°','THE ROOM');
  s+=BF(M,760,W-2*M,C.g).s+T(M,830,'16:20:00','G',30,C.w)+T(W-M,830,'MEMBERS - ONLY','G',30,C.w,{a:'end'});
  return SV(W,H,s+P(M,1140,W-2*M,WALL,'G',13.5,16,C.w,{j:1,op:.75}).s)},
bernabeu(){const W=1080,H=1350;let s=TOP(W,C.w,'DISTRICT 420°','');
  s+=P(M,250,600,'FIVE MINUTES FROM THE {BERNABÉU}. FIVE STEPS FROM THE STREET. ONE DOOR, ONE LIST OF NAMES.','GS',48,56,C.w).s;
  s+=CIRC(M,1020,72,N420,C.g,{sw:3});
  s+=HL(M,1180,['C. DE TRUEBA Y FERNÁNDEZ, 16','CHAMARTÍN · 28016 MADRID'],'G',LB,C.w,{lh:1.4});
  s+=BOT(W,H,C.w,'MEMBERS ONLY','');
  return SV(W,H,s+BV(1095,H-40,H-120,C.g),C.k)},

/* --- stories, 1080 × 1920; top 250 and bottom 340 kept clear of Instagram's own UI --- */
sHours(){const W=1080,H=1920,z=fs('22:00','GB',W-2*M);let s=TOP(W,C.w,'DISTRICT 420°','HORARIO',300);
  s+=T(M,520,'LUNES A DOMINGO','GS',40,C.g)+HL(M-8,520+z*.86,['11:00','22:00'],'GB',z,C.w,{lh:.92});
  const b=520+z*.86+z*.92+60;s+=Ln(M,b,W-M,b,C.w,2)+T(M,b+90,'HAPPY HOUR','GS',40,C.g)+T(M,b+150,'LUNES A VIERNES · 13:00 — 17:00','G',34,C.w);
  return SV(W,H,s+CIRC(M,1530,84,N420,C.g,{sw:3.5}),C.k)},
sMatch(){const W=1080,H=1920,z=fs('Clásico','SC',1560);let s=TOP(W,C.k,'DISTRICT 420°','',300);
  s+=HL(M,450,['TONIGHT,','EL CLÁSICO','BARCELONA —','REAL MADRID'],'GS',52,C.k,{lh:1.15});
  s+=HL(M,780,['25.10.2026','ON THE BIG SCREEN','MEMBERS + ONE GUEST'],'G',32,C.k,{lh:1.4});
  return SV(W,H,s+T(1020,1660,'Clásico','SC',z,C.k,{tr:'rotate(-90 1020 1660)'}),C.g)},
sEvent(){const W=1080,H=1920,z=fs('MAGNETO','GB',W-2*M+20);let s=IM(0,0,W,H,'loungeS2')+Rc(0,0,W,H,0,'#000','opacity=".3"')+TOP(W,C.w,'DISTRICT 420°','EXCLUSIVO PARA SOCIOS',300);
  s+=HL(M,500,['SÁBADO','16 MAYO · 20H'],'GS',72,C.g,{lh:1.05});
  s+=HL(M-8,1180,['KING','MAGNETO'],'GB',z,C.w,{lh:.86});
  return SV(W,H,s+HL(M,1520,['C. DE TRUEBA Y FERNÁNDEZ, 16','CHAMARTÍN · 28016 MADRID'],'G',30,C.w,{lh:1.4}))},
sRoom(){const W=1080,H=1920;let s=IM(0,0,W,H,'loungeS')+TOP(W,C.w,'DISTRICT 420°','THE ROOM',300);
  s+=BF(M,1060,W-2*M,C.g).s+T(M,1140,'16:20:00','G',36,C.w)+T(W-M,1140,'MEMBERS - ONLY','G',36,C.w,{a:'end'});
  return SV(W,H,s+P(M,1300,W-2*M,WALL,'G',15,17.6,C.w,{j:1,op:.75}).s)},
sMembers(){const W=1080,H=1920;let s=TOP(W,C.k,'DISTRICT 420°','SOCIOS',300);
  s+=HL(M,480,['CÓMO SER','{SOCIO}.'],'GS',110,C.k,{lh:.92});
  s+=P(M,700,W-2*M,'Solo por invitación. Cada socio entra de la mano de otro socio, y cada invitado firma en la puerta. Pregunta a quien te trajo.','G',38,50,C.k).s;
  s+=Ln(M,1010,W-M,1010,C.k,2)+T(M,1090,'TRAE UN NUEVO SOCIO','GS',40,C.w);
  [['1 SOCIO','10','CRÉDITOS'],['5 SOCIOS EN UN MES','+25','CRÉDITOS EXTRA']].forEach(([a,b,c],i)=>{const x=M+i*470;s+=T(x,1170,a,'G',28,C.k)+T(x-6,1350,b,'GB',190,C.k)+T(x,1410,c,'G',28,C.k)});
  return SV(W,H,s+CIRC(M,1530,72,N420,C.k,{sw:3}),C.g)},

/* --- profile picture and highlight covers, 1080 × 1080, read inside a circle --- */
avatar(){return SV(1080,1080,`<circle cx="540" cy="540" r="392" fill="none" stroke="${C.g}" stroke-width="26"/>`+MONO(540,540,360,C.g),C.k)},
hl(icon){return SV(1080,1080,`<g transform="translate(540 540) scale(4.6) translate(-50 -50)" fill="none" stroke="${C.g}" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round">${icon}</g>`,C.k)}
};
const ICON={
hours:'<circle cx="50" cy="50" r="38"/><path d="M50 50V26M50 50L66 60"/>',
events:'<path d="M12 30H88V43A7 7 0 0 0 88 57V70H12V57A7 7 0 0 0 12 43Z"/><path d="M64 34V66" stroke-dasharray="4 5"/>',
matchday:'<rect x="10" y="24" width="80" height="52" rx="3"/><path d="M50 24V76"/><circle cx="50" cy="50" r="10"/><path d="M10 38H22V62H10M90 38H78V62H90"/>',
members:'<circle cx="32" cy="38" r="16"/><path d="M43 49L82 88M66 72L74 64M76 82L84 74"/>'};
ART.hlRoom=()=>SV(1080,1080,MONO(540,540,440,C.g),C.k);

/* captions are shown in the presentation, written to be pasted */
const ASSETS=[
 {id:'01-pin-left',k:'post',d:ART.pinL,cap:'A district, not a dispensary.'},
 {id:'02-pin-welcome',k:'post',d:ART.pinC,cap:'Welcome to District 420°. Private social club in Madrid, for members and their guests.'},
 {id:'03-pin-right',k:'post',d:ART.pinR,cap:'Nothing for sale. Only for members. 18+.'},
 {id:'04-matchday',k:'post',d:ART.matchday,need:[],cap:'Matchday. Real Madrid — Valencia on the big screen, five minutes from the Bernabéu. Members + one guest.'},
 {id:'05-halloween',k:'post',d:ART.halloween,need:['smoke'],cap:'31.10 · Smoke and mirrors. DM for the list.'},
 {id:'06-clasico',k:'post',d:ART.clasico,cap:'El Clásico. Barcelona — Real Madrid, 25.10.2026, on the big screen.'},
 {id:'07-final',k:'post',d:ART.final,cap:'La final. Argentina — España, domingo 19.07.2026. The match is better in company.'},
 {id:'08-marcha',k:'post',d:ART.marcha,cap:'9 de mayo · Después de la Marcha, nos encontramos en District 420. Tartas, pasteles, ganchitos y música. ¡Ven y disfruta!'},
 {id:'09-king-magneto',k:'post',d:ART.magneto,need:['lounge2'],cap:'Exclusivo para socios. King Magneto, live in the room. Sábado 16 de mayo, 20h.'},
 {id:'10-the-room',k:'post',d:ART.room,need:['lounge'],cap:'The room. 16:20:00.'},
 {id:'11-bernabeu',k:'post',d:ART.bernabeu,cap:'Five minutes from the Bernabéu. Five steps from the street. One door.'},
 {id:'12-420-day',k:'post',d:ART.day420,cap:'Happy 420 day. The room at 16:20.'},
 {id:'s1-hours',k:'story',d:ART.sHours},
 {id:'s2-events',k:'story',d:ART.sEvent,need:['loungeS2']},
 {id:'s3-matchday',k:'story',d:ART.sMatch},
 {id:'s4-the-room',k:'story',d:ART.sRoom,need:['loungeS']},
 {id:'s5-members',k:'story',d:ART.sMembers},
 {id:'avatar',k:'sq',d:ART.avatar},
 {id:'hl-hours',k:'sq',d:()=>ART.hl(ICON.hours)},
 {id:'hl-events',k:'sq',d:()=>ART.hl(ICON.events)},
 {id:'hl-matchday',k:'sq',d:()=>ART.hl(ICON.matchday)},
 {id:'hl-the-room',k:'sq',d:ART.hlRoom},
 {id:'hl-members',k:'sq',d:()=>ART.hl(ICON.members)}];
const SIZE={post:[1080,1350],story:[1080,1920],sq:[1080,1080]};
