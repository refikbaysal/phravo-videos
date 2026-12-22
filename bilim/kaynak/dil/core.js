/* =========================== CORE v2 =========================== */
const W=1080,H=1920;
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const lerp=(a,b,p)=>a+(b-a)*p;
const P=(t,a,b)=>clamp((t-a)/(b-a));
const eio=p=>p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
const eout=p=>1-Math.pow(1-p,3);
const ein=p=>p*p*p;
const back=p=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(p-1,3)+c1*Math.pow(p-1,2);};
const pop=(t,t0,d=.4)=>t<t0?0:back(clamp((t-t0)/d));
const hxn=n=>Math.round(clamp(n,0,255)).toString(16).padStart(2,'0');
function hexv(c){c=c.replace('#','');if(c.length===3)c=c.split('').map(x=>x+x).join('');return [0,2,4].map(i=>parseInt(c.substr(i,2),16));}
function mix(a,b,p){const A=hexv(a),B=hexv(b);return '#'+A.map((v,i)=>hxn(lerp(v,B[i],clamp(p)))).join('');}
const lighten=(c,k)=>mix(c,'#ffffff',k), darken=(c,k)=>mix(c,'#000000',k);
function rng(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;}}
let NOW=0,uid=0,DEFS='',CAM={z:1,x:0,y:0};
const id=p=>p+(uid++);

const STATIC=`
<radialGradient id="skinG" cx=".36" cy=".28" r=".9"><stop offset="0" stop-color="#FFE4CC"/><stop offset=".55" stop-color="#F6C7A1"/><stop offset="1" stop-color="#E2A078"/></radialGradient>
<radialGradient id="faceShade" cx=".5" cy=".5" r=".5"><stop offset=".72" stop-color="#B2603A" stop-opacity="0"/><stop offset="1" stop-color="#B2603A" stop-opacity=".32"/></radialGradient>
<radialGradient id="blushG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF7C86" stop-opacity=".6"/><stop offset="1" stop-color="#FF7C86" stop-opacity="0"/></radialGradient>
<linearGradient id="hairG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7C4E34"/><stop offset="1" stop-color="#47291A"/></linearGradient>
<radialGradient id="shadowG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".38"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="vigG" cx=".5" cy=".5" r=".72"><stop offset=".58" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>
<radialGradient id="bokehG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset=".72" stop-color="#fff" stop-opacity=".4"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="shirtShade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".26"/></linearGradient>
<linearGradient id="tapeG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6EACB"/><stop offset="1" stop-color="#D5BF8E"/></linearGradient>
<radialGradient id="eyeWhite" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#E4EAF4"/></radialGradient>
<radialGradient id="irisG" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#7E563A"/><stop offset="1" stop-color="#2B1A12"/></radialGradient>
<linearGradient id="whiteG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#E9EDF5"/></linearGradient>`;

/* ---- gradient helpers ---- */
function lg(c1,c2,x1=0,y1=0,x2=0,y2=1,o1=1,o2=1){const i=id('lg');DEFS+=`<linearGradient id="${i}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"><stop offset="0" stop-color="${c1}" stop-opacity="${o1}"/><stop offset="1" stop-color="${c2}" stop-opacity="${o2}"/></linearGradient>`;return `url(#${i})`;}
function rg(c1,c2,cx=.5,cy=.5,r=.5,o1=1,o2=1){const i=id('rg');DEFS+=`<radialGradient id="${i}" cx="${cx}" cy="${cy}" r="${r}"><stop offset="0" stop-color="${c1}" stop-opacity="${o1}"/><stop offset="1" stop-color="${c2}" stop-opacity="${o2}"/></radialGradient>`;return `url(#${i})`;}
const glow=(x,y,r,col,op=.6)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${rg(col,col,.5,.5,.5,op,0)}"/>`;
const shadowE=(x,y,rx,ry,op=1)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="url(#shadowG)" opacity="${op}"/>`;
const bgRect=(c1,c2)=>`<rect x="-400" y="-400" width="1880" height="2720" fill="${lg(c1,c2)}"/>`;
const txt=(x,y,s,fs,fill,anchor='middle',extra='')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-size="${fs}" font-weight="900" font-family="Inter" fill="${fill}" ${extra}>${s}</text>`;

