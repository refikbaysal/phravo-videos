/* ---------------- BUZUL HELPERS ---------------- */
function penguin(x,y,s,rot=0,t=0){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><ellipse cx="0" cy="0" rx="62" ry="90" fill="#22232c"/><ellipse cx="0" cy="18" rx="42" ry="66" fill="#fff"/><circle cx="-16" cy="-42" r="10" fill="#fff"/><circle cx="16" cy="-42" r="10" fill="#fff"/><circle cx="-14" cy="-41" r="5" fill="#222"/><circle cx="18" cy="-41" r="5" fill="#222"/><path d="M-12,-26 L12,-26 L0,-8Z" fill="#FF9D3C"/><ellipse cx="-24" cy="88" rx="20" ry="9" fill="#FF9D3C"/><ellipse cx="24" cy="88" rx="20" ry="9" fill="#FF9D3C"/><path d="M-60,-10 Q-${86+Math.sin(t*8)*8},30 -58,50" fill="#22232c"/><path d="M60,-10 Q${86+Math.sin(t*8+1)*8},30 58,50" fill="#22232c"/></g>`;}
function iceberg(x,y,s,melt=0){const k=1-0.7*melt;return `<g transform="translate(${x},${y}) scale(${s*k},${s*(1-0.75*melt)})"><path d="M-200,0 L-150,-160 L-90,-120 L-40,-260 L30,-170 L90,-220 L160,-90 L210,0Z" fill="#fff"/><path d="M-40,-260 L30,-170 L-10,0 L-90,-120Z" fill="#DDF3FF"/><path d="M90,-220 L160,-90 L210,0 L60,0Z" fill="#C6EAFF"/><path d="M-220,0 L220,0 L150,140 L-170,160Z" fill="#9FD8F5" opacity=".7"/></g>`;}
function swimRing(x,y,s,rot=0){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><ellipse rx="130" ry="44" fill="none" stroke="#E8434B" stroke-width="44"/><path d="M-130,0 A130,44 0 0,1 -60,-40" stroke="#fff" stroke-width="44" fill="none"/><path d="M130,0 A130,44 0 0,1 60,40" stroke="#fff" stroke-width="44" fill="none"/></g>`;}
function seaPath(level,t,amp=16,col='#2F8FE0',y2=1920){let d=`M-20,${y2} L-20,${level} `;for(let x=-20;x<=1100;x+=30)d+=`L${x},${level+amp*Math.sin(x/70+t*3)} `;return `<path d="${d}L1100,${y2}Z" fill="${col}"/>`;}
function waterTop(level,t){let d=`M-20,${level}`;for(let x=-20;x<=1100;x+=30)d+=` L${x},${level+16*Math.sin(x/70+t*3)}`;return `<path d="${d}" stroke="#E3F6FF" stroke-width="10" fill="none" opacity=".8"/>`;}
function guyFloat(x,level,t,o={}){return guy(Object.assign({x,y:level-150+Math.sin(t*2.5)*8,s:.6,mouth:'o',armL:150,armR:150,eyeDy:-.2},o))+swimRing(x,level-30+Math.sin(t*2.5)*8,.75);}
const TRK=[[26.0,40.6],[26.6,41.3],[26.2,41.75],[27.4,42.0],[28.0,41.9],[29.1,41.25],[30.3,41.2],[31.4,41.3],[32.6,41.85],[33.4,42.0],[35.0,42.1],[35.5,41.7],[36.3,41.3],[37.2,41.15],[38.4,40.95],[39.7,41.0],[40.6,41.05],[41.5,41.5],[42.8,41.55],[43.5,41.1],[43.7,40.4],[44.8,39.7],[44.1,39.4],[44.4,38.4],[44.3,37.9],[44.8,37.2],[44.0,37.3],[42.4,37.15],[41.2,37.1],[40.0,36.9],[38.8,36.7],[38.0,36.85],[36.7,36.85],[36.6,36.25],[36.2,35.85],[35.9,36.3],[36.1,36.75],[35.6,36.6],[34.6,36.8],[34.0,36.3],[33.0,36.1],[32.0,36.5],[31.1,36.8],[30.6,36.85],[30.45,36.25],[29.6,36.2],[29.1,36.65],[28.3,36.75],[27.4,36.7],[27.3,37.05],[27.25,37.5],[27.2,37.9],[26.6,38.25],[26.3,38.3],[26.8,38.55],[26.9,38.9],[26.7,39.4],[26.1,39.45],[26.2,40.05],[26.7,40.45],[27.5,40.35],[28.3,40.4],[29.0,40.45],[29.9,40.75],[29.3,40.85],[28.9,41.0],[28.0,40.95],[27.4,40.95],[26.8,40.65],[26.2,40.2]];
const MARM=[[26.7,40.45],[27.5,40.35],[28.3,40.4],[29.0,40.45],[29.9,40.75],[29.3,40.85],[28.9,41.0],[28.0,40.95],[27.4,40.95],[26.8,40.65]];
const PX=lon=>40+(lon-25.6)*50, PY=lat=>900+(39.0-lat)*62;
function poly(pts){return 'M'+pts.map(([a,b])=>PX(a).toFixed(1)+','+PY(b).toFixed(1)).join(' L')+'Z';}
function mountain(x,y,s,snow=1){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-420,0 L-60,-620 L60,-500 L160,-560 L460,0Z" fill="#7A8AA6"/><path d="M-60,-620 L60,-500 L20,0 L-200,0Z" fill="#6A7894"/><g transform="translate(0,${(1-snow)*120})"><path d="M-60,-620 L${-60-130*snow},${-620+230*snow} L-140,-420 L-80,-450 L-20,-400 L40,-470 L60,-500 L160,-560 L${160+120*snow},${-560+210*snow} L220,-380 L120,-420 L60,-500 Z" fill="#fff" opacity="${clamp(snow*1.5)}"/></g></g>`;}
function hourglass(x,y,s,p,rot){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-150" y="-260" width="300" height="34" rx="12" fill="#8A5A3C"/><rect x="-150" y="226" width="300" height="34" rx="12" fill="#8A5A3C"/><path d="M-120,-226 L120,-226 Q120,-60 14,0 Q120,60 120,226 L-120,226 Q-120,60 -14,0 Q-120,-60 -120,-226Z" fill="#DFF4FF" opacity=".8" stroke="#fff" stroke-width="8"/><path d="M${-110+100*p},${-200+180*p} L${110-100*p},${-200+180*p} L0,-6Z" fill="#FFC531"/><path d="M-110,220 L110,220 L${110-60*(1-p)},${220-150*p} L${-110+60*(1-p)},${220-150*p}Z" fill="#FFC531"/><rect x="-4" y="0" width="8" height="${200}" fill="#FFC531" opacity="${p<1?1:0}"/></g>`;}

/* ---------------- SCENES ---------------- */
const SC=[
 {a:0,b:3.0,f:b1},{a:3.0,b:7.2,f:b2},{a:7.2,b:11.3,f:b3},{a:11.3,b:14.5,f:b4},{a:14.5,b:19.7,f:b5},{a:19.7,b:24.8,f:b6},
 {a:24.8,b:34.5,f:b7},{a:34.5,b:39.9,f:b8},{a:39.9,b:43.3,f:b9},{a:43.3,b:49.4,f:b10},{a:49.4,b:99,f:b11}];
function b1(t){
  let g=`<rect width="1080" height="1920" fill="#9AD8F7"/>`+sunG(860,700,110,t);
  g+=seaPath(1250,t,14,'#2F8FE0');
  const m=P(t,0.5,3)*0.25;
  g+=iceberg(540,1260,1.4,m);
  for(let i=0;i<5;i++){const p=((t*0.9+i/5)%1);g+=`<path d="M${400+i*60},${1230+p*60} q10,18 0,26 q-10,-8 0,-26Z" fill="#7FD4FF" opacity="${1-p}"/>`;}
  g+=guy({x:520,y:lerp(870,910,m*4),s:.5,legs:true,mouth:'wavy',bags:.2,armL:20,armR:20,shirt:'#4C7BD9'});
  g+=penguin(680,1150,.6,Math.sin(t*3)*5,t);
  [0,1].forEach(i=>{const p=((t*1.4+i*0.5)%1);g+=`<path d="M${470+i*90},${760+p*60} q10,18 0,26 q-10,-8 0,-26Z" fill="#7CC6F2" opacity="${1-p}"/>`;});
  g+=waterTop(1250,t);
  let h=label('TÜM BUZULLAR','blk',300,88,pop(t,.05),-2)+label('ERİRSE','blk',425,88,pop(t,.75),2)+label('NE OLUR?','org',570,110,pop(t,1.75),-1);
  return {g,h};
}
function b2(t){
  let g=space(t,9);
  const R=380,cx=540,cy=1000,cid=id('ic');
  DEFS+=`<clipPath id="${cid}"><circle cx="${cx}" cy="${cy}" r="${R}"/></clipPath>`;
  g+=`<g transform="rotate(-18 ${cx} ${cy})">`+globe(cx,cy,R,0.8+t*0.12,{});
  const gp=P(t,5.0,5.5), np=P(t,5.7,6.2);
  g+=`<g clip-path="url(#${cid})"><ellipse cx="${cx}" cy="${cy+R-10}" rx="${R*0.85}" ry="${R*0.32+40*gp}" fill="#fff"/><path d="${blob(80,95,33)}" transform="translate(${cx-120},${cy-R+120}) scale(${1+0.25*np})" fill="#fff"/><ellipse cx="${cx}" cy="${cy-R+10}" rx="${R*0.5}" ry="${R*0.15}" fill="#fff"/></g></g>`;
  let h=labelAt('🧊 GRÖNLAND','wht',330,520,50,pop(t,5.77),-3)+labelAt('🧊 ANTARKTİKA','wht',600,1650,50,pop(t,5.12),2);
  h+=label('BUZUN ~%99\'U','blu',370,58,pop(t,4.2),-2);
  return {g,h};
}
function b3(t){
  const rise=eio(P(t,7.7,10.6));
  const level=lerp(1350,640,rise);
  let g=`<rect width="1080" height="1920" fill="#BFE9FF"/>`+sunG(900,330,80,t);
  g+=`<rect y="1350" width="1080" height="570" fill="#C9A15B"/>`;
  g+=iceberg(250,1350,.9,clamp(rise*1.2));
  g+=seaPath(level,t,14,'#2F8FE0')+`<rect x="0" y="${level+30}" width="1080" height="${1920}" fill="#2F8FE0"/>`+waterTop(level,t);
  // ruler
  g+=`<rect x="860" y="560" width="120" height="800" rx="14" fill="#fff" stroke="#14151c" stroke-width="6"/>`;
  for(let m=0;m<=70;m+=10){const y=1350-m*(710/70);g+=`<line x1="860" y1="${y}" x2="${m%20==0?930:905}" y2="${y}" stroke="#14151c" stroke-width="6"/><text x="975" y="${y+12}" text-anchor="end" font-size="34" font-weight="900" font-family="Inter" fill="#14151c">${m}</text>`;}
  g+=guyFloat(470,level,t,{mouth:rise>0.3?'o':'smile'});
  let h=labelAt(`+${Math.round(70*rise)} m`,'org',760,level-130,72,pop(t,7.8));
  return {g,h};
}
function b4(t){
  const rise=eio(P(t,11.4,13.3));
  const level=lerp(1450,650,rise);
  let g=`<rect width="1080" height="1920" fill="#BFE9FF"/>`+cloud(200,380,.9)+cloud(860,300,.7);
  const top=1450-20*36;
  g+=`<rect x="390" y="${top}" width="300" height="${20*36}" fill="#F2B880"/>`;
  for(let f=0;f<20;f++){for(let w=0;w<4;w++)g+=`<rect x="${410+w*70}" y="${top+10+f*36}" width="44" height="20" rx="3" fill="#7CC6F2"/>`;}
  g+=`<rect x="370" y="${top-20}" width="340" height="24" fill="#C7864A"/>`;
  // bracket "20 KAT"
  g+=`<path d="M330,${top} L300,${top} L300,1450 L330,1450" stroke="#14151c" stroke-width="8" fill="none"/><text x="280" y="${(top+1450)/2}" text-anchor="end" font-size="50" font-weight="900" font-family="Inter" fill="#14151c">20 KAT</text>`;
  g+=seaPath(level,t,14,'#2F8FE0')+`<rect x="0" y="${level+30}" width="1080" height="1920" fill="#2F8FE0"/>`;
  g+=`<rect x="0" y="${level}" width="1080" height="1920" fill="#1E6FC0" opacity=".15"/>`+waterTop(level,t);
  const onRoof=level>top-20;
  if(onRoof)g+=guy({x:540,y:top-20-150*0.6-(420-150)*0+0,s:.6,legs:true,mouth:'o',armL:150,armR:150}).replace('translate(540,','translate(540,');
  else g+=guyFloat(540,level,t);
  let h=labelAt('70 m','org',860,level-80,72,pop(t,12.9));
  return {g,h};
}
function card(x,y,w,h,inner,lv,t,name,sc){
  const cid=id('cd');DEFS+=`<clipPath id="${cid}"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="30"/></clipPath>`;
  const L=h/2-lv*h*0.9;
  return `<g transform="translate(${x},${y}) scale(${sc})"><rect x="${-w/2-10}" y="${-h/2-10}" width="${w+20}" height="${h+20}" rx="38" fill="#fff"/><g clip-path="url(#${cid})"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" fill="#BFE9FF"/>${inner}<g transform="translate(-540,${L-0})">${seaPath(0,t,8,'#2F8FE0',2000)}</g></g></g>`;
}
function b5(t){
  let g=`<rect width="1080" height="1920" fill="#14324F"/>`+speedLines(t,6,'#fff',0.05,200,1,3);
  const all=eio(P(t,17.4,18.4));
  const ven=`<rect x="-440" y="-40" width="880" height="200" fill="#E8B27A"/>${[-360,-180,0,180,360].map(x=>`<path d="M${x-60},160 L${x-60},40 Q${x},-20 ${x+60},40 L${x+60},160Z" fill="#B5643A"/>`).join('')}<rect x="-440" y="-120" width="880" height="80" fill="#F2C98F"/><path d="M-200,150 Q-140,180 -60,150" stroke="#14151c" stroke-width="14" fill="none"/>`;
  const ams=`${[-360,-240,-120,0,120].map((x,i)=>`<rect x="${x-55}" y="-60" width="110" height="220" fill="${['#C24B3E','#2F7BF0','#4BD37B','#FFC531','#8A5A3C'][i]}"/><path d="M${x-55},-60 L${x},-130 L${x+55},-60Z" fill="${['#9b3a30','#245fc0','#3aa863','#e0a800','#6b4130'][i]}"/>`).join('')}<g transform="translate(320,40)"><rect x="-40" y="-120" width="80" height="240" fill="#E9E2D6"/><g transform="rotate(${t*90} 0 -120)"><rect x="-8" y="-280" width="16" height="320" fill="#8A5A3C"/><rect x="-160" y="-128" width="320" height="16" fill="#8A5A3C"/></g></g>`;
  const lon=`<g transform="translate(-200,0)"><rect x="-50" y="-260" width="100" height="420" fill="#D9B77A"/><circle cx="0" cy="-170" r="38" fill="#fff" stroke="#8A5A3C" stroke-width="8"/><path d="M-60,-260 L0,-330 L60,-260Z" fill="#6E8B3D"/></g><g transform="translate(160,90)"><rect x="-150" y="-110" width="300" height="160" rx="20" fill="#E8434B"/><rect x="-130" y="-90" width="260" height="40" fill="#BFE6FF"/><rect x="-130" y="-30" width="260" height="40" fill="#BFE6FF"/><circle cx="-90" cy="55" r="26" fill="#222"/><circle cx="90" cy="55" r="26" fill="#222"/></g>`;
  const L=(t0)=>Math.max(all, 0.35*eout(P(t,t0,t0+0.6)));
  g+=card(540,560,900,330,ven,L(14.6),t,'',pop(t,14.55));
  g+=card(540,940,900,330,ams,L(15.3),t,'',pop(t,15.25));
  g+=card(540,1320,900,330,lon,L(16.05),t,'',pop(t,16.0));
  let h=labelAt('VENEDİK','blk',220,420,44,pop(t,14.6),-4)+labelAt('AMSTERDAM','blk',250,800,44,pop(t,15.3),-4)+labelAt('LONDRA','blk',210,1180,44,pop(t,16.05),-4);
  return {g,h};
}
function b6(t){
  let g=`<rect width="1080" height="1920" fill="#2F8FE0"/>`;
  const r=rng(4);for(let i=0;i<40;i++){const x=r()*1080,y=r()*1920;g+=`<path d="M${x},${y} q15,-10 30,0 q15,10 30,0" stroke="#fff" stroke-width="5" fill="none" opacity=".18"/>`;}
  const z=lerp(0.96,1.02,P(t,19.7,24.8));
  g+=`<g transform="translate(540,900) scale(${z}) translate(-540,-900)">`;
  g+=`<path d="${poly(TRK)}" fill="#7DCB5A" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><path d="${poly(MARM)}" fill="#2F8FE0"/>`;
  const fl=[[29.0,41.05,46,30,20.61],[27.1,38.45,44,34,21.21],[35.3,36.9,80,40,22.26]];
  fl.forEach(([lo,la,rx,ry,t0])=>{const k=eout(P(t,t0,t0+0.6))*(t0===22.26?lerp(1,1.4,P(t,22.66,23.2)):1);if(k>0)g+=`<ellipse cx="${PX(lo)}" cy="${PY(la)}" rx="${rx*k}" ry="${ry*k}" fill="#1E6FC0" opacity=".85"/><ellipse cx="${PX(lo)}" cy="${PY(la)}" rx="${rx*k}" ry="${ry*k}" fill="none" stroke="#E3F6FF" stroke-width="5" stroke-dasharray="12 10"/>`;});
  g+=`</g>`;
  const pz=(lo,la)=>[540+(PX(lo)-540)*z,900+(PY(la)-900)*z];
  const [ix,iy]=pz(29.0,41.05),[zx,zy]=pz(27.1,38.45),[ax,ay]=pz(35.3,36.9);
  let h=labelAt('İSTANBUL','wht',ix+40,iy-120,42,pop(t,20.61))+labelAt('İZMİR','wht',zx+10,zy+130,42,pop(t,21.21))+labelAt('ADANA · ÇUKUROVA','wht',ax-60,ay+140,40,pop(t,22.26));
  h+=label('🌊 DENİZ OLUR','red',420,70,pop(t,23.3),-2)+label('TÜRKİYE','blk',300,60,pop(t,19.8),2);
  return {g,h};
}
function b7(t){
  const dark=eio(P(t,30.8,31.6));
  let g=`<rect width="1080" height="1920" fill="${mix('#BFE9FF','#9CC9E8',dark)}"/>`;
  g+=sunG(200,360,110,t);
  const sy=1250;
  g+=`<rect y="${sy}" width="1080" height="${1920-sy}" fill="${mix('#FFFFFF','#1E5FA8',dark)}"/>`;
  if(dark<0.95)g+=`<g opacity="${1-dark}"><path d="M0,${sy} L180,${sy-60} L330,${sy-20} L520,${sy-90} L700,${sy-30} L880,${sy-70} L1080,${sy-20} L1080,${sy} Z" fill="#fff"/><path d="M180,${sy-60} L330,${sy-20} L260,${sy}Z" fill="#DDF3FF"/></g>`;
  if(dark>0)g+=`<g opacity="${dark}">`+waterTop(sy,t)+`</g>`;
  // rays
  const rp=P(t,27.3,27.9);
  if(t>27.25&&t<30.8){for(let i=0;i<3;i++){const x0=290+i*40,y0=440+i*20,x1=480+i*160,y1=sy-40;const p=((t*0.9+i*0.33)%1);g+=`<line x1="${x0}" y1="${y0}" x2="${lerp(x0,x1,rp)}" y2="${lerp(y0,y1,rp)}" stroke="#FFC531" stroke-width="14" stroke-linecap="round" stroke-dasharray="40 26" stroke-dashoffset="${-t*140}"/>`;if(t>28.6){const q=P(t,28.6,29.4);g+=`<line x1="${x1}" y1="${y1}" x2="${lerp(x1,x1+260,q)}" y2="${lerp(y1,200,q)}" stroke="#FFE59A" stroke-width="14" stroke-linecap="round" stroke-dasharray="40 26" stroke-dashoffset="${-t*140}"/>`;}}}
  if(t>=30.8){for(let i=0;i<3;i++){const x0=290+i*40,y0=440+i*20,x1=480+i*160,y1=sy;g+=`<line x1="${x0}" y1="${y0}" x2="${x1}" y2="${y1}" stroke="#FFC531" stroke-width="14" stroke-linecap="round" stroke-dasharray="40 26" stroke-dashoffset="${-t*140}"/><circle cx="${x1}" cy="${y1+30}" r="${50+10*Math.sin(t*8+i)}" fill="#FF5A2E" opacity="${0.35*P(t,31.6,32.3)}"/>`;}}
  g+=thermo(930,900,lerp(0.25,0.95,eio(P(t,32.0,33.4))),'#E8434B');
  if(t<27.2){g+=`<text x="540" y="${900}" text-anchor="middle" font-size="${300*pop(t,24.85)}" font-weight="900" font-family="Inter" fill="#E8434B">!</text>`;}
  g+=penguin(dark>0?lerp(700,700,1):700,sy-100-dark*0+Math.sin(t*3)*4+dark*160,.7,dark*20,t);
  let h=labelAt('↩ YANSITIR','wht',650,560,54,pop(t,29.4)*(1-P(t,30.7,30.85)),-3);
  h+=labelAt('🔥 ISIYI EMER','red',540,1640,56,pop(t,32.0),2)+label('DAHA HIZLI ISINIR','org',330,60,pop(t,32.9),-2);
  return {g,h};
}
function b8(t){
  const shrink=P(t,38.3,39.6);
  let g=`<rect width="1080" height="1920" fill="#BFE9FF"/>`+cloud(850,350,.8);
  g+=mountain(540,1100,1.25,1-0.7*shrink);
  g+=`<rect y="1100" width="1080" height="820" fill="#8CCB6A"/>`;
  const rw=lerp(46,18,shrink);
  const flow=P(t,36.9,37.8);
  let rp=`M560,560 C600,760 420,860 520,1000 S700,1200 560,1320 S360,1500 520,1700 L540,1950`;
  g+=`<path d="${rp}" stroke="#2F8FE0" stroke-width="${rw}" fill="none" stroke-linecap="round" stroke-dasharray="2200" stroke-dashoffset="${2200*(1-flow)}"/>`;
  g+=`<path d="${rp}" stroke="#E3F6FF" stroke-width="5" fill="none" stroke-dasharray="20 40" stroke-dashoffset="${-t*120}" opacity="${flow}"/>`;
  g+=house(250,1250,.6)+house(860,1300,.6,0,'#BFE6FF','#2F7BF0')+house(820,1560,.55,0,'#F6D58A','#4BD37B')+house(240,1600,.55,0,'#fff','#E8434B');
  const pp=pop(t,35.65);
  if(pp>0){[[360,1420,'#C24B3E'],[700,1440,'#FFC531'],[640,1700,'#4BD37B'],[380,1760,'#2F7BF0']].forEach(([x,y,c],i)=>{g+=guy({x,y:y-120*.3,s:.3*pp,legs:true,shirt:c,mouth:shrink>0.3?'flat':'smile',armL:20,armR:20});});}
  let h=label('💧 ~2 MİLYAR İNSAN','blu',330,64,pop(t,35.65),-2);
  return {g,h};
}
function b9(t){
  let g=`<rect width="1080" height="1920" fill="#FFE59A"/>`+rays(540,950,t,'#FFF0BD',1);
  const p=P(t,40.0,43.2);
  g+=hourglass(540,920,1.4*pop(t,39.95),p,Math.sin(t*2)*4);
  let h=label('BİNLERCE YIL ⏳','blk',380,80,pop(t,41.5),-2);
  return {g,h};
}
function b10(t){
  let g=`<rect width="1080" height="1920" fill="#BFE9FF"/>`+sunG(880,330,80,t);
  // glacier cliff
  g+=`<path d="M-20,700 L420,760 L460,900 L430,1060 L470,1250 L-20,1250Z" fill="#fff"/><path d="M300,760 L420,760 L460,900 L430,1060 L470,1250 L340,1250Z" fill="#C6EAFF"/>`;
  const fall=P(t,43.9,44.9);
  const cy=lerp(900,1260,fall*fall), crot=fall*35;
  g+=`<g transform="translate(${lerp(430,560,fall)},${cy}) rotate(${crot})"><path d="M-70,-120 L60,-110 L80,110 L-60,120Z" fill="#fff"/><path d="M20,-115 L60,-110 L80,110 L30,115Z" fill="#C6EAFF"/></g>`;
  const ry=1250;
  g+=seaPath(ry,t,10,'#2F8FE0');
  if(fall>0.9){const s=P(t,44.85,45.6);g+=`<g opacity="${1-s}">${[...Array(10)].map((_,i)=>`<circle cx="${560+Math.cos(i)*120*s}" cy="${ry-Math.abs(Math.sin(i*1.7))*200*s}" r="${14+i%3*6}" fill="#fff"/>`).join('')}</g>`;}
  g+=waterTop(ry,t);
  // mm ruler
  const rr=pop(t,45.85);
  if(rr>0){const lv=P(t,46.5,48.4);g+=`<g transform="translate(780,1060) scale(${rr})"><rect x="-150" y="-260" width="300" height="420" rx="24" fill="#fff" stroke="#14151c" stroke-width="6"/><rect x="-140" y="${100-160*lv}" width="280" height="${50+160*lv}" fill="#2F8FE0" opacity=".85"/>${[0,1,2,3,4,5].map(m=>`<line x1="-150" y1="${100-m*40}" x2="-70" y2="${100-m*40}" stroke="#14151c" stroke-width="6"/><text x="-50" y="${112-m*40}" font-size="34" font-weight="900" font-family="Inter" fill="#14151c">${m} mm</text>`).join('')}</g>`;}
  let h=labelAt('ŞU AN DA ERİYOR','red',540,420,62,pop(t,44.45),-2)+labelAt('📈 HER YIL ~4 mm','org',540,1660,58,pop(t,46.55),2);
  return {g,h};
}
function b11(t){
  let g=`<rect width="1080" height="1920" fill="#9AD8F7"/>`+sunG(860,560,100,t)+seaPath(1200,t,14,'#2F8FE0');
  g+=`<g transform="translate(0,${Math.sin(t*2)*8})"><path d="M300,1190 L780,1190 L740,1260 L340,1260Z" fill="#fff"/><path d="M340,1260 L740,1260 L700,1320 L380,1320Z" fill="#9FD8F5"/>`;
  g+=guy({x:480,y:1190-420*0.6+150*0.6-150*0.6+ (0),s:.6,legs:true,mouth:'smile',armL:20,armR:150});
  g+=penguin(640,1110,.75,Math.sin(t*4)*6,t)+`</g>`;
  g+=waterTop(1200,t);
  let h=label('SIRADAKİ KONU NE OLSUN?','wht',330,58,pop(t,49.5),-2)+label('YORUMLARA YAZ 👇','org',440,80,pop(t,49.95),2);
  return {g,h};
}

/* ---------------- CAPTIONS ---------------- */
let WORDS=[];const HL=new Set(['70','20','Hepsi','İstanbul','İzmir\'in','Adana','Çukurova','yansıtır','ısınır','milyar','binlerce','4']);
function setWords(w){WORDS=w.map(x=>[x[0],x[1],x[2]]);}
