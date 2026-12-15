/* ---------------- DAMAR HELPERS ---------------- */
const TRK=[[26.0,40.6],[26.6,41.3],[26.2,41.75],[27.4,42.0],[28.0,41.9],[29.1,41.25],[30.3,41.2],[31.4,41.3],[32.6,41.85],[33.4,42.0],[35.0,42.1],[35.5,41.7],[36.3,41.3],[37.2,41.15],[38.4,40.95],[39.7,41.0],[40.6,41.05],[41.5,41.5],[42.8,41.55],[43.5,41.1],[43.7,40.4],[44.8,39.7],[44.1,39.4],[44.4,38.4],[44.3,37.9],[44.8,37.2],[44.0,37.3],[42.4,37.15],[41.2,37.1],[40.0,36.9],[38.8,36.7],[38.0,36.85],[36.7,36.85],[36.6,36.25],[36.2,35.85],[35.9,36.3],[36.1,36.75],[35.6,36.6],[34.6,36.8],[34.0,36.3],[33.0,36.1],[32.0,36.5],[31.1,36.8],[30.6,36.85],[30.45,36.25],[29.6,36.2],[29.1,36.65],[28.3,36.75],[27.4,36.7],[27.3,37.05],[27.25,37.5],[27.2,37.9],[26.6,38.25],[26.3,38.3],[26.8,38.55],[26.9,38.9],[26.7,39.4],[26.1,39.45],[26.2,40.05],[26.7,40.45],[27.5,40.35],[28.3,40.4],[29.0,40.45],[29.9,40.75],[29.3,40.85],[28.9,41.0],[28.0,40.95],[27.4,40.95],[26.8,40.65],[26.2,40.2]];
const MARM=[[26.7,40.45],[27.5,40.35],[28.3,40.4],[29.0,40.45],[29.9,40.75],[29.3,40.85],[28.9,41.0],[28.0,40.95],[27.4,40.95],[26.8,40.65]];
const PX=lon=>40+(lon-25.6)*50, PY=lat=>900+(39.0-lat)*62;
function poly(pts){return 'M'+pts.map(([a,b])=>PX(a).toFixed(1)+','+PY(b).toFixed(1)).join(' L')+'Z';}
let VTREE=null;
function buildTree(){
  const r=rng(77);const segs=[];
  const mains=[[[-20,-180],[0,-300],[0,-420]],[[-20,-200],[-150,-225],[-205,-60],[-235,80]],[[-20,-200],[150,-225],[205,-60],[235,80]],[[-20,-180],[0,0],[0,120],[-70,320],[-85,520]],[[0,120],[70,320],[85,520]]];
  function branch(x,y,ang,len,depth){if(depth>3||len<14)return;const x2=x+Math.cos(ang)*len,y2=y+Math.sin(ang)*len;segs.push({d:depth,p:[[x,y],[x2,y2]]});const n=depth<2?2:2;for(let i=0;i<n;i++)branch(x2,y2,ang+(r()-0.5)*1.6,len*(0.55+r()*0.2),depth+1);}
  mains.forEach(m=>{segs.push({d:0,p:m});for(let i=0;i<m.length-1;i++){const[a,b]=[m[i],m[i+1]];for(let k=0;k<3;k++){const f=0.2+k*0.3;const x=lerp(a[0],b[0],f),y=lerp(a[1],b[1],f);const base=Math.atan2(b[1]-a[1],b[0]-a[0]);branch(x,y,base+(r()<.5?1:-1)*(0.6+r()*0.6),40+r()*30,1);}}});
  return segs;
}
function xbody(x,y,s,prog,t,o={}){
  if(!VTREE)VTREE=buildTree();
  const sk='#FFE1D6';
  let g=`<g transform="translate(${x},${y}) scale(${s})">`;
  g+=`<g stroke="${sk}" stroke-linecap="round" fill="none" opacity=".85"><path d="M-130,-230 L-205,-60 L-235,80" stroke-width="80"/><path d="M130,-230 L205,-60 L235,80" stroke-width="80"/><path d="M-60,120 L-80,520" stroke-width="105"/><path d="M60,120 L80,520" stroke-width="105"/></g>`;
  g+=`<path d="M-150,-250 Q-150,-290 -100,-290 L100,-290 Q150,-290 150,-250 L120,150 Q0,190 -120,150Z" fill="${sk}" opacity=".85"/><rect x="-30" y="-340" width="60" height="60" fill="${sk}" opacity=".85"/><circle cx="0" cy="-420" r="95" fill="${sk}" opacity=".85"/>`;
  g+=`<g stroke="#fff" stroke-width="6" fill="none" opacity=".7"><circle cx="0" cy="-420" r="95"/></g>`;
  VTREE.forEach((sg,i)=>{const w=[16,8,5,3,2][sg.d];const start=sg.d*0.18,p=clamp((prog-start)/0.28);if(p<=0)return;const L=sg.p.reduce((a,c,j)=>j?a+Math.hypot(c[0]-sg.p[j-1][0],c[1]-sg.p[j-1][1]):0,0);
    const d='M'+sg.p.map(q=>q[0].toFixed(1)+','+q[1].toFixed(1)).join(' L');
    g+=`<path d="${d}" transform="translate(9,4)" stroke="#4F7BE8" stroke-width="${w*0.8}" fill="none" stroke-linecap="round" opacity=".55" stroke-dasharray="${L}" stroke-dashoffset="${L*(1-p)}"/>`;
    g+=`<path d="${d}" stroke="#E8434B" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-dasharray="${L}" stroke-dashoffset="${L*(1-p)}"/>`;});
  const hb=1+0.12*Math.max(0,Math.sin(t*9));
  g+=`<g transform="translate(-20,-185) scale(${0.45*hb})">${heartShape('#E8434B')}</g>`;
  return g+`</g>`;
}
function heartShape(c){return `<path d="M0,70 C-170,-40 -100,-190 0,-95 C100,-190 170,-40 0,70Z" fill="${c}"/>`;}
function cuteHeart(x,y,s,t){const b=1+0.14*Math.pow(Math.max(0,Math.sin(t*8)),3);return `<g transform="translate(${x},${y}) scale(${s*b})"><path d="M0,140 C-340,-80 -200,-380 0,-190 C200,-380 340,-80 0,140Z" fill="#E8434B"/><path d="M-130,-230 Q-200,-180 -190,-90" stroke="#FF8A8A" stroke-width="26" fill="none" stroke-linecap="round"/><circle cx="-60" cy="-80" r="26" fill="#fff"/><circle cx="60" cy="-80" r="26" fill="#fff"/><circle cx="-56" cy="-76" r="13" fill="#222"/><circle cx="64" cy="-76" r="13" fill="#222"/><path d="M-36,-10 Q0,22 36,-10" stroke="#5B1B22" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-110" cy="-20" r="20" fill="#FF8C8C" opacity=".6"/><circle cx="110" cy="-20" r="20" fill="#FF8C8C" opacity=".6"/></g>`;}
function rbc(x,y,s,rot=0){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><ellipse rx="44" ry="40" fill="#D7263D"/><ellipse rx="22" ry="19" fill="#B01E33"/><ellipse cx="-14" cy="-16" rx="10" ry="6" fill="#fff" opacity=".35"/></g>`;}
function phone(x,y,s,inner){const cid=id('ph');DEFS+=`<clipPath id="${cid}"><rect x="-190" y="-380" width="380" height="760" rx="30"/></clipPath>`;return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-215" y="-410" width="430" height="820" rx="56" fill="#1d1f29"/><g clip-path="url(#${cid})">${inner}</g><rect x="-50" y="-398" width="100" height="16" rx="8" fill="#000"/></g>`;}