function dust(t,n,seed,o={}){
  const d=Object.assign({col:'#ffffff',a:.5,rmin:4,rmax:16,spd:18,y0:0,y1:1920,tw:1},o);
  const r=rng(seed);const gi=rg(d.col,d.col,.5,.5,.5,1,0);let g='';const hh=d.y1-d.y0;
  for(let i=0;i<n;i++){const x0=r()*1240-80,y0=r()*hh,rad=d.rmin+r()*(d.rmax-d.rmin),sp=(0.35+r())*d.spd,ph=r()*6.28;
    const x=x0+Math.sin(t*.45+ph)*34;const y=d.y0+(((y0-t*sp)%hh)+hh)%hh;const al=d.a*(0.35+0.65*Math.abs(Math.sin(t*.8*d.tw+ph)));
    g+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rad.toFixed(1)}" fill="${gi}" opacity="${al.toFixed(3)}"/>`;}
  return g;
}
function shaft(x1,x2,y1,x3,x4,y2,col,op){return `<polygon points="${x1},${y1} ${x2},${y1} ${x4},${y2} ${x3},${y2}" fill="${lg(col,col,0,0,0,1,op,0)}"/>`;}
function rays(cx,cy,t,col,op,n=14){let g=`<g transform="translate(${cx},${cy}) rotate(${t*8})" opacity="${op}">`;for(let i=0;i<n;i++)g+=`<path d="M0,0 L-70,-1700 L70,-1700Z" fill="${col}" transform="rotate(${i*360/n})"/>`;return g+'</g>';}
function sparkle(x,y,s,col='#fff',op=1,rot=0){return `<path transform="translate(${x},${y}) rotate(${rot}) scale(${s})" d="M0,-40 Q6,-6 40,0 Q6,6 0,40 Q-6,6 -40,0 Q-6,-6 0,-40Z" fill="${col}" opacity="${op}"/>`;}
function star5(x,y,r,col){let p='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*0.45:r;p+=(i?'L':'M')+(x+Math.cos(a)*rr).toFixed(1)+','+(y+Math.sin(a)*rr).toFixed(1);}return `<path d="${p}Z" fill="${col}"/>`;}

/* ============================ CHARACTER ============================ */
function blinkAmt(seed){const per=3.6;const ph=((NOW+seed*1.37)%per+per)%per;return ph<0.17?Math.sin(Math.PI*ph/0.17):0;}
function hand(x,y,r,rot=0){return `<g transform="translate(${x},${y}) rotate(${rot})"><circle r="${r}" fill="url(#skinG)"/><ellipse cx="${-r*.78}" cy="${-r*.1}" rx="${r*.42}" ry="${r*.27}" fill="url(#skinG)" transform="rotate(-35 ${-r*.78} ${-r*.1})"/><path d="M${r*.1},${r*.35} q${r*.3},${r*.3} ${r*.6},${r*.05}" stroke="#C98B63" stroke-width="3" fill="none" opacity=".5" stroke-linecap="round"/></g>`;}
function guy2(o){
  const d=Object.assign({x:0,y:0,s:1,rot:0,seed:0,legs:false,shirt:'#4C7BD9',pants:'#3A5BA5',hair:'#5A3826',mouth:'smile',lift:0,worry:0,lid:0,eyeDx:0,eyeDy:0,bags:0,armL:12,armR:12,headRot:0,headDy:0,talk:0,shh:0,mime:0,mimeTilt:0,blush:1,breath:1,shadow:true,sweat:0,mess:0,tape:0,peel:0,zip:0,stripe:1,heartGlow:0,flip:1,pale:0,closed:0},o);
  const bob=Math.sin(NOW*2.3+d.seed)*d.breath;
  const sk='url(#skinG)';
  const shirtG=lg(lighten(d.shirt,.2),darken(d.shirt,.12));
  const sleeveG=lg(lighten(d.shirt,.1),darken(d.shirt,.18),0,0,1,0);
  const pantG=lg(lighten(d.pants,.14),darken(d.pants,.2));
  let g=`<g transform="translate(${d.x},${d.y}) rotate(${d.rot}) scale(${d.s*d.flip},${d.s})">`;
  if(d.legs){
    if(d.shadow)g+=`<ellipse cx="0" cy="436" rx="160" ry="26" fill="url(#shadowG)"/>`;
    g+=`<rect x="-78" y="206" width="62" height="216" rx="28" fill="${pantG}"/><rect x="16" y="206" width="62" height="216" rx="28" fill="${pantG}"/>`;
    const sh=lg('#4F4F63','#1D1D29');
    [-1,1].forEach(s=>{g+=`<ellipse cx="${s*52}" cy="424" rx="52" ry="25" fill="${sh}"/><ellipse cx="${s*52-12}" cy="414" rx="22" ry="7" fill="#fff" opacity=".18"/>`;});
  }
  const arm=(side,ang)=>`<g transform="translate(${side*86},${40+bob*0.5}) rotate(${side<0?ang:-ang})"><rect x="-23" y="0" width="46" height="165" rx="23" fill="${sleeveG}"/><rect x="-23" y="140" width="46" height="18" rx="9" fill="${lighten(d.shirt,.42)}"/>${hand(0,178,27)}</g>`;
  g+=arm(-1,d.armL);
  if(!(d.shh||d.mime))g+=arm(1,d.armR);
  // body
  const bc=id('bc');
  DEFS+=`<clipPath id="${bc}"><path d="M-102,255 L-102,62 Q-102,0 -42,0 L42,0 Q102,0 102,62 L102,255 Z"/></clipPath>`;
  g+=`<g transform="translate(0,${bob*0.6})"><path d="M-102,255 L-102,62 Q-102,0 -42,0 L42,0 Q102,0 102,62 L102,255 Z" fill="${shirtG}"/>`;
  if(d.stripe)g+=`<g clip-path="url(#${bc})" opacity=".26">${[-72,-36,0,36,72].map(x=>`<rect x="${x-6}" y="0" width="12" height="260" fill="#fff"/>`).join('')}</g>`;
  g+=`<g clip-path="url(#${bc})"><rect x="-102" y="0" width="204" height="260" fill="url(#shirtShade)"/><ellipse cx="0" cy="-6" rx="70" ry="24" fill="#000" opacity=".16"/></g>`;
  g+=`<rect x="-34" y="-34" width="68" height="64" rx="22" fill="${sk}"/><ellipse cx="0" cy="-6" rx="46" ry="14" fill="#B2603A" opacity=".18"/>`;
  g+=`<path d="M-40,0 L0,48 L40,0 Z" fill="${sk}"/><path d="M-48,-2 L0,54 L48,-2" fill="none" stroke="#fff" stroke-width="11" stroke-linejoin="round"/>`;
  g+=`<circle cx="0" cy="112" r="7" fill="#fff" opacity=".85"/><circle cx="0" cy="162" r="7" fill="#fff" opacity=".85"/>`;
  if(d.heartGlow>0){const hb=1+0.12*Math.max(0,Math.sin(NOW*7));g+=glow(-40,92,110*hb,'#FF5A78',.7*d.heartGlow)+`<path transform="translate(-40,92) scale(${.36*hb})" d="M0,60 C-150,-30 -90,-150 0,-80 C90,-150 150,-30 0,60Z" fill="#FF4A6A" opacity="${d.heartGlow}"/>`;}
  g+=`</g>`;
  // head
  const bl=Math.max(blinkAmt(d.seed),0);
  g+=`<g transform="translate(0,${-118+d.headDy+bob*0.9}) rotate(${d.headRot})">`;
  g+=`<circle cx="-118" cy="14" r="26" fill="#E6A57C"/><circle cx="-118" cy="14" r="13" fill="#D98F66" opacity=".6"/><circle cx="118" cy="14" r="26" fill="#E6A57C"/><circle cx="118" cy="14" r="13" fill="#D98F66" opacity=".6"/>`;
  g+=`<circle r="120" fill="${sk}"/><circle r="120" fill="url(#faceShade)"/>`;
  if(d.pale>0)g+=`<circle r="120" fill="#DCE3D0" opacity="${d.pale*.45}"/>`;
  // hair
  const hg=lg(lighten(d.hair,.14),darken(d.hair,.2));
  g+=`<path d="M-122,-2 C-134,-114 -42,-156 8,-150 C86,-144 134,-94 122,-2 C106,-60 66,-86 24,-80 C-18,-98 -86,-68 -122,-2Z" fill="${hg}"/>`;
  g+=`<path d="M-98,-60 C-60,-110 -10,-122 40,-116" stroke="${lighten(d.hair,.35)}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".55"/>`;
  g+=`<path d="M10,-86 C30,-74 52,-70 76,-78" stroke="${darken(d.hair,.3)}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".5"/>`;
  if(d.mess>0){[[-95,-90,-140],[-50,-128,-112],[0,-142,-92],[50,-132,-70],[95,-98,-40]].forEach(([x,y,a],i)=>{const L=(38*d.mess)+8*Math.sin(i*2.3+NOW*3*d.mess),rad=a*Math.PI/180;g+=`<path d="M${x-16},${y+10} L${x+Math.cos(rad)*L},${y+Math.sin(rad)*L} L${x+16},${y+8}Z" fill="${hg}"/>`;});}
  // eyes
  [-1,1].forEach(s=>{
    const ex=s*45,ey=-4,ec=id('ec');
    DEFS+=`<clipPath id="${ec}"><ellipse cx="${ex}" cy="${ey}" rx="32" ry="37"/></clipPath>`;
    g+=`<ellipse cx="${ex}" cy="${ey}" rx="32" ry="37" fill="url(#eyeWhite)"/>`;
    const px=ex+d.eyeDx*12,py=ey+d.eyeDy*13+2;
    const cl=clamp(Math.max(d.lid,bl,d.closed));
    g+=`<g clip-path="url(#${ec})"><circle cx="${px}" cy="${py}" r="21" fill="url(#irisG)"/><circle cx="${px}" cy="${py}" r="10.5" fill="#1A100C"/><circle cx="${px+7}" cy="${py-8}" r="6.5" fill="#fff"/><circle cx="${px-6}" cy="${py+8}" r="2.8" fill="#fff" opacity=".8"/><ellipse cx="${ex}" cy="${ey-32}" rx="36" ry="15" fill="#000" opacity=".09"/>`;
    const lh=78*cl;if(lh>.5)g+=`<rect x="${ex-40}" y="${ey-42}" width="80" height="${lh+3}" fill="#EDB88F"/><path d="M${ex-34},${ey-39+lh} Q${ex},${ey-39+lh+(cl>.9?10:2)} ${ex+34},${ey-39+lh}" stroke="#4a2e22" stroke-width="6" fill="none" stroke-linecap="round"/>`;
    g+=`</g>`;
    if(d.bags>0)g+=`<path d="M${ex-28},${ey+45} Q${ex},${ey+64} ${ex+28},${ey+45}" fill="none" stroke="#7C5C9C" stroke-width="${6+5*d.bags}" stroke-linecap="round" opacity="${.25+.6*d.bags}"/>`;
    const by=ey-58-d.lift*14;
    g+=`<g transform="rotate(${s*d.worry*14} ${ex} ${by})"><path d="M${ex-28},${by+5} Q${ex},${by-7} ${ex+28},${by+5}" stroke="${darken(d.hair,.15)}" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;
  });
  g+=`<path d="M-8,30 Q0,41 9,30" fill="none" stroke="#D08A62" stroke-width="7" stroke-linecap="round"/><circle cx="-2" cy="22" r="4" fill="#fff" opacity=".3"/>`;
  if(d.blush>0)g+=`<circle cx="-78" cy="48" r="34" fill="url(#blushG)" opacity="${d.blush*(1-d.pale*.8)}"/><circle cx="78" cy="48" r="34" fill="url(#blushG)" opacity="${d.blush*(1-d.pale*.8)}"/>`;
  const my=70,M='#4a2e22';
  let mo=d.mouth; if(d.talk>0)mo='talk';
  if(mo==='smile')g+=`<path d="M-32,${my-6} Q0,${my+24} 32,${my-6}" fill="none" stroke="${M}" stroke-width="8" stroke-linecap="round"/>`;
  else if(mo==='grin')g+=`<path d="M-40,${my-10} Q0,${my+46} 40,${my-10}Z" fill="#5B2730"/><path d="M-36,${my-8} Q0,${my+2} 36,${my-8} L34,${my+4} Q0,${my+12} -34,${my+4}Z" fill="#fff"/><ellipse cx="0" cy="${my+24}" rx="18" ry="9" fill="#FF7A8A"/>`;
  else if(mo==='flat')g+=`<path d="M-24,${my} L24,${my}" stroke="${M}" stroke-width="8" stroke-linecap="round"/>`;
  else if(mo==='o')g+=`<ellipse cx="0" cy="${my}" rx="15" ry="19" fill="#5B2730"/>`;
  else if(mo==='wavy')g+=`<path d="M-36,${my} l12,-10 l12,10 l12,-10 l12,10 l12,-10" fill="none" stroke="${M}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>`;
  else if(mo==='sleep')g+=`<path d="M-16,${my} Q0,${my+10} 16,${my}" fill="none" stroke="${M}" stroke-width="7" stroke-linecap="round"/>`;
  else if(mo==='talk'){const a=clamp(d.talk);g+=`<ellipse cx="0" cy="${my+4}" rx="${17+12*a}" ry="${5+30*a}" fill="#5B2730"/><rect x="${-(14+8*a)}" y="${my+4-(5+30*a)+1}" width="${2*(14+8*a)}" height="${Math.min(9,5+10*a)}" rx="3" fill="#fff"/><ellipse cx="0" cy="${my+4+18*a}" rx="${10+8*a}" ry="${4+9*a}" fill="#FF7A8A"/>`;}
  if(d.zip>0){const L=70*d.zip;g+=`<rect x="-36" y="${my-9}" width="72" height="18" rx="9" fill="#8A8FA0"/><path d="M-36,${my} L${-36+L},${my}" stroke="#DDE1EA" stroke-width="12" stroke-linecap="butt" stroke-dasharray="4 4"/><rect x="${-36+L-8}" y="${my-16}" width="20" height="32" rx="7" fill="#E8434B"/>`;}
  if(d.tape>0){const pk=d.peel;g+=`<g opacity="${clamp(d.tape*2)}" transform="translate(0,${my}) scale(${.6+.4*d.tape}) translate(0,${-my})">`+
    `<g transform="translate(0,${my}) rotate(16)"><rect x="-64" y="-17" width="128" height="34" rx="4" fill="url(#tapeG)" stroke="#BBA574" stroke-width="2"/><path d="M-50,-6 H50 M-50,6 H50" stroke="#fff" stroke-width="2" opacity=".5"/></g>`+
    `<g transform="translate(${-pk*70},${my-pk*80}) rotate(${-16-pk*70})"><rect x="-64" y="-17" width="128" height="34" rx="4" fill="url(#tapeG)" stroke="#BBA574" stroke-width="2"/><path d="M-50,-6 H50 M-50,6 H50" stroke="#fff" stroke-width="2" opacity=".5"/></g></g>`;}
  if(d.sweat>0){const p=((NOW*1.4)%1);g+=`<path d="M${96},${-40+p*70} q14,22 0,34 q-14,-12 0,-34Z" fill="#7CC6F2" opacity="${d.sweat*(1-p)}"/>`;}
  g+=`</g>`;
  // special arms (over face)
  const sleeveS=lg(lighten(d.shirt,.05),darken(d.shirt,.18),0,0,1,0);
  if(d.shh===1)g+=`<path d="M86,${44+bob*.5} L128,150 L38,-22" fill="none" stroke="${sleeveS}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>${hand(26,-34,30,-10)}<ellipse cx="4" cy="-64" rx="12" ry="36" fill="url(#skinG)" transform="rotate(-6 4 -64)"/>`;
  if(d.shh===2)g+=`<path d="M86,${44+bob*.5} L150,110 L52,-36" fill="none" stroke="${sleeveS}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="2" cy="${-42}" rx="64" ry="42" fill="url(#skinG)" transform="rotate(-8 2 -42)"/><path d="M-36,-60 L-28,-24 M-10,-72 L-6,-26 M18,-70 L16,-26 M42,-58 L36,-26" stroke="#C98B63" stroke-width="3.5" opacity=".5" stroke-linecap="round"/>`;
  if(d.mime>0)g+=`<path d="M86,${44+bob*.5} L128,148 L40,-26" fill="none" stroke="${sleeveS}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/><g transform="translate(26,-44) rotate(${-20+d.mimeTilt})"><rect x="-22" y="-26" width="44" height="60" rx="16" fill="url(#skinG)"/><ellipse cx="-24" cy="-6" rx="12" ry="22" fill="url(#skinG)"/></g>`;
  return g+`</g>`;
}

/* ============================ ROOM ============================ */
function room(t,o={}){
  const d=Object.assign({w1:'#D5CCF7',w2:'#B1A6EA',fl1:'#C28A5C',fl2:'#8F5E3A',night:0,sky1:'#8ED2FF',sky2:'#EAF8FF',curtain:'#E86A5A',rug:'#E58FA8',lampOn:0,plant:1,frames:1},o);
  let b=`<rect x="-400" y="-400" width="1880" height="1700" fill="${lg(d.w1,d.w2)}"/>`;
  for(let x=-60;x<1200;x+=90)b+=`<rect x="${x}" y="-400" width="44" height="1700" fill="#fff" opacity=".055"/>`;
  b+=`<rect x="-400" y="1010" width="1880" height="260" fill="${lg(mix(d.w2,'#ffffff',.2),mix(d.w2,'#ffffff',.06))}"/><rect x="-400" y="1004" width="1880" height="16" fill="#fff" opacity=".4"/>`;
  for(let x=-40;x<1200;x+=200)b+=`<rect x="${x}" y="1040" width="150" height="190" rx="8" fill="none" stroke="#fff" stroke-width="5" opacity=".28"/>`;
  b+=`<rect x="-400" y="1262" width="1880" height="1000" fill="${lg(d.fl1,d.fl2)}"/><rect x="-400" y="1240" width="1880" height="30" fill="${lg(lighten(d.w2,.5),lighten(d.w2,.25))}"/>`;
  for(let k=0;k<9;k++){const y=1280+Math.pow(k,1.55)*26;b+=`<rect x="-400" y="${y}" width="1880" height="${3+k*.5}" fill="#000" opacity=".1"/>`;}
  // window
  const sk=lg(mix(d.sky1,'#0E1838',d.night),mix(d.sky2,'#2A3A78',d.night)),wc=id('wc');
  DEFS+=`<clipPath id="${wc}"><rect x="110" y="360" width="340" height="440" rx="18"/></clipPath>`;
  b+=`<rect x="92" y="342" width="376" height="478" rx="26" fill="#fff"/><rect x="110" y="360" width="340" height="440" rx="18" fill="${sk}"/>`;
  b+=`<g clip-path="url(#${wc})">`;
  if(d.night>.3){const r=rng(5);for(let i=0;i<20;i++)b+=`<circle cx="${110+r()*340}" cy="${360+r()*300}" r="${1.5+r()*3}" fill="#fff" opacity="${(.4+.6*Math.abs(Math.sin(t*1.5+i)))*d.night}"/>`;b+=`<circle cx="350" cy="480" r="58" fill="#FFF3C4" opacity="${d.night}"/><circle cx="376" cy="462" r="52" fill="${mix(d.sky1,'#0E1838',d.night)}" opacity="${d.night}"/>`;}
  else b+=`<circle cx="320" cy="470" r="54" fill="#FFE27A"/>${glow(320,470,140,'#FFE27A',.5)}<ellipse cx="200" cy="700" rx="120" ry="34" fill="#fff" opacity=".85"/>`;
  b+=`</g><rect x="272" y="360" width="16" height="440" fill="#fff"/><rect x="110" y="570" width="340" height="16" fill="#fff"/><rect x="74" y="816" width="412" height="24" rx="10" fill="#EFE8DA"/>`;
  const sw=Math.sin(t*1.2)*6;
  b+=`<path d="M60,330 L170,330 Q150,${590+sw} 190,860 L50,860 Z" fill="${lg(lighten(d.curtain,.15),darken(d.curtain,.15),0,0,1,0)}"/><path d="M410,330 L520,330 L530,860 L400,860 Q440,${590-sw} 410,330Z" fill="${lg(lighten(d.curtain,.15),darken(d.curtain,.15),1,0,0,0)}"/><rect x="40" y="316" width="500" height="24" rx="12" fill="#8A5A3C"/>`;
  b+=shaft(120,440,830,300,820,1500,d.night>.5?'#8EA6FF':'#FFF1B8',.22*(1-d.night*.5));
  // frames, shelf
  if(d.frames){b+=`<rect x="640" y="420" width="200" height="150" rx="10" fill="#fff"/><rect x="654" y="434" width="172" height="122" rx="4" fill="${lg('#9AD6B0','#5DA97A')}"/><path d="M654,556 L714,486 L760,532 L790,504 L826,556Z" fill="#3F8A5E"/><circle cx="790" cy="466" r="14" fill="#FFE27A"/>`;
    b+=`<rect x="860" y="470" width="130" height="130" rx="10" fill="#fff"/><rect x="872" y="482" width="106" height="106" rx="4" fill="${lg('#F6B6C9','#E07AA0')}"/>${star5(925,535,34,'#fff')}`;
    b+=`<rect x="600" y="660" width="400" height="18" rx="6" fill="#8A5A3C"/>`+['#E8434B','#2F7BF0','#FFC531','#4BD37B','#8A5AE0'].map((c,i)=>`<rect x="${626+i*34}" y="${590+(i%2)*6}" width="28" height="${70-(i%2)*6}" rx="4" fill="${c}"/>`).join('')+`<circle cx="930" cy="640" r="24" fill="#fff"/><circle cx="930" cy="640" r="12" fill="#2F7BF0"/>`;}
  // rug
  b+=`<ellipse cx="540" cy="1560" rx="470" ry="120" fill="${lg(lighten(d.rug,.1),darken(d.rug,.2))}"/><ellipse cx="540" cy="1560" rx="400" ry="92" fill="none" stroke="#fff" stroke-width="6" opacity=".35"/>`;
  let f='';
  if(d.plant){f+=shadowE(960,1300,90,18,.7)+`<path d="M900,1280 L1020,1280 L1000,1420 L920,1420Z" fill="${lg('#D77A52','#A9502F')}"/><rect x="890" y="1264" width="140" height="30" rx="10" fill="#E08A62"/>`;
    [[-60,-250,-30],[-20,-310,-8],[30,-280,22],[70,-220,42],[-90,-170,-52]].forEach(([dx,dy,a],i)=>{f+=`<g transform="translate(960,1270) rotate(${a+Math.sin(t*1.3+i)*3})"><path d="M0,0 Q${dx*0.9},${dy*0.55} ${dx},${dy}" stroke="#2F7A4A" stroke-width="8" fill="none"/><ellipse cx="${dx}" cy="${dy}" rx="26" ry="52" fill="${lg('#5DD08A','#2F9F5E')}" transform="rotate(${dx*0.3} ${dx} ${dy})"/></g>`;});}
  return {b,f};
}

/* ============================ UI: labels, captions ============================ */
function label(txt,cls,y,fs,sc,rot=0,op=1){if(sc<=0.01)return '';return `<div class="lab ${cls}" style="top:${y}px;font-size:${fs}px;transform:translate(-50%,-50%) scale(${sc}) rotate(${rot}deg);opacity:${op}">${txt}</div>`;}
function labelAt(txt,cls,x,y,fs,sc,rot=0,op=1){if(sc<=0.01)return '';return `<div class="lab ${cls}" style="left:${x}px;top:${y}px;font-size:${fs}px;transform:translate(-50%,-50%) scale(${sc}) rotate(${rot}deg);opacity:${op}">${txt}</div>`;}
let WORDS=[],HL=new Set();
function setWords(w,hl){WORDS=w.map(x=>[x[0],x[1],x[2]]);HL=new Set(hl||[]);}
function caption(t){
  let cur=null;
  for(let i=0;i<WORDS.length;i++){const nx=WORDS[i+1]?WORDS[i+1][1]:WORDS[i][2]+.6;const end=Math.min(nx,WORDS[i][2]+.55);if(t>=WORDS[i][1]-.03&&t<end){cur=WORDS[i];break;}}
  if(!cur)return '';
  const q=clamp((t-cur[1]+.03)/.2);const sc=.7+.3*back(q);const hl=HL.has(cur[0]);
  return `<div class="cap ${hl?'caph':''}" style="transform:translate(-50%,-50%) scale(${sc}) translateY(${(1-q)*14}px);opacity:${clamp(q*3)}">${cur[0]}</div>`;
}

/* ============================ RENDER ============================ */
let SC=[];
function camT(k){return `translate(540,960) scale(${1+(CAM.z-1)*k}) translate(${-540-CAM.x*k},${-960-CAM.y*k}) `;}
function drawScene(i,t){
  const s=SC[i];const out=s.f(t,t-s.a);
  CAM=out.cam||{z:1,x:0,y:0};
  // bg/fg already built using CAM for custom parallax; wrap transforms
  return {g:`<g transform="${camT(.55)}">${out.bg||''}</g><g transform="${camT(1)}">${out.fg||''}</g>`,h:out.h||''};
}
function render(t){
  NOW=t;uid=0;DEFS='';
  let i=SC.findIndex(s=>t>=s.a&&t<s.b);if(i<0)i=SC.length-1;
  const cur=drawScene(i,t);let body=cur.g,ovh=cur.h;
  const TRD=.42;
  if(i>0&&t-SC[i].a<TRD){
    const prev=drawScene(i-1,t);const curS=drawScene(i,t);const p=eio((t-SC[i].a)/TRD);const ty=SC[i].tr||'iris';
    if(ty==='iris'){const cid=id('wipe');DEFS+=`<clipPath id="${cid}"><circle cx="540" cy="960" r="${p*1300}"/></clipPath>`;
      body=`<g>${prev.g}</g><g clip-path="url(#${cid})">${curS.g}</g><circle cx="540" cy="960" r="${p*1300}" fill="none" stroke="#fff" stroke-width="${34*(1-p)}" opacity=".9"/>`;}
    else if(ty==='whip'){const dx=1180;body=`<g transform="translate(${-p*dx},0)">${prev.g}</g><g transform="translate(${(1-p)*dx},0)">${curS.g}</g>`;
      const r=rng(4);for(let k=0;k<14;k++){const y=r()*1920,L=300+r()*500,xx=lerp(1200,-600,p)+r()*200;body+=`<rect x="${xx}" y="${y}" width="${L}" height="${5+r()*7}" rx="4" fill="#fff" opacity="${.55*Math.sin(Math.PI*p)}"/>`;}}
    else if(ty==='zoom'){body=`<g opacity="${1-p}" transform="translate(540,960) scale(${1+p*.5}) translate(-540,-960)">${prev.g}</g><g opacity="${p}" transform="translate(540,960) scale(${.78+.22*p}) translate(-540,-960)">${curS.g}</g><rect width="1080" height="1920" fill="#fff" opacity="${.25*Math.sin(Math.PI*p)}"/>`;}
    else if(ty==='wipeup'){const cid=id('wu');DEFS+=`<clipPath id="${cid}"><rect x="0" y="${(1-p)*1920}" width="1080" height="1920"/></clipPath>`;body=`<g>${prev.g}</g><g clip-path="url(#${cid})"><g transform="translate(0,${-(1-p)*1920*.35})">${curS.g}</g></g><rect x="0" y="${(1-p)*1920-8}" width="1080" height="16" fill="#fff" opacity="${.8*(1-p)}"/>`;}
    ovh=curS.h;
  }
  document.getElementById('s').innerHTML=`<defs>${STATIC}${DEFS}</defs>`+body+`<rect width="1080" height="1920" fill="url(#vigG)"/>`;
  document.getElementById('ov').innerHTML=ovh+caption(t);
}
window.render=render;window.setWords=setWords;
