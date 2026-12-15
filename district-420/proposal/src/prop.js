/* District 420 — proposal artwork. Flat proofs of what the client receives.
   Needs ../../instagram/src/assets.js loaded first (helpers, palette, wordmark). */
const LK=(x,y,k,fill,o={})=>{const b=BW(x,y,k,fill),d=64*k,cx=x+b.w+22*k;return{w:b.w+22*k+3*d,s:b.s+CIRC(cx,y-118*k,d,N420,o.c||fill,{sw:Math.max(1,d*.065)})}};
const LKW=W=>W/(BU()+22+192);
function ring(cx,cy,r,txt,f,s,fill){const id='rp'+(++uid),L=2*Math.PI*r;return`<path id="${id}" d="M${f1(cx-r)} ${cy}a${f1(r)} ${f1(r)} 0 1 1 ${f1(2*r)} 0a${f1(r)} ${f1(r)} 0 1 1 ${f1(-2*r)} 0" fill="none"/><text class="${f}" font-size="${f1(s)}" fill="${fill}"><textPath href="#${id}" textLength="${f1(L*.985)}" lengthAdjust="spacing">${esc(txt)}</textPath></text>`}
function SEAL(cx,cy,r,bg,fg){return`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${bg}"/><circle cx="${cx}" cy="${cy}" r="${f1(r*.955)}" fill="none" stroke="${fg}" stroke-width="${f1(r*.02)}"/><circle cx="${cx}" cy="${cy}" r="${f1(r*.7)}" fill="none" stroke="${fg}" stroke-width="${f1(r*.02)}"/>`+ring(cx,cy,r*.79,'DISTRICT 420° · PRIVATE SOCIAL CLUB · MEMBERS ONLY · ','G',r*.13,fg)+BW(cx-r*.3,cy+r*.37,r*.6/120,fg,{word:'d'}).s}
SPEC.smokeL=()=>smokeGen(800,1000,4,{bg:[208,208,202],col:[24,24,24],lean:.06,vig:.18,grain:26});
SPEC.smokeD=()=>smokeGen(800,1000,9,{bg:[8,16,14],col:[92,104,99],cx:.5,lean:.05,wd:.8,haze:.05,vig:.5,grain:22});
const WM=(cx,cy,W,fill)=>BF(cx-W/2,cy+W/BU()*75,W,fill).s;
const LKC=(cx,cy,W,fill,o)=>{const k=LKW(W);return LK(cx-W/2,cy+75*k,k,fill,o).s};
const TAG=(x,y,t,ink)=>T(x,y,t,'G',20,ink,{op:.6});