/* ---------------- SCENES ---------------- */
const SC=[
 {a:0,b:4.1,f:c1},{a:4.1,b:9.4,f:c2},{a:9.4,b:13.4,f:c3},{a:13.4,b:16.9,f:c4},{a:16.9,b:22.0,f:c5},{a:22.0,b:28.2,f:c6},
 {a:28.2,b:34.9,f:c7},{a:34.9,b:39.5,f:c8},{a:39.5,b:43.4,f:c9},{a:43.4,b:47.6,f:c10},{a:47.6,b:99,f:c11}];
function darkBg(t,seed=5){let g=`<rect width="1080" height="1920" fill="#1A1440"/>`;const r=rng(seed);for(let i=0;i<40;i++)g+=`<circle cx="${r()*1080}" cy="${r()*1920}" r="${2+r()*4}" fill="#FF6B8A" opacity="${.12+.12*Math.sin(t*2+i)}"/>`;return g;}
function c1(t){
  let g=darkBg(t)+rays(540,1150,t,'#2A1F5C',1);
  g+=xbody(540,1180,1.0,P(t,0.2,3.2),t);
  let h=label('TÜM DAMARLARINI','blk',270,80,pop(t,.05),-2)+label('UÇ UCA EKLESEK','blk',385,80,pop(t,1.4),1)+label('NE KADAR UZUN?','org',520,98,pop(t,2.4),-1);
  return {g,h};
}
function c2(t){
  let g=`<rect width="1080" height="1920" fill="#C7B4F4"/>`+rays(540,1100,t,'#D6C7FA',1);
  g+=guy({x:540,y:1050,s:.95,legs:true,mouth:'flat',armL:-40,armR:20,eyeDx:.5,eyeDy:-.6});
  const q=pop(t,4.2);
  g+=`<g transform="translate(790,560) scale(${q})"><circle r="90" fill="#fff"/><text y="38" text-anchor="middle" font-size="120" font-weight="900" font-family="Inter" fill="#7B3FE4">?</text></g><circle cx="700" cy="690" r="24" fill="#fff" opacity="${q}"/><circle cx="660" cy="750" r="14" fill="#fff" opacity="${q}"/>`;
  let h=labelAt('1 km?','wht',260,560,72,pop(t,5.8),-6)+labelAt('1.000 km?','wht',300,760,72,pop(t,7.7),4);
  h+=label('🤔 TAHMİN ET','blk',330,70,pop(t,4.25),-2);
  return {g,h};
}
function c3(t){
  let g=`<rect width="1080" height="1920" fill="#E8434B"/>`+rays(540,900,t,'#F2616A',1);
  const n=Math.round(100000*eout(P(t,10.3,11.9)));
  const s=pop(t,9.45);
  const cf=P(t,11.9,13.4);
  if(cf>0){const r=rng(3);for(let i=0;i<40;i++){const x=540+(r()-0.5)*1200*cf,y=880-500*cf+900*cf*cf*r()+r()*200;g+=`<rect x="${x}" y="${y}" width="22" height="12" fill="${['#FFC531','#fff','#4BD37B','#2F7BF0'][i%4]}" transform="rotate(${r()*360+t*300} ${x} ${y})"/>`;}}
  g+=`<g transform="translate(540,880) scale(${s*(1+0.05*Math.sin(t*10)*P(t,11.9,12.2))})"><rect x="-470" y="-170" width="940" height="300" rx="40" fill="#fff"/><text y="40" text-anchor="middle" font-size="190" font-weight="900" font-family="Inter" fill="#14151c">${n.toLocaleString('tr-TR')}</text><text y="110" text-anchor="middle" font-size="56" font-weight="900" font-family="Inter" fill="#E8434B">KİLOMETRE</text></g>`;
  g+=guy({x:540,y:1350,s:.7,legs:true,mouth:'o',armL:150,armR:150,eyeDy:-.6});
  let h=label('😱 YAKLAŞIK','blk',480,70,pop(t,11.2),-3);
  return {g,h};
}
function c4(t){
  let g=space(t,8);
  const R=330,cx=540,cy=1000;
  const rings=[-22,0,22];
  const tot=eio(P(t,13.6,16.0))*2.5;
  const ringPath=(tilt,frac,front)=>{const N=80;let d='';for(let i=0;i<=N;i++){const a=(i/N)*frac*Math.PI*2;const yy=Math.sin(a);if(front!==(yy>=0)){continue;}const px=Math.cos(a)*(R+50),py=yy*(R*0.32);const ca=Math.cos(tilt*Math.PI/180),sa=Math.sin(tilt*Math.PI/180);const X=cx+px*ca-py*sa,Y=cy+px*sa+py*ca;d+=(d&&!d.endsWith('|')?' L':'M')+X.toFixed(1)+','+Y.toFixed(1);}return d;};
  const draw=(front)=>{let s='';rings.forEach((tl,i)=>{const f=clamp(tot-i);if(f<=0)return;const N=120;let pts=[];for(let k=0;k<=N*f;k++){const a=(k/N)*Math.PI*2;const yy=Math.sin(a);const px=Math.cos(a)*(R+50),py=yy*(R*0.32);const ca=Math.cos(tl*Math.PI/180),sa=Math.sin(tl*Math.PI/180);pts.push([cx+px*ca-py*sa,cy+px*sa+py*ca,yy>=0]);}
    let seg=[];const flush=()=>{if(seg.length>1)s+=`<path d="M${seg.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' L')}" stroke="#E8434B" stroke-width="${front?18:12}" fill="none" stroke-linecap="round" opacity="${front?1:.55}"/>`;seg=[];};
    pts.forEach(p=>{if(p[2]===front)seg.push(p);else flush();});flush();});return s;};
  g+=draw(false)+globe(cx,cy,R,t*0.4,{})+draw(true);
  let h=label('× 2,5 TUR 🌍','org',420,90,pop(t,14.7),-2);
  return {g,h};
}
function c5(t){
  let g=`<rect width="1080" height="1920" fill="#2F8FE0"/>`;
  const r=rng(4);for(let i=0;i<40;i++){const x=r()*1080,y=r()*1920;g+=`<path d="M${x},${y} q15,-10 30,0 q15,10 30,0" stroke="#fff" stroke-width="5" fill="none" opacity=".18"/>`;}
  g+=`<path d="${poly(TRK)}" fill="#7DCB5A" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><path d="${poly(MARM)}" fill="#2F8FE0"/>`;
  const ix=PX(29.0),iy=PY(41.02),ax=PX(32.85),ay=PY(39.93);
  const lp=P(t,17.2,17.9);
  g+=`<path d="M${ix},${iy} Q${(ix+ax)/2},${iy-90} ${ax},${ay}" stroke="#E8434B" stroke-width="12" fill="none" stroke-dasharray="20 14" opacity="${lp}"/>`;
  if(t>18.2){const ph=((t-18.2)*1.6)%2;const u=ph<1?ph:2-ph;const bx=lerp(ix,ax,u),by=lerp(iy,ay,u)-90*4*u*(1-u)*0.5;g+=car(bx,by-14,.32,0,'#FFC531');}
  [[ix,iy],[ax,ay]].forEach(([x,y],i)=>{g+=`<circle cx="${x}" cy="${y}" r="16" fill="#fff" stroke="#E8434B" stroke-width="8" opacity="${pop(t,17.05+i*0.8)}"/>`;});
  const cnt=Math.round(111*eout(P(t,18.6,20.6)));
  let h=labelAt('İSTANBUL','wht',ix,iy-90,40,pop(t,17.05))+labelAt('ANKARA','wht',ax+40,ay+80,40,pop(t,17.85));
  h+=label(`🔁 ${cnt} KEZ`,'org',1240,96,pop(t,18.6),-2);
  h+=label('GİDİŞ-DÖNÜŞ','blk',420,62,pop(t,18.3),2);
  return {g,h};
}
function c6(t){
  let g=darkBg(t,12);
  const z=lerp(1,3.4,eio(P(t,24.8,26.3)));
  const fx=-205,fy=-60;
  g+=`<g transform="translate(540,1000) scale(${z}) translate(${-fx*(1-1/z)},${-fy*(1-1/z)}) translate(-540,-1000)">`+xbody(540,1000,0.95,1,t)+`</g>`;
  const cap=P(t,26.1,26.6);
  if(cap>0){const r=rng(9);let s='';for(let i=0;i<28;i++){let x=r()*1080,y=500+r()*900;let d=`M${x},${y}`;for(let k=0;k<5;k++){x+=(r()-0.5)*180;y+=(r()-0.5)*180;d+=` L${x},${y}`;}s+=`<path d="${d}" stroke="#FF6B7D" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="${0.8*cap}"/>`;}g+=s;}
  const q=pop(t,22.15)*(1-P(t,24.5,24.7));
  if(q>0.01)g+=`<text x="540" y="560" text-anchor="middle" font-size="${240*q}" font-weight="900" font-family="Inter" fill="#FFC531">?</text>`;
  let h=label('KILCAL DAMARLAR','org',420,76,pop(t,26.1),-2)+labelAt('uzunluğun büyük kısmı','wht',540,1660,46,pop(t,25.6),2);
  return {g,h};
}
function c7(t){
  let g=`<rect width="1080" height="1920" fill="#FFE8EC"/>`;
  // magnifier frame
  g+=`<circle cx="540" cy="900" r="470" fill="#FFF6F7" stroke="#14151c" stroke-width="26"/><rect x="820" y="1260" width="70" height="300" rx="30" fill="#14151c" transform="rotate(-40 855 1300)"/>`;
  const cid=id('mg');DEFS+=`<clipPath id="${cid}"><circle cx="540" cy="900" r="455"/></clipPath>`;
  g+=`<g clip-path="url(#${cid})">`;
  // hair
  const hp=eout(P(t,28.9,29.5));
  g+=`<g transform="translate(${lerp(-700,0,hp)},0)"><rect x="40" y="560" width="1000" height="240" fill="#6B4226"/>${[...Array(14)].map((_,i)=>`<path d="M${60+i*75},560 q40,120 0,240" stroke="#5A3420" stroke-width="10" fill="none"/>`).join('')}</g>`;
  // capillary
  const cp=eout(P(t,29.9,30.5));
  g+=`<g transform="translate(${lerp(1200,0,cp)},0)"><rect x="40" y="1000" width="1000" height="110" fill="#F7B6BF"/><rect x="40" y="1000" width="1000" height="110" fill="none" stroke="#E8434B" stroke-width="10"/>`;
  if(t>31.7){for(let i=0;i<12;i++){const x=((i*110+(t-31.7)*260)%1240)-80;g+=rbc(x,1055,.95,Math.sin(t*3+i)*10);}}
  g+=`</g></g>`;
  let h=labelAt('SAÇ TELİ ~70 µm','wht',540,500,46,pop(t,29.1),-2)+labelAt('KILCAL DAMAR ~8 µm','red',540,1200,46,pop(t,30.3),2)+label('🔴 TEK SIRA!','org',1660,64,pop(t,33.05),-2);
  return {g,h};
}
function c8(t){
  let g=`<rect width="1080" height="1920" fill="#FFD6DC"/>`+rays(540,900,t,'#FFE3E7',1);
  g+=cuteHeart(540,950,1.25*pop(t,34.95,.4),t);
  // ecg
  let d='M0,1350';for(let x=0;x<=1080;x+=10){const ph=((x/360)-t*1.27)%1;const p=ph<0?ph+1:ph;let y=1350;if(p>0.4&&p<0.45)y-=30;else if(p>0.48&&p<0.52)y-=190*Math.sin((p-0.48)/0.04*Math.PI);else if(p>0.52&&p<0.56)y+=60*Math.sin((p-0.52)/0.04*Math.PI);d+=` L${x},${y}`;}
  g+=`<path d="${d}" stroke="#E8434B" stroke-width="10" fill="none" stroke-linejoin="round"/>`;
  const n=Math.round(100000*eout(P(t,37.3,38.7)));
  let h=label(`❤️ ${n.toLocaleString('tr-TR')} / GÜN`,'red',400,84,pop(t,37.1),-2);
  return {g,h};
}
function c9(t){
  let g=darkBg(t,19);
  g+=xbody(700,1150,.72,1,t);
  // blood drop around loop
  const sp=P(t,39.7,42.4);
  const loop=[[700-20*.72,1150-185*.72],[700,1150-420*.72],[700+150*.72,1150-225*.72],[700+235*.72,1150+80*.72],[700+85*.72,1150+520*.72],[700-85*.72,1150+520*.72],[700-235*.72,1150+80*.72],[700-150*.72,1150-225*.72],[700-20*.72,1150-185*.72]];
  const seg=sp*(loop.length-1);const k=Math.min(loop.length-2,Math.floor(seg));const f=seg-k;const bx=lerp(loop[k][0],loop[k+1][0],f),by=lerp(loop[k][1],loop[k+1][1],f);
  if(sp>0&&sp<1)g+=`<circle cx="${bx}" cy="${by}" r="30" fill="#FF2E4D" stroke="#fff" stroke-width="8"/><circle cx="${bx}" cy="${by}" r="60" fill="#FF2E4D" opacity=".25"/>`;
  // stopwatch
  const sw=pop(t,39.6);
  g+=`<g transform="translate(260,700) scale(${sw})"><rect x="-24" y="-200" width="48" height="50" rx="10" fill="#E8434B"/><circle r="160" fill="#E8434B"/><circle r="132" fill="#fff"/><path d="M0,0 L0,-132 A132,132 0 ${sp>0.5?1:0},1 ${Math.sin(sp*Math.PI*2)*132},${-Math.cos(sp*Math.PI*2)*132}Z" fill="#FFD6DC"/><line x1="0" y1="0" x2="${Math.sin(sp*Math.PI*2)*110}" y2="${-Math.cos(sp*Math.PI*2)*110}" stroke="#E8434B" stroke-width="12" stroke-linecap="round"/><circle r="14" fill="#14151c"/><text y="80" text-anchor="middle" font-size="48" font-weight="900" font-family="Inter" fill="#14151c">${sp>=1?'1:00':'0:'+String(Math.floor(sp*60)).padStart(2,'0')}</text></g>`;
  let h=label('⏱️ ~1 DAKİKA','org',360,90,pop(t,41.6),-2);
  return {g,h};
}
function c10(t){
  let g=`<rect width="1080" height="1920" fill="#C7B4F4"/>`+rays(540,900,t,'#D6C7FA',1);
  let inner=`<rect x="-190" y="-380" width="380" height="760" fill="#1A1440"/>`+`<g transform="scale(.42)">`+xbody(0,120,0.9,1,t)+`</g>`;
  const pb=P(t,43.5,46.2);
  inner+=`<rect x="-170" y="330" width="340" height="12" rx="6" fill="#fff" opacity=".3"/><rect x="-170" y="330" width="${340*pb}" height="12" rx="6" fill="#E8434B"/><circle cx="${-170+340*pb}" cy="336" r="14" fill="#fff"/>`;
  g+=phone(540,900,1.15*pop(t,43.45),inner);
  g+=guy({x:880,y:1370,s:.55,legs:true,mouth:t>46.1?'o':'smile',armL:20,armR:t>46.1?150:20});
  const ck=pop(t,46.1);
  if(ck>0)g+=`<g transform="translate(540,900) scale(${ck})"><circle r="150" fill="#4BD37B"/><path d="M-70,0 L-20,50 L80,-60" stroke="#fff" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`;
  let h=label('✅ 1 TUR TAMAM','blk',300,74,pop(t,46.15),-2);
  return {g,h};
}
function c11(t){
  let g=`<rect width="1080" height="1920" fill="#FFD6DC"/>`+rays(540,1000,t,'#FFE3E7',1);
  g+=cuteHeart(720,1150,.6,t)+guy({x:400,y:1050,s:.85,legs:true,mouth:'smile',armL:20,armR:150});
  let h=label('SIRADAKİ KONU NE OLSUN?','wht',330,58,pop(t,47.7),-2)+label('YORUMLARA YAZ 👇','org',440,80,pop(t,48.2),2);
  return {g,h};
}

/* ---------------- CAPTIONS ---------------- */
let WORDS=[];const HL=new Set(['100 bin','2,5 kez','100','kılcal','saç','tek','dakika','tur','Bin','Bir']);
function setWords(w){const out=[];for(let i=0;i<w.length;i++){const a=w[i][0];
  if(a==='100'&&w[i+1]&&w[i+1][0]==='bin'){out.push(['100 bin',w[i][1],w[i+1][2]]);i++;continue;}
  if(a==='iki'&&w[i+1]&&w[i+1][0]==='buçuk'&&w[i+2]&&w[i+2][0]==='kez'){out.push(['2,5 kez',w[i][1],w[i+2][2]]);i+=2;continue;}
  out.push([a,w[i][1],w[i][2]]);}WORDS=out;}
