const LB=[['#4F8BFF','frontal',-175,-30,125,150],['#3DD68C','parietal',30,-115,135,85],['#A66BFF','occipital',215,-10,85,120],['#FF9A3D','temporal',-20,85,150,62],['#FF5FA2','cerebellum',150,140,100,48]];
function brain(x,y,s,o={}){
  const d=Object.assign({lit:[0,0,0,0,0],face:0,mouth:'smile',op:1,rot:0,seed:0,pulse:1,glowc:null,hurt:-1,lid:0},o);
  const BP='M-270,20 C-290,-120 -180,-200 -40,-200 C100,-210 250,-170 270,-40 C290,60 220,110 160,120 C140,160 60,170 20,140 C-40,170 -150,170 -190,120 C-250,110 -280,80 -270,20Z';
  const cid=id('br');DEFS+=`<clipPath id="${cid}"><path d="${BP}"/></clipPath>`;
  const pu=1+.015*Math.sin(NOW*5+d.seed);
  let g=`<g transform="translate(${x},${y}) rotate(${d.rot}) scale(${s*pu})" opacity="${d.op}">`+shadowE(0,230,300,26,.7);
  // cerebellum
  const cl=d.lit[4];g+=`<ellipse cx="150" cy="140" rx="100" ry="50" fill="${mix('#E9B6C9',LB[4][0],cl)}" stroke="#C0708F" stroke-width="7"/><path d="M80,140 q70,16 140,0 M92,122 q58,14 116,0" stroke="#fff" stroke-width="5" fill="none" opacity=".5"/>`;
  g+=`<path d="M60,170 L90,230 L120,225 L110,150Z" fill="#E7A9BE" stroke="#C0708F" stroke-width="6" stroke-linejoin="round"/>`;
  g+=`<path d="${BP}" fill="${rg('#FFD1DC','#F28BA8',.4,.3,.9)}" stroke="#C0708F" stroke-width="9" stroke-linejoin="round"/>`;
  g+=`<g clip-path="url(#${cid})">`;
  for(let i=0;i<4;i++){const l=d.lit[i],c=LB[i][0];if(l>0.01)g+=`<ellipse cx="${LB[i][2]}" cy="${LB[i][3]}" rx="${LB[i][4]}" ry="${LB[i][5]}" fill="${c}" opacity="${.88*l}"/>`+glow(LB[i][2],LB[i][3],150,c,.5*l);}
  if(d.hurt>=0)g+=`<ellipse cx="${LB[d.hurt][2]}" cy="${LB[d.hurt][3]}" rx="${LB[d.hurt][4]*.9}" ry="${LB[d.hurt][5]*.9}" fill="#C92E3E" opacity=".75"/>`;
  g+=`<g stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".5"><path d="M-220,-30 q40,-60 90,-10 t90,-20 t90,10 t90,-10"/><path d="M-230,40 q40,-50 90,0 t90,0 t90,10 t90,-10"/><path d="M-180,-110 q50,-40 100,0 t100,-10 t100,20"/><path d="M-150,100 q50,-40 100,0 t100,10 t80,-10"/><path d="M0,-170 q-30,60 10,110 q30,40 -10,90"/></g>`;
  g+=`<path d="M-230,-80 C-200,-150 -100,-175 -20,-170" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".5"/>`;
  g+=`</g>`;
  if(d.face){const bl=(1-.9*blinkAmt(d.seed+2))*(1-d.lid*.8);
    [-120,-30].forEach(ex=>{g+=`<g transform="translate(${ex-20},30)"><ellipse rx="26" ry="${29*bl}" fill="url(#eyeWhite)" stroke="#8C3350" stroke-width="4"/><ellipse cx="2" cy="3" rx="13" ry="${15*bl}" fill="url(#irisG)"/><circle cx="7" cy="-3" r="4.5" fill="#fff"/></g>`;});
    const m=d.mouth;
    if(m==='smile')g+=`<path d="M-120,78 Q-72,116 -26,78" stroke="#8C2742" stroke-width="9" fill="none" stroke-linecap="round"/>`;
    else if(m==='grin')g+=`<path d="M-126,72 Q-76,128 -22,72Z" fill="#8C2742" stroke="#8C2742" stroke-width="7" stroke-linejoin="round"/>`;
    else if(m==='o')g+=`<ellipse cx="-74" cy="92" rx="18" ry="22" fill="#8C2742"/>`;
    g+=`<ellipse cx="-150" cy="70" rx="24" ry="14" fill="url(#blushG)"/><ellipse cx="0" cy="70" rx="24" ry="14" fill="url(#blushG)"/>`;}
  return g+`</g>`;}