const PA={
cover:[1600,900,()=>SV(1600,900,TOP(1600,C.w,'DISTRICT 420°','PROPUESTA · DICIEMBRE 2026')+T(1524,160,'Identidad de marca e Instagram','G',26,C.w,{a:'end',op:.7})+BF(30,955,1540,C.g).s,C.k)],
logos:[1600,1000,()=>{const tw=528,th=496,g=8;const tile=(c,r,bg,inner,lab,ink)=>{const x=c*(tw+g),y=r*(th+g);return Rc(x,y,tw,th,0,bg)+`<g transform="translate(${x} ${y})">${inner}${TAG(28,th-28,lab,ink)}</g>`};
  return SV(1600,1000,
   tile(0,0,C.k,WM(264,248,420,C.g),'Wordmark',C.w)+
   tile(1,0,C.g,MONO(264,240,250,C.k),'Monograma',C.k)+
   tile(2,0,C.w,CIRC(264-195,248,130,N420,C.g,{sw:6}),'4 2 0',C.k)+
   tile(0,1,C.w,LKC(264,248,440,C.k),'Lockup',C.k)+
   tile(1,1,C.dg,SEAL(264,240,170,C.dg,C.w),'Sello',C.w)+
   tile(2,1,C.k,`<circle cx="264" cy="240" r="170" fill="none" stroke="${C.g}" stroke-width="11"/>`+MONO(264,240,156,C.g),'Foto de perfil',C.w),'#ffffff')}],
versions:[1600,500,()=>{const w=528,g=8,t=(i,bg,ink,lab)=>Rc(i*(w+g),0,w,500,0,bg)+`<g transform="translate(${i*(w+g)} 0)">${WM(264,250,400,ink)}${TAG(28,472,lab,bg===C.w?C.k:C.w)}</g>`;
  return SV(1600,500,t(0,C.w,C.g,'Verde')+t(1,C.w,C.k,'Negro')+t(2,C.g,C.w,'Blanco'),'#ffffff')}],
palette:[1600,700,()=>{const sw=[['Green',C.g,C.w,'#088306','8 · 131 · 6','86 · 21 · 100 · 9','15%'],['Dark Green',C.dg,C.w,'#133F3B','19 · 63 · 59','87 · 47 · 62 · 58','10%'],['Yellowish White',C.w,C.k,'#FCFFF3','252 · 255 · 243','2 · 0 · 7 · 0','25%'],['Black',C.k,C.w,'#121212','18 · 18 · 18','79 · 70 · 61 · 88','50%']];
  let s='';const w=394,g=8;sw.forEach(([n,hx,ink,hex,rgb,cmyk,pc],i)=>{const x=i*(w+g);s+=Rc(x,0,w,700,0,hx,i===2?'stroke="#e3e6d6" stroke-width="2"':'')+T(x+32,72,n,'GS',36,ink)+T(x+32,118,'Uso '+pc,'G',22,ink,{op:.7});
    [['HEX',hex],['RGB',rgb],['CMYK',cmyk]].forEach(([l,v],j)=>s+=T(x+32,580+j*34,l,'G',21,ink,{op:.7})+T(x+w-32,580+j*34,v,'G',21,ink,{a:'end'}))});return SV(1600,700,s,'#ffffff')}],
type:[1600,700,()=>SV(1600,700,
  TAG(56,72,'Inter Tight · titulares y textos',C.k)+T(48,400,'Aa','GB',300,C.k)+T(56,520,'MEMBERS, NOT CUSTOMERS.','GS',44,C.k)+T(56,580,'Private social club in Madrid. Nothing for sale. Only for members.','G',24,C.k,{op:.75})+
  Ln(820,56,820,644,'#d9dccb',2)+TAG(868,72,'Mr Dafoe · la segunda voz, una vez por pieza',C.k)+T(860,380,'district','SC',230,C.g)+T(868,540,'The Ledger · Guest · Slow evenings','SC',58,C.g),C.w)],
idFront:[276,392,()=>{let s=Rc(0,0,276,392,16,'#111')+LK(24,52,LKW(150),C.w).s+Ln(24,74,252,74,'#555')+T(24,124,'M. Ortega.','G',30,C.w)+Ln(24,150,252,150,'#555')+T(24,196,'Member 0187.','G',30,C.w)+Ln(24,222,252,222,'#555')+Ln(132,222,132,372,'#555');
  seed=3;let bx=146;while(bx<252){const bw=1+Math.floor(rnd()*3);s+=Rc(bx,236,bw,40,0,C.w);bx+=bw+1+Math.floor(rnd()*3)}s+=T(146,292,'0187-0420-1620','G',9,C.w);
  for(let i=0;i<13;i++)for(let j=0;j<13;j++)if(rnd()>.5||(i<3&&j<3)||(i>9&&j<3)||(i<3&&j>9))s+=Rc(24+i*6,300+j*6,6,6,0,C.w);return SV(276,392,s)}],
idBack:[276,392,()=>SV(276,392,Rc(0,0,276,392,16,'#111')+MONO(138,160,120,C.g)+T(138,290,'PERSONAL E INTRANSFERIBLE','G',10.5,C.w,{a:'middle'})+T(138,308,'SOLO ADULTOS · 18+','G',10.5,C.w,{a:'middle'})+T(138,360,'@DISTRICT420CLUB','G',10.5,C.w,{a:'middle',op:.6}))],
bizFront:[600,340,()=>{let s=Rc(0,0,600,340,0,'#CFCDC5')+LK(40,132,LKW(500),C.k).s;[['C. DE TRUEBA Y FERNÁNDEZ, 16','28016 MADRID'],['THEDISTRICT420MADRID.COM','@DISTRICT420CLUB'],['PRIVATE SOCIAL CLUB','MEMBERS ONLY']].forEach((c,i)=>c.forEach((t,j)=>s+=T([40,248,430][i],282+j*17,t,'G',11,C.k)));return SV(600,340,s)}],
bizBack:[600,340,()=>SV(600,340,Rc(0,0,600,340,0,'#CFCDC5')+BW(252,230,.8,C.k,{word:'d'}).s+T(40,306,'MADRID','G',12,C.k)+T(560,306,'16:20','G',12,C.k,{a:'end'}))],
deed:[420,600,()=>{const w=420;let s=Rc(0,0,420,600,0,C.w)+Rc(14,14,392,572,2,'none','stroke="#121212" stroke-width="1.2"')+Rc(28,28,364,112,0,C.g);
  s+=T(w/2,62,'MEMBERSHIP DEED','G',14,C.w,{a:'middle'})+T(w/2,118,'PLOT 0187','GB',46,C.w,{a:'middle'})+LK(w/2-150,210,LKW(300),C.k).s;
  [['Member','No. 0187'],['Hours','Daily, 11:00 — 22:00'],['Guests','One per day'],['Dues','Annual, in advance'],['Vote','One at the general meeting'],['Status','Non-transferable']].forEach(([a,b2],i)=>{const yy=262+i*38;s+=T(40,yy,a,'G',15,C.k)+T(w-40,yy,b2,'G',15,C.k,{a:'end'})+Ln(40,yy+13,w-40,yy+13,'#d5d7c8')});
  return SV(420,600,s+T(w/2,520,'Adults only. Nothing leaves the district.','G',14,C.k,{a:'middle'})+T(48,568,'A. Varela','SC',34,C.k)+T(w-40,568,'SECRETARY','G',11,C.k,{a:'end'}))}],
deedBack:[420,600,()=>SV(420,600,Rc(0,0,420,600,0,'#161616')+CIRC(210-165,250,110,N420,C.w,{sw:5})+T(210,470,'This deed admits the holder','G',15,C.w,{a:'middle',op:.7})+T(210,492,'to the district and its rooms.','G',15,C.w,{a:'middle',op:.7})+T(210,560,'2026-0420','G',14,'#7a7a74',{a:'middle'}))],
lease:[300,600,()=>{const w=300;let s=Rc(0,0,300,600,0,C.w)+T(28,70,'DAY LEASE','GB',fs('DAY LEASE','GB',244,46),C.g)+T(28,160,'Guest','SC',96,C.g);
  ['SIGNED IN BY MEMBER 0187','VALID 11:00 → 22:00','DATE ____ / ____ / 2026','ONE DAY, NON-RENEWABLE'].forEach((t,i)=>s+=T(28,214+i*19,t,'G',13,C.k));
  s+=CIRC(28,352,44,N420,C.g,{sw:3});const py=440;for(let i=18;i<w-18;i+=12)s+=Rc(i,py-1,6,2,1,C.k);
  seed=7;let bx=28;while(bx<w-40){const bw=1+Math.floor(rnd()*4);s+=Rc(bx,py+40,bw,70,0,C.k);bx+=bw+1+Math.floor(rnd()*4)}return SV(300,600,s+T(28,py+136,'No. 0187-G','G',13,C.k))}],
flyer:[540,764,()=>{let s=Rc(0,0,540,764,0,C.g)+LK(32,74,LKW(260),C.k).s+HL(32,190,['MEMBERS,','NOT CUSTOMERS.'],'GS',50,C.k,{lh:1.02});
  [['HORARIO','LUNES A DOMINGO','11:00 — 22:00'],['HAPPY HOUR','LUNES A VIERNES','13:00 — 17:00']].forEach(([a,b,c],i)=>{const x=32+i*246;s+=Ln(x,330,x+222,330,C.k,1.5)+T(x,362,a,'GS',18,C.k)+T(x,386,b,'G',12,C.k)+T(x,440,c,'GB',40,C.w,{tl:222})});
  s+=Ln(32,500,508,500,C.k,1.5)+T(32,532,'TRAE UN NUEVO SOCIO','GS',18,C.k)+T(32,606,'10','GB',64,C.w)+T(116,580,'CRÉDITOS POR','G',12,C.k)+T(116,598,'SOCIO REFERIDO','G',12,C.k)+T(278,606,'+25','GB',64,C.w)+T(400,580,'EXTRA SI SON','G',12,C.k)+T(400,598,'5 EN UN MES','G',12,C.k);
  return SV(540,764,s+T(32,728,'@DISTRICT420CLUB','G',12,C.k)+T(508,728,'C. DE TRUEBA Y FERNÁNDEZ, 16 · MADRID','G',12,C.k,{a:'end'}))}],
ledger:[800,1000,()=>{let s=Rc(0,0,800,1000,0,C.w)+T(48,130,'The Ledger','SC',110,C.g)+T(52,172,"MEMBERS' MENU — WINTER 2026",'G',13,C.k)+Ln(48,196,752,196,C.k,1.2);
  [['VELVET ESTATE','Indica · myrcene, earth, cocoa','21%'],['PLOT ZERO','Hybrid · limonene, citrus peel','18%'],['NIGHT LEDGER','Indica · caryophyllene, black pepper','24%'],['DARK GREEN','Sativa · terpinolene, pine','19%'],['SUNDAY 16:20','Hybrid · linalool, lavender','17%'],['DRY SIFT NO. 3','Hash · spice, cedar','32%'],['ICE WATER H-0420','Hash · cream, fuel','41%']].forEach(([n,dd,p],i)=>{const yy=256+i*86;s+=T(48,yy,n,'GS',30,C.k)+T(48,yy+26,dd,'G',14,'#6d6f63')+T(752,yy,p,'GS',30,C.g,{a:'end'})+Ln(48,yy+46,752,yy+46,'#d6d8c9')});
  return SV(800,1000,s+T(48,930,'Start low, go slow. The host will help you choose.','G',14,C.k)+CIRC(680,924,24,N420,C.g,{sw:1.4}))}],
posterSlow:[800,1000,()=>SV(800,1000,HL(32,200,['SLOW BY','DESIGN.'],'GB',fs('SLOW BY','GB',736),C.k,{lh:.84})+LK(280,930,LKW(240),C.k).s,C.g)],
posterRoom:[800,1000,()=>SV(800,1000,IM(100,80,600,400,'smokeL')+HL(400,610,['THE ROOM','{SETS}','THE PACE.'],'GS',78,C.k,{a:'middle'})+CIRC(400-60,890,40,N420,C.k,{sw:2}),'#EBEBE8')],
posterSmoke:[800,1000,()=>SV(800,1000,IM(0,0,800,1000,'smokeD')+HL(400,486,['{SMOKE}','MEETS','SILENCE.'],'GS',92,C.w,{a:'middle'})+CIRC(-50,968,300,N420,C.g,{sw:10}))],
match:[230,320,()=>SV(230,320,Rc(0,0,230,320,0,C.g)+BV(186,300,280,C.w)+CIRC(20,40,26,N420,C.w,{sw:1.3})+T(24,300,'SAFETY MATCHES · HOUSE ONLY','G',8,C.w,{tr:'rotate(-90 24 300)'}))],
stickers:[760,560,()=>{const W8='#FAFAF6';let s=Rc(0,0,760,560,12,'#F1EFE6');
  s+=`<circle cx="160" cy="160" r="118" fill="${W8}"/>`+SEAL(160,160,110,C.g,C.w);
  s+=Rc(312,62,396,150,75,W8)+Rc(320,70,380,134,67,C.k)+CIRC(360,137,100,N420,C.w,{sw:3});
  s+=Rc(32,312,456,136,68,W8)+Rc(40,320,440,120,60,C.g)+WM(260,380,360,C.w);
  s+=Rc(532,262,156,156,34,W8)+Rc(540,270,140,140,28,C.k)+MONO(610,340,100,C.w);
  s+=`<circle cx="610" cy="478" r="52" fill="${W8}"/><circle cx="610" cy="478" r="45" fill="${C.dg}"/>`+T(610,490,'420','GB',30,C.w,{a:'middle'});
  return SV(760,560,s+T(40,528,'DISTRICT 420° · HOUSE SET 01 · KISS CUT','G',12,'#9b998f'))}],
label:[210,220,()=>{const bg=C.g,ink=C.w,title='FLOWER';let s=Rc(0,0,210,220,0,bg)+CIRC(75,36,20,N420,ink,{sw:1.2})+T(105,100,title,'GB',fs(title,'GB',170,64),ink,{a:'middle'})+T(105,122,'VELVET ESTATE','G',13,ink,{a:'middle'});
  ['LOT F-0187','CURED 21 DAYS','NET 3.5 G'].forEach((t,j)=>s+=T(105,148+j*13,t,'G',11,ink,{a:'middle'}));return SV(210,220,s+BF(25,208,160,ink).s)}],
book:[600,800,()=>SV(600,800,T(48,84,'GUEST BOOK','G',18,C.w)+T(552,84,'VOL. 01','G',18,C.w,{a:'end'})+`<g opacity=".92">${MONO(300,330,220,C.w)}</g>`+T(300,590,'Signed by hand','SC',64,C.w,{a:'middle'})+BF(48,752,504,C.w).s,C.dg)]
};
const PNEED={posterRoom:['smokeL'],posterSmoke:['smokeD']};