const keyp=(t,K)=>{if(t<=K[0][0])return [K[0][1],K[0][2]];for(let i=1;i<K.length;i++){if(t<=K[i][0]){const p=eio(P(t,K[i-1][0],K[i][0]));return [lerp(K[i-1][1],K[i][1],p),lerp(K[i-1][2],K[i][2],p)];}}const L=K[K.length-1];return [L[1],L[2]];};
const emo=(x,y,sz,e,op=1,rot=0)=>`<text x="${x}" y="${y}" font-size="${sz}" text-anchor="middle" font-family="Noto Color Emoji" opacity="${op}" transform="rotate(${rot} ${x} ${y})">${e}</text>`;
const BGW=(a,b)=>bgRect(a,b);
function confetti(t,t0,n,cx,cy,seed){const p=P(t,t0,t0+1.6);if(p<=0||p>=1)return '';const r=rng(seed);let g='';for(let i=0;i<n;i++){const a=r()*6.28,v=250+r()*500;const x=cx+Math.cos(a)*v*eout(p),y=cy+Math.sin(a)*v*eout(p)+500*p*p;g+=`<rect x="${x}" y="${y}" width="${16+r()*10}" height="${9+r()*8}" rx="2" fill="${['#FFC531','#FF7A12','#fff','#4BD37B','#F4626C'][i%5]}" transform="rotate(${r()*360+p*400} ${x} ${y})" opacity="${1-p*p}"/>`;}return g;}
/* glossy cute face centered at 0,0 (local) */
function cf(mouth='smile',o={}){const d=Object.assign({dx:0,dy:0,lid:0,seed:0,sc:1,blush:1,er:20},o);const bl=(1-.9*blinkAmt(d.seed+1))*(1-d.lid*.85);let g=`<g transform="scale(${d.sc})">`;
  [-34,34].forEach(ex=>{g+=`<g transform="translate(${ex},-6)"><ellipse rx="${d.er}" ry="${d.er*1.1*bl}" fill="url(#eyeWhite)" stroke="#00000033" stroke-width="3"/><ellipse cx="${d.dx*6}" cy="${d.dy*6+2}" rx="${d.er*.5}" ry="${d.er*.55*bl}" fill="url(#irisG)"/><circle cx="${d.dx*6+4}" cy="${d.dy*6-3}" r="4" fill="#fff"/></g>`;});
  if(d.blush)g+=`<ellipse cx="-62" cy="22" rx="16" ry="10" fill="url(#blushG)"/><ellipse cx="62" cy="22" rx="16" ry="10" fill="url(#blushG)"/>`;
  const S='#5A1A2E';
  if(mouth==='smile')g+=`<path d="M-20,28 Q0,46 20,28" stroke="${S}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
  else if(mouth==='o')g+=`<ellipse cy="38" rx="12" ry="15" fill="${S}"/>`;
  else if(mouth==='worry')g+=`<path d="M-20,42 Q0,26 20,42" stroke="${S}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
  else if(mouth==='grin')g+=`<path d="M-26,24 Q0,64 26,24Z" fill="${S}"/>`;
  else if(mouth==='sleep')g+=`<path d="M-34,-6 Q-34,6 -34,-6" /><path d="M-48,-4 Q-34,8 -20,-4 M20,-4 Q34,8 48,-4" stroke="#00000066" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cy="38" rx="9" ry="7" fill="${S}"/>`;
  return g+`</g>`;}
const gloss=(rx,ry,x=-.3,y=-.4,op=.5)=>`<ellipse cx="${rx*x}" cy="${ry*y}" rx="${rx*.38}" ry="${ry*.2}" fill="#fff" opacity="${op}" transform="rotate(-25 ${rx*x} ${ry*y})"/>`;
function heart(x,y,s,beat,mouth='smile',o={}){const b=1+.12*beat;return `<g transform="translate(${x},${y}) scale(${s*b})">${shadowE(0,100,100,14,.6)}<path d="M0,80 C-150,-10 -105,-115 0,-52 C105,-115 150,-10 0,80Z" fill="${rg('#FF8A9A','#C81E3A',.4,.3,.9)}" stroke="#8C1228" stroke-width="7"/>${gloss(110,100,-.5,-.55,.55)}<g transform="translate(0,-8)">${cf(mouth,o)}</g></g>`;}
function lungs(x,y,s,inf,mouth='smile',o={}){const k=1+.1*inf;const L=`M-14,-130 C-120,-120 -165,60 -125,135 C-95,175 -30,150 -14,100Z`;
  return `<g transform="translate(${x},${y}) scale(${s})"><g transform="scale(${k})">${shadowE(0,160,150,14,.5)}<rect x="-12" y="-170" width="24" height="80" rx="10" fill="#E8A0B0" stroke="#B5546B" stroke-width="5"/><path d="${L}" fill="${rg('#FFB6C6','#E2587B',.4,.3,.9)}" stroke="#A8365A" stroke-width="7"/><path d="${L}" transform="scale(-1,1)" fill="${rg('#FFB6C6','#E2587B',.6,.3,.9)}" stroke="#A8365A" stroke-width="7"/><g transform="translate(0,20) scale(.75)">${cf(mouth,o)}</g></g></g>`;}
function kidney(x,y,s,rot,mouth='smile',charge=0,o={}){const K='M-30,-90 C60,-110 115,-40 95,40 C80,105 10,115 -12,72 C-24,50 -6,30 -16,8 C-32,-18 -66,-30 -30,-90Z';
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})">${shadowE(0,130,120,16,.6)}<path d="${K}" fill="${rg('#E87878','#9C2C3C',.4,.3,.9)}" stroke="#6E1626" stroke-width="7"/><path d="M-62,-98 C-30,-165 55,-165 90,-98 C40,-78 0,-80 -62,-98Z" fill="${rg('#FFE27A','#FF9F1C',.4,.3,.9)}" stroke="#B36A00" stroke-width="7"/>${charge>0?glow(14,-125,90*charge,'#FFE27A',.7):''}<g transform="translate(34,30) scale(.8)">${cf(mouth,o)}</g></g>`;}
function stomach(x,y,s,mouth,o={}){const K='M-60,-110 C-20,-145 60,-125 82,-60 C112,0 92,102 22,132 C-52,152 -112,100 -92,30 C-82,-10 -62,-30 -60,-110Z';
  return `<g transform="translate(${x},${y}) scale(${s})">${shadowE(0,160,130,16,.6)}<path d="${K}" fill="${rg('#FFD0A0','#E8884C',.4,.3,.9)}" stroke="#A8541C" stroke-width="7"/>${gloss(100,120,-.4,-.5,.45)}<g transform="translate(6,20) scale(.9)">${cf(mouth,o)}</g></g>`;}
function bolt(x,y,s,rot=0,col='#FFD21E'){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><path d="M10,-60 L-34,6 L-4,6 L-16,60 L34,-12 L2,-12Z" fill="${col}" stroke="#B37A00" stroke-width="6" stroke-linejoin="round"/></g>`;}
function ballm(x,y,r,col,op=1){return `<g opacity="${op}"><circle cx="${x}" cy="${y}" r="${r}" fill="${rg(lighten(col,.5),col,.35,.3,.8)}" stroke="${darken(col,.3)}" stroke-width="${r*.12}"/><circle cx="${x-r*.35}" cy="${y-r*.4}" r="${r*.22}" fill="#fff" opacity=".8"/></g>`;}
function siren(x,y,s,t,on=1){return `<g transform="translate(${x},${y}) scale(${s})">${on?glow(0,-40,220,'#FF3B30',.5*(.6+.4*Math.sin(t*8))):''}<rect x="-60" y="0" width="120" height="30" rx="8" fill="#555"/><path d="M-50,0 Q-50,-90 0,-90 Q50,-90 50,0Z" fill="${rg('#FF8A80','#D32F2F',.4,.3,.8)}" stroke="#7F1010" stroke-width="6"/>${on?`<g transform="translate(0,-30) rotate(${t*300})" opacity=".6"><path d="M0,0 L-160,-30 L-160,30Z" fill="#fff"/></g>`:''}</g>`;}
function card(x,y,w,h,col='#fff',op=.92){return `<g>${shadowE(x,y+h/2+16,w*.5,20,.6)}<rect x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}" rx="40" fill="${col}" opacity="${op}" stroke="#ffffff" stroke-width="6"/></g>`;}
function pill(x,y,txt,col,fs=40,op=1){const w=txt.length*fs*.62+50;return `<g opacity="${op}"><rect x="${x-w/2}" y="${y-fs*.85}" width="${w}" height="${fs*1.7}" rx="${fs*.85}" fill="${col}" stroke="#fff" stroke-width="5"/><text x="${x}" y="${y+fs*.35}" text-anchor="middle" font-size="${fs}" font-weight="900" font-family="Inter" fill="#fff">${txt}</text></g>`;}