/* ---------- proposal v2: knolling layouts and marks ---------- */
const SHF=`<defs><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="9"/></filter><filter id="sh2" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="2"/></filter></defs>`;
/* place a PA piece: x,y top-left on the surface, s = surface px per piece px, r = corner radius for the shadow */
function PL(id,x,y,s,r=0,rot=0){const[w,h,fn]=PA[id],W=w*s,H=h*s;
  return`<g transform="translate(${f1(x)} ${f1(y)}) rotate(${rot} ${f1(W/2)} ${f1(H/2)})"><rect x="2" y="10" width="${f1(W)}" height="${f1(H)}" rx="${r*s}" fill="rgba(0,0,0,.28)" filter="url(#sh)"/><rect x="0" y="1.5" width="${f1(W)}" height="${f1(H)}" rx="${r*s}" fill="rgba(0,0,0,.25)" filter="url(#sh2)"/><g transform="scale(${s})">${fn()}</g></g>`}
const NUM=(x,y,n,ink=C.k)=>`<circle cx="${x}" cy="${y}" r="21" fill="none" stroke="${ink}" stroke-width="2"/>`+T(x,y+8,String(n),'G',22,ink,{a:'middle'});
Object.assign(PA,{
  mono:[800,800,()=>SV(800,800,MONO(400,400,600,C.k))],
  monoW:[800,800,()=>SV(800,800,MONO(400,400,600,C.w))],
  /* print pieces at about 3.6 px per mm */
  knollPrint:[2400,1360,()=>{const S='#E4E2D9';let s=SHF+Rc(0,0,2400,1360,0,S);
    const P=[['ledger',90,100,945/1000,0],['flyer',906,100,756/764,0],['deed',1489,100,756/600,0],['lease',2068,100,504/600,0],
             ['idFront',906,940,308/392,16],['idBack',1140,940,308/392,16],['bizFront',1598,940,198/340,0],['bizBack',1970,940,198/340,0]];
    P.forEach(([id,x,y,k,r])=>s+=PL(id,x,y,k,r));
    const L=[[1,'idFront'],[2,'lease'],[3,'deed'],[4,'bizFront'],[5,'flyer'],[6,'ledger']];
    L.forEach(([n,id])=>{const q=P.find(p=>p[0]===id),h=PA[id][1];s+=NUM(q[1]+22,q[2]+h*q[3]+46,n)});
    return SV(2400,1360,s)}],
  knollObj:[2130,1360,()=>{const S='#E4E2D9';let s=SHF+Rc(0,0,2130,1360,0,S);
    const P=[['book',90,100,1100/800,0],['stickers',1010,100,1.3,12],['match',1010,900,250/320,0],['match',1236,900,250/320,0],['label',1500,900,250/220,0],['label',1794,900,250/220,0]];
    P.forEach(([id,x,y,k,r])=>s+=PL(id,x,y,k,r));
    [[1,1010,1150+46],[2,1010+988+40-22,121],[3,1500,1150+46],[4,90,1200+46]].forEach(([n,x,y])=>s+=NUM(x+22,y,n));
    return SV(2130,1360,s)}],
  wall:[2400,1300,()=>{let s=SHF+Rc(0,0,2400,1300,0,'#1B2B28');const w=600,h=750,g=110,x0=(2400-3*w-2*g)/2,y0=230;
    ['posterSlow','posterRoom','posterSmoke'].forEach((id,i)=>s+=PL(id,x0+i*(w+g),y0,w/800));
    s+=Rc(0,1180,2400,120,0,'#152320');return SV(2400,1300,s)}]
});
PNEED.wall=['smokeL','smokeD'];
PA.wordmark=[1600,330,()=>SV(1600,330,WM(800,165,1600,C.g))];