function s1(t,lt){
  const k=eio(P(t,0,5.7));const cam={z:lerp(1.1,1,k),x:0,y:0};
  let bg=BGW('#FFE27A','#FF9F43')+rays(540,950,t*.6,'#fff',.14)+dust(t,22,2,{col:'#fff',a:.5,rmin:5,rmax:16,spd:14});
  const al=t>2.4;
  let fg=siren(160,520,.9,t,al);
  const [tx,ty]=keyp(t,[[2.2,1250,1180],[3.0,830,1080]]);
  fg+=guy2({x:420,y:980,s:1.0,legs:true,worry:al?.9:0,sweat:al?.8:0,armL:al?140:14,armR:al?140:14,mouth:al?'o':'smile',lift:al?.6:0,seed:1,eyeDx:al?.8:0});
  if(t>2.2)fg+=emo(tx,ty+Math.sin(t*6)*5,320*pop(t,2.2,.3),'🐯',1,-6);
  if(t>2.8)fg+=emo(300,640,140,'❗',pop(t,2.9,.3),-10)+emo(560,610,120,'❗',pop(t,3.1,.3),12);
  let h=label('STRES NEDİR? 😰','blk',200,100,pop(t,.2),-2)+label('ALARM SİSTEMİ 🚨','org',350,92,pop(t,4.2),2);
  return {bg,fg,h,cam};
}
function s2(t,lt){
  const T0=5.7,k=P(t,T0,11.9);const cam={z:lerp(1.0,1.06,eio(k)),x:0,y:0};
  let bg=BGW('#1B2A6B','#4A68E0')+dust(t,26,3,{col:'#CFE0FF',a:.5,rmin:5,rmax:16,spd:14});
  let fg=brain(540,1000,1.6,{lit:[0,0,0,0,0]});
  const ax=540-80,ay=1000+75,hx=540+100,hy=1000+55;
  const aw=P(t,6.9,9.8);
  fg+=glow(ax,ay,120*pop(t,6.9,.4),'#FF3B30',.8);
  for(let i=0;i<3;i++){const q=((t*1.1+i/3)%1);if(t>7.4&&t<10.8)fg+=`<circle cx="${ax}" cy="${ay}" r="${30+q*220}" fill="none" stroke="#FF3B30" stroke-width="${10*(1-q)}" opacity="${.8*(1-q)}"/>`;}
  fg+=`<g transform="translate(${ax},${ay}) scale(${.85*pop(t,6.9,.4)})"><circle r="64" fill="${rg('#FF9A8A','#E02A2A',.4,.3,.9)}" stroke="#7F1010" stroke-width="8"/><g transform="scale(.9)">${cf(t>9?'o':'worry')}</g></g>`;
  const hp=pop(t,9.7,.4);
  fg+=`<g transform="translate(${hx},${hy}) scale(${.8*hp})"><circle r="60" fill="${rg('#FFD28A','#FF8A00',.4,.3,.9)}" stroke="#8A4A00" stroke-width="8"/><g transform="scale(.85)">${cf(t>10.6?'o':'smile')}</g></g>`;
  const sp=P(t,10.2,11.3);if(sp>0&&sp<1){const px=lerp(ax,hx,sp),py=lerp(ay,hy,sp);fg+=bolt(px,py-30,.5,0)+`<path d="M${ax},${ay} L${px},${py}" stroke="#FFD21E" stroke-width="10" stroke-linecap="round" opacity=".8"/>`;}
  fg+=pill(250,840,'AMİGDALA','#E02A2A',44,pop(t,7.0,.3))+pill(820,800,'HİPOTALAMUS','#FF8A00',44,pop(t,9.8,.3));
  fg+=siren(930,560,.5,t,t>10.4);
  let h=label('ALARM BEYİNDE BAŞLAR 🧠','blk',200,62,pop(t,6.0),-2);
  return {bg,fg,h,cam};
}
function s3(t,lt){
  const T0=11.9,k=P(t,T0,19.0);const cam={z:lerp(1.02,1.1,k),x:0,y:0};
  let bg=BGW('#FFD6D6','#FF8FA0')+rays(540,1000,t*.4,'#fff',.1)+dust(t,18,4,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12});
  let fg='';
  // nerve from top
  const sg=P(t,13.0,14.6);
  fg+=`<path d="M540,330 L540,520 L330,720 M540,520 L750,720" stroke="#6A8CFF" stroke-width="16" fill="none" stroke-linecap="round" opacity=".5"/>`;
  if(sg>0&&sg<1){const [px,py]=sg<.45?[540,lerp(330,520,sg/.45)]:[lerp(540,330,(sg-.45)/.55),lerp(520,720,(sg-.45)/.55)];fg+=bolt(px,py,.5,0,'#6A8CFF');const [px2,py2]=sg<.45?[540,lerp(330,520,sg/.45)]:[lerp(540,750,(sg-.45)/.55),lerp(520,720,(sg-.45)/.55)];fg+=bolt(px2,py2,.5,0,'#6A8CFF');}
  const ch=P(t,15.8,17.4);
  fg+=kidney(300,920,1.55,12,ch>0?'o':'smile',ch,{seed:1})+kidney(780,920,1.55,-12,ch>0?'o':'smile',ch,{seed:2}).replace('scale(1.55)','scale(-1.55,1.55)');
  // vessels
  fg+=`<path d="M300,1180 C300,1320 540,1320 540,1480 M780,1180 C780,1320 540,1320 540,1480 L540,1700" stroke="#C81E3A" stroke-width="40" fill="none" stroke-linecap="round" opacity=".9"/><path d="M300,1180 C300,1320 540,1320 540,1480 M780,1180 C780,1320 540,1320 540,1480 L540,1700" stroke="#FF7A8A" stroke-width="14" fill="none" stroke-linecap="round" opacity=".7"/>`;
  const fl=P(t,17.1,19.0);
  if(fl>0)for(let i=0;i<6;i++){const q=((fl*1.6+i/6)%1);const side=i%2?780:300;const y=lerp(1180,1560,q);const x=side+(540-side)*Math.pow(q,1.5);fg+=bolt(x,y,.42,0);}
  let h=label('SİNYAL ➜ BÖBREKÜSTÜ BEZLERİ','blk',200,56,pop(t,13.0),-2)+label('ADRENALİN SALGILANIR ⚡','org',340,70,pop(t,17.1),2);
  return {bg,fg,h,cam};
}
function s4(t,lt){
  const T0=19.0,k=P(t,T0,24.3);const cam={z:lerp(1.03,1,k),x:0,y:0};
  let bg=BGW('#EBD9FF','#A57CFF')+rays(540,1000,t*.4,'#fff',.1)+dust(t,18,5,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12});
  let fg='';
  const C=[[290,640,19.3],[790,640,20.3],[290,1180,21.4],[790,1180,22.4]];
  C.forEach(([x,y,t0])=>{const q=pop(t,t0,.4);fg+=`<g transform="translate(${x},${y}) scale(${q}) translate(${-x},${-y})">${card(x,y,440,470)}</g>`;});
  const hb=Math.max(0,Math.sin(t*14));
  if(t>19.3)fg+=heart(290,650,1.0,hb,'o',{seed:1})+`<text x="290" y="840" text-anchor="middle" font-size="54" font-weight="900" font-family="Inter" fill="#C81E3A">${Math.round(lerp(70,150,P(t,19.7,21.5)))} BPM</text>`;
  if(t>20.3)fg+=lungs(790,660,1.0,Math.max(0,Math.sin(t*10)),'o',{seed:2});
  if(t>20.3)fg+=`<text x="790" y="840" text-anchor="middle" font-size="46" font-weight="900" font-family="Inter" fill="#E2587B">SIK NEFES</text>`;
  if(t>21.4)fg+=emo(290+Math.sin(t*40)*4,1230,200*pop(t,21.4,.4),'💪')+`<text x="290" y="1380" text-anchor="middle" font-size="46" font-weight="900" font-family="Inter" fill="#6A3FD6">KAS GERGİN</text>`;
  if(t>22.4){const pu=lerp(18,48,P(t,22.6,23.4));fg+=`<g transform="translate(790,1200)"><ellipse rx="120" ry="82" fill="#fff" stroke="#6A3FD6" stroke-width="7"/><circle r="64" fill="${rg('#7FD6FF','#2A7AD6',.4,.3,.9)}"/><circle r="${pu}" fill="#14151c"/><circle cx="-14" cy="-16" r="12" fill="#fff"/></g><text x="790" y="1380" text-anchor="middle" font-size="36" font-weight="900" font-family="Inter" fill="#6A3FD6">GÖZBEBEĞİ BÜYÜR</text>`;}
  let h=label('VÜCUT HAZIRLANIR 💥','blk',200,86,pop(t,19.1),-2);
  return {bg,fg,h,cam};
}
function s5(t,lt){
  const T0=24.3,k=P(t,T0,30.3);const cam={z:lerp(1.04,1,k),x:0,y:0};
  let bg=BGW('#D5FFEA','#86E3B6')+dust(t,18,6,{col:'#fff',a:.5,rmin:6,rmax:16,spd:12});
  const slow=P(t,25.0,26.4);
  let fg=stomach(540,1000,2.1,slow>.5?'sleep':'smile',{seed:3,lid:slow*.5});
  fg=fg.replace(/<g transform="translate\(540,1000\) scale\(1.35\)">/,`<g transform="translate(540,1000) scale(${2.1*(1+.02*Math.sin(t*(2-slow*1.6)))})">`);
  if(slow>.5)[[760,700,60,0],[830,620,46,.6],[880,550,36,1.2]].forEach(([x,y,s,o])=>{fg+=`<text x="${x}" y="${y+Math.sin(t*2+o)*8}" font-size="${s}" font-weight="900" font-family="Inter" fill="#2A8A5E" opacity="${.5+.5*Math.sin(t*2+o)}">Z</text>`;});
  fg+=emo(200,1180,150,'🍔',pop(t,26.6,.4),-8);
  if(t>26.9){const q=P(t,26.9,29.6);fg+=emo(lerp(1100,-100,q),520,180,'🐯',1,-6)+emo(lerp(1300,100,q),520,150,'🏃',1,0);}
  let h=label('SİNDİRİM YAVAŞLAR 🐌','blk',200,80,pop(t,24.6),-2)+label('YEMEK SIRASI DEĞİL!','org',340,76,pop(t,28.2),2);
  return {bg,fg,h,cam};
}
function s6(t,lt){
  const T0=30.3,k=P(t,T0,37.5);const cam={z:lerp(1.03,1,k),x:0,y:0};
  let bg=BGW('#D8F0FF','#7EBFFF')+dust(t,18,7,{col:'#fff',a:.5,rmin:6,rmax:16,spd:12});
  let fg=card(540,900,920,760);
  const X0=130,X1=950,Y0=1160,YT=640;
  fg+=`<path d="M${X0},${YT-40} L${X0},${Y0} L${X1},${Y0}" stroke="#2A2F55" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  const ad=x=>{const u=(x-X0)/(X1-X0);return Y0-(YT*0+ (Y0-YT))*Math.min(1,u<.1?0:Math.exp(-(u-.12)*5)*(1-Math.exp(-(u-.1)*60)))*.95;};
  const co=x=>{const u=(x-X0)/(X1-X0);return Y0-(Y0-YT)*.9*(1-Math.exp(-Math.max(0,u-.28)*5));};
  const pg=P(t,31.0,36.2);const xm=X0+(X1-X0)*pg;
  const path=(f,col)=>{let d='';for(let x=X0;x<=xm;x+=8)d+=(x===X0?'M':'L')+x+','+f(x).toFixed(1);return d?`<path d="${d}" stroke="${col}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`:'';};
  fg+=path(ad,'#FFB400')+path(co,'#2A6FD6');
  fg+=pill(330,760,'⚡ ADRENALİN','#FF9F1C',38,pop(t,31.0,.3))+pill(720,1010-30,'💧 KORTİZOL','#2A6FD6',38,pop(t,33.0,.3));
  fg+=`<text x="540" y="1260" text-anchor="middle" font-size="40" font-weight="900" font-family="Inter" fill="#2A2F55">ZAMAN ➜</text>`;
  if(t>34.5)for(let i=0;i<5;i++){const q=((t*.8+i/5)%1);fg+=emo(180+i*180,1360-q*20,70,'🍬',pop(t,34.5+i*.1,.3)*(1-q*.4));}
  let h=label('2. DALGA: KORTİZOL 🌊','blk',200,80,pop(t,31.4),-2)+label('KAN ŞEKERİ ↑ = ENERJİ','org',340,66,pop(t,34.6),2);
  return {bg,fg,h,cam};
}
function s7(t,lt){
  const T0=37.5,k=P(t,T0,43.6);const cam={z:lerp(1.03,1.0,k),x:0,y:0};
  let bg=BGW('#FFF3C9','#FFC95A')+rays(540,950,t*.5,'#fff',.12)+dust(t,18,8,{col:'#fff',a:.6,rmin:6,rmax:18,spd:12});
  let fg=`<g transform="translate(540,830) rotate(${t*20})" opacity=".8">`+[300,220,140].map((r,i)=>`<circle r="${r}" fill="none" stroke="${i%2?'#fff':'#FF5A4A'}" stroke-width="34"/>`).join('')+`<circle r="60" fill="#FF5A4A"/></g>`;
  fg+=guy2({x:540,y:1020,s:.95,legs:true,mouth:'smile',eyeDx:0,armL:30,armR:30,lift:.3,seed:2});
  if(t>40.0)fg+=emo(180,1260,150,'📝',pop(t,40.1,.4),-8)+emo(900,1260,150,'⏱️',pop(t,40.8,.4),8);
  if(t>41.7)for(let i=0;i<6;i++){const a=t*1.5+i;fg+=sparkle(540+Math.cos(a)*330,820+Math.sin(a)*240,.5*pop(t,41.7+i*.05),'#fff',.9,t*60);}
  let h=label('KISA STRES = YARARLI 💪','blk',200,76,pop(t,37.9),-2)+label('UYANIK ve ODAKLI 🎯','org',340,76,pop(t,41.6),2);
  return {bg,fg,h,cam};
}
function s8(t,lt){
  const T0=43.6,k=P(t,T0,51.8);const cam={z:lerp(1.02,1.0,k),x:0,y:0};
  const worse=P(t,44.3,46.4);
  let bg=BGW(mix('#FFE2D6','#C9AEB8',worse),mix('#FFB09A','#7A6A8A',worse))+dust(t,16,9,{col:'#fff',a:.4,rmin:6,rmax:16,spd:12});
  let fg=card(540,470,900,200,'#fff',.92);
  fg+=`<text x="540" y="430" text-anchor="middle" font-size="46" font-weight="900" font-family="Inter" fill="#2A2F55">💧 KORTİZOL</text><rect x="140" y="470" width="800" height="50" rx="25" fill="#E4E9F4"/><rect x="140" y="470" width="${800*(.35+.6*worse*(.95+.05*Math.sin(t*3)))}" height="50" rx="25" fill="${lg('#FF8A5A','#E02A2A',0,0,1,0)}"/>`;
  const R=[[790,'😴','UYKU',47.7,-1],[1090,'🛡️','BAĞIŞIKLIK',48.65,-1],[1390,'🩸','TANSİYON',49.9,1]];
  R.forEach(([y,e,w,t0,dir])=>{const q=pop(t,t0,.4);const lv=dir<0?lerp(.85,.25,P(t,t0,t0+1.4)):lerp(.35,.92,P(t,t0,t0+1.4));
    fg+=`<g transform="translate(540,${y}) scale(${q}) translate(-540,${-y})">${card(540,y,900,230)}<text x="190" y="${y+34}" text-anchor="middle" font-size="110" font-family="Noto Color Emoji">${e}</text><text x="640" y="${y-30}" text-anchor="middle" font-size="46" font-weight="900" font-family="Inter" fill="#2A2F55">${w} ${dir<0?'⬇':'⬆'}</text><rect x="330" y="${y+10}" width="560" height="44" rx="22" fill="#E4E9F4"/><rect x="330" y="${y+10}" width="${560*lv}" height="44" rx="22" fill="${dir<0?'#E8505B':'#E8505B'}"/></g>`;});
  let h=label('SORUN: UZUN SÜREN STRES ⏳','blk',200,62,pop(t,43.9),-2);
  return {bg,fg,h,cam};
}
function s9(t,lt){
  const T0=51.8,k=P(t,T0,57.4);const cam={z:lerp(1.03,1,k),x:0,y:0};
  let bg=BGW('#C9FFF0','#6CD9C4')+rays(540,1000,t*.3,'#fff',.1)+dust(t,18,10,{col:'#fff',a:.6,rmin:6,rmax:18,spd:10});
  const br=(Math.sin((t-52)*1.3)+1)/2;
  let fg=`<circle cx="540" cy="900" r="${200+170*br}" fill="#fff" opacity=".35"/><circle cx="540" cy="900" r="${150+110*br}" fill="#fff" opacity=".4"/>`;
  fg+=guy2({x:540,y:1000,s:.85,legs:true,mouth:'smile',lid:.7,armL:20,armR:20,lift:.2,seed:4,breath:3});
  fg+=`<text x="540" y="560" text-anchor="middle" font-size="90" font-weight="900" font-family="Inter" fill="#fff" stroke="#0E8F7A" stroke-width="10" paint-order="stroke">${Math.cos((t-52)*1.3)<0?'VER…':'AL…'}</text>`;
  [['🌬️',200,52.6],['🏃',540,53.8],['😴',880,54.9]].forEach(([e,x,t0])=>{const q=pop(t,t0,.4);fg+=`<g transform="translate(${x},1340) scale(${q})"><circle r="95" fill="#fff" stroke="#0E8F7A" stroke-width="10"/><text y="32" text-anchor="middle" font-size="100" font-family="Noto Color Emoji">${e}</text></g>`;});
  let h=label('ALARMI SAKİNLEŞTİR 🕊️','blk',200,80,pop(t,52.0),-2)+label('NEFES • HAREKET • UYKU','org',330,56,pop(t,55.2),2);
  return {bg,fg,h,cam};
}
function s10(t,lt){
  let bg=BGW('#4F8BFF','#8EC5FF')+rays(540,1000,t,'#fff',.12)+dust(t,30,19,{col:'#E8F4FF',a:.6,rmin:6,rmax:24,spd:30});
  let fg=guy2({x:540,y:1000,s:.95,legs:true,mouth:'grin',armL:t>61?150:14,armR:t>61?150:14,lift:.5,seed:5})+emo(860,760,170,'🩺',pop(t,58.2,.4),10)+confetti(t,61.8,34,540,780,5);
  let h=label('UZUN SÜRERSE UZMANA DANIŞ 🩺','blk',200,56,pop(t,58.3)*(1-P(t,61.4,61.7)),-2);
  if(t>61.6)h=label('SIRADAKİ KONU?','wht',300,70,pop(t,61.7),-2)+label('YORUMLARA YAZ 👇','org',430,92,pop(t,62.6),2);
  return {bg,fg,h,cam:{z:1,x:0,y:0}};
}
SC=[{a:0,b:5.7,f:s1},{a:5.7,b:11.9,f:s2,tr:'whip'},{a:11.9,b:19.0,f:s3,tr:'iris'},{a:19.0,b:24.3,f:s4,tr:'zoom'},{a:24.3,b:30.3,f:s5,tr:'whip'},{a:30.3,b:37.5,f:s6,tr:'wipeup'},{a:37.5,b:43.6,f:s7,tr:'iris'},{a:43.6,b:51.8,f:s8,tr:'zoom'},{a:51.8,b:57.4,f:s9,tr:'iris'},{a:57.4,b:99,f:s10,tr:'whip'}];
