const keyp=(t,K)=>{if(t<=K[0][0])return [K[0][1],K[0][2]];for(let i=1;i<K.length;i++){if(t<=K[i][0]){const p=eio(P(t,K[i-1][0],K[i][0]));return [lerp(K[i-1][1],K[i][1],p),lerp(K[i-1][2],K[i][2],p)];}}const L=K[K.length-1];return [L[1],L[2]];};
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
function donut(x,y,r,p,col,t,txtv,sub){
  const C=2*Math.PI*r;let g=`<g transform="translate(${x},${y})">${shadowE(0,r+30,r*1.1,18,.6)}<circle r="${r}" fill="#fff" opacity=".85"/><circle r="${r}" fill="none" stroke="#E4E9F4" stroke-width="46"/>`;
  g+=`<circle r="${r}" fill="none" stroke="${col}" stroke-width="46" stroke-linecap="butt" stroke-dasharray="${C*p} ${C}" transform="rotate(-90)"/>`;
  g+=`<text y="22" text-anchor="middle" font-size="${r*.62}" font-weight="900" font-family="Inter" fill="#14151c">${txtv}</text><text y="${r+90}" text-anchor="middle" font-size="40" font-weight="900" font-family="Inter" fill="#14151c">${sub}</text></g>`;return g;}
function stamp(x,y,s,txt,col,rot,op=1){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})" opacity="${op}"><rect x="-250" y="-70" width="500" height="140" rx="22" fill="none" stroke="${col}" stroke-width="14"/><text x="0" y="36" text-anchor="middle" font-size="100" font-weight="900" font-family="Inter" fill="${col}">${txt}</text></g>`;}
function emo(x,y,sz,e,op=1,rot=0){return `<text x="${x}" y="${y}" font-size="${sz}" text-anchor="middle" font-family="Noto Color Emoji" opacity="${op}" transform="rotate(${rot} ${x} ${y})">${e}</text>`;}
function confetti(t,t0,n,cx,cy,seed){const p=P(t,t0,t0+1.6);if(p<=0||p>=1)return '';const r=rng(seed);let g='';for(let i=0;i<n;i++){const a=r()*6.28,v=250+r()*500;const x=cx+Math.cos(a)*v*eout(p),y=cy+Math.sin(a)*v*eout(p)+500*p*p;g+=`<rect x="${x}" y="${y}" width="${16+r()*10}" height="${9+r()*8}" rx="2" fill="${['#FFC531','#FF7A12','#fff','#4BD37B','#F4626C'][i%5]}" transform="rotate(${r()*360+p*400} ${x} ${y})" opacity="${1-p*p}"/>`;}return g;}
const BGW=(a,b)=>bgRect(a,b);
const lit1=(i,v=1)=>[0,1,2,3,4].map(k=>k===i?v:0);

function s1(t,lt){
  const k=eio(P(t,0,6));const cam={z:lerp(1.1,1,k),x:0,y:lerp(-30,0,k)};
  let bg=BGW('#DCD3FF','#9D8CF0')+rays(540,950,t*.5,'#fff',.1)+dust(t,22,2,{col:'#fff',a:.5,rmin:5,rmax:16,spd:14});
  const l=pop(t,.9,.5);
  let fg=brain(540,1000,1.5,{lit:[0,0,0,0,0].map((v,i)=>i===0?(.55+.45*Math.sin(t*4))*l:0),face:1,mouth:t>4.7?'o':'smile',seed:1});
  fg+=`<g transform="translate(540,640) scale(${pop(t,1.6,.5)})"><text text-anchor="middle" font-size="230" font-weight="900" font-family="Inter" fill="#fff" stroke="#6A3FD6" stroke-width="14" paint-order="stroke">%10</text></g>`;
  const st=pop(t,4.7,.35);if(st>0)fg+=stamp(540,1250,st*1.1,'EFSANE!','#E53E4A',-10,1);
  let h=label('BEYNİN %10’U','blk',200,96,pop(t,.2),-2)+label('GERÇEK Mİ? 🤔','org',350,92,pop(t,.7),2);
  return {bg,fg,h,cam};
}
function s2(t,lt){
  const T0=6.0,cam={z:lerp(1.04,1,P(t,T0,13.4)),x:0,y:0};
  let bg=BGW('#FFF0C9','#FFC96A')+rays(540,1000,t*.4,'#fff',.1)+dust(t,18,4,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12});
  const a=eio(P(t,7.0,8.6)),b=eio(P(t,10.6,12.4));
  let fg=donut(300,1010,190,.02*a,'#4F8BFF',t,'%2','AĞIRLIK ⚖️')+donut(780,1010,190,.2*b,'#FF7A12',t,'%20','ENERJİ ⚡');
  fg+=brain(300,640,.34,{lit:lit1(0,.8),op:pop(t,6.6,.4)})+brain(780,640,.34,{lit:[1,1,1,1,1].map(v=>v*(.5+.5*Math.sin(t*5))),op:pop(t,9.8,.4)});
  let h=label('BEYİN','blk',200,96,pop(t,6.2),-2)+label('KÜÇÜK AMA ÇOK AÇ 🔋','org',350,70,pop(t,9.0),2);
  return {bg,fg,h,cam};
}
function s3(t,lt){
  const T0=13.4,cam={z:lerp(1.02,1.08,P(t,T0,19.2)),x:0,y:0};
  let bg=BGW('#C9F1FF','#7EC4F2')+dust(t,18,5,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12});
  const tt=t-T0;const lit=[0,1,2,3,4].map(i=>pop(t,14.6+i*.45,.3)*(.65+.35*Math.sin(t*5+i)));
  let fg=brain(540,1000,1.6,{lit});
  // scanner ring sweeping
  const sx=lerp(120,960,(Math.sin(t*1.6)+1)/2);
  fg+=`<g transform="translate(${sx},1000)"><ellipse rx="70" ry="300" fill="none" stroke="#fff" stroke-width="18" opacity=".7"/><ellipse rx="70" ry="300" fill="none" stroke="#2A6FD6" stroke-width="6"/></g>`;
  let h=label('BEYİN GÖRÜNTÜLEME 🧲','blk',200,70,pop(t,13.8),-2)+label('NEREDEYSE HER BÖLGE ÇALIŞIR','org',330,60,pop(t,16.5),2);
  return {bg,fg,h,cam};
}
function s4(t,lt){
  const T0=19.2;
  let bg=BGW('#1A2455','#3C4FA8');
  const r=rng(5);for(let i=0;i<24;i++)bg+=`<circle cx="${r()*1080}" cy="${r()*1700}" r="${2+r()*4}" fill="#fff" opacity="${.3+.7*Math.abs(Math.sin(t*1.5+i))}"/>`;
  bg+=`<circle cx="860" cy="360" r="90" fill="#FFF3C4"/><circle cx="890" cy="340" r="82" fill="#2A3A82"/>`;
  let fg=`<rect x="-40" y="1280" width="1160" height="700" fill="${lg('#5B6BC0','#2F3A80')}"/>`;
  fg+=guy2({x:540,y:1180,s:.0,legs:false});
  fg+=brain(540,860,1.45,{lit:[0,1,2,3,4].map(i=>(.5+.5*Math.sin(t*2.5+i*1.3))),face:1,lid:.8,mouth:'smile',seed:2});
  [[760,560,70,0],[830,480,56,.6],[890,410,44,1.2]].forEach(([x,y,s,o])=>{fg+=`<text x="${x}" y="${y+Math.sin(t*2+o)*10}" font-size="${s}" font-weight="900" font-family="Inter" fill="#fff" opacity="${.9*(.5+.5*Math.sin(t*3+o))}">Z</text>`;});
  fg+=`<rect x="190" y="1220" width="700" height="140" rx="40" fill="${lg('#8FA5FF','#5B6EE0')}"/><rect x="190" y="1220" width="700" height="50" rx="25" fill="#fff" opacity=".25"/>`;
  let h=label('UYURKEN BİLE 😴','blk',200,92,pop(t,19.5),-2)+label('BİRÇOK BÖLGE AKTİF','org',340,76,pop(t,20.6),2);
  return {bg,fg,h,cam:{z:1.04,x:0,y:0}};
}
function s5(t,lt){
  const T0=22.6,cam={z:lerp(1.05,1,P(t,T0,30.4)),x:0,y:0};
  let bg=BGW('#E5FFE9','#94E2B0')+rays(540,1000,t*.4,'#fff',.1)+dust(t,18,6,{col:'#fff',a:.5,rmin:6,rmax:16,spd:12});
  const act=P(t,23.4,25.8);
  const hurt=t>25.6?(t>27.3?(Math.floor((t-27.3)/.9)%3===0?3:Math.floor((t-27.3)/.9)%3===1?4:1):1):-1; // dummy
  const hz=t<25.6?-1:(t<27.3?0:(t<28.3?2:(t<29.3?1:2)));
  let fg=brain(540,950,1.55,{lit:[0,1,2,3,4].map(i=>pop(t,23.6+i*.25,.3)*.85*(hz>=0?0.35:1)),hurt:hz===-1?-1:(hz===0?2:(hz===1?0:0))});
  const IC=[['🧠','PLANLAMA',-300,560,0],['✋','DOKUNMA',300,420,1],['👁️','GÖRME',440,880,2],['👂','İŞİTME',-380,1220,3],['⚖️','DENGE',380,1330,4]];
  IC.forEach(([e,w,dx,dy,i])=>{const q=pop(t,24.0+i*.3,.4);fg+=`<g transform="translate(${540+dx*.55},${dy}) scale(${q})"><circle r="62" fill="#fff" stroke="${LB[i][0]}" stroke-width="10"/><text y="24" text-anchor="middle" font-size="68" font-family="Noto Color Emoji">${e}</text></g>`;});
  if(hz>=0&&t>25.6)fg+=emo(540,1550,0,'',1);
  let h=label('HER BÖLGENİN BİR GÖREVİ VAR','blk',200,62,pop(t,23.0)*(1-P(t,25.5,25.8)),-2);
  if(t>25.6)h=label('ZARAR GÖRÜRSE','red',200,96,pop(t,25.7),-2)+label('İŞLEV BOZULUR ⚠️','org',340,80,pop(t,27.2),2);
  return {bg,fg,h,cam};
}
function s6(t,lt){
  const T0=30.4,cam={z:lerp(1,1.06,P(t,T0,39.5)),x:0,y:0};
  let bg=BGW('#F3E3C3','#D8B887')+dust(t,18,7,{col:'#fff6dc',a:.5,rmin:6,rmax:18,spd:10});
  let fg='';
  const bk=pop(t,31.2,.5);
  fg+=`<g transform="translate(540,960) scale(${bk})">${shadowE(0,330,380,30,.7)}<rect x="-330" y="-300" width="320" height="560" rx="18" fill="#FFFBEF" stroke="#B59B6C" stroke-width="6" transform="rotate(-3 -170 0)"/><rect x="10" y="-300" width="320" height="560" rx="18" fill="#FFF7E2" stroke="#B59B6C" stroke-width="6" transform="rotate(3 170 0)"/>`;
  for(let i=0;i<9;i++)fg+=`<rect x="${-290}" y="${-250+i*52}" width="${i%3==2?150:240}" height="14" rx="7" fill="#B59B6C" opacity=".6" transform="rotate(-3 -170 0)"/><rect x="${50}" y="${-250+i*52}" width="${i%4==3?150:240}" height="14" rx="7" fill="#B59B6C" opacity=".6" transform="rotate(3 170 0)"/>`;
  fg+=`</g>`;
  const q=pop(t,36.0,.4);
  fg+=`<g transform="translate(540,600) scale(${q})"><path d="M-260,-110 L260,-110 Q300,-110 300,-70 L300,70 Q300,110 260,110 L60,110 L20,190 L10,110 L-260,110 Q-300,110 -300,70 L-300,-70 Q-300,-110 -260,-110Z" fill="#fff" stroke="#8A6A30" stroke-width="8"/><text y="26" text-anchor="middle" font-size="76" font-weight="900" font-family="Inter" fill="#8A6A30">“…%10…”</text></g>`;
  fg+=emo(180,1480,150,'❓',pop(t,33.3,.4),-12)+emo(900,1420,130,'❓',pop(t,34.4,.4),12);
  if(t>36.7){const w=pop(t,36.7,.4);fg+=`<g transform="translate(540,1200) scale(${w})"><text text-anchor="middle" font-size="86" font-weight="900" font-family="Inter" fill="#E53E4A">YANLIŞ AKTARILDI</text></g>`;}
  let h=label('PEKİ NEREDEN ÇIKTI? 🧐','blk',200,80,pop(t,30.8),-2)+label('KAYNAĞI BELLİ DEĞİL','org',340,80,pop(t,33.4),2);
  return {bg,fg,h,cam};
}
function s7(t,lt){
  const T0=39.5,cam={z:lerp(1.03,1,P(t,T0,48.3)),x:0,y:0};
  let bg=BGW('#FFE2F0','#FF9CC8')+rays(540,1000,t*.5,'#fff',.1)+dust(t,18,8,{col:'#fff',a:.5,rmin:6,rmax:16,spd:12});
  const T=[[45.0,'📖',[1,1,0,0,0]],[46.2,'🏃',[1,1,0,0,1]],[47.0,'🎵',[0,0,0,1,0]]];
  const ph=t<45.4?0:(t<46.4?1:(t<47.4?2:3));
  const seq=[[1,1,1,0,0],[0,1,0,1,0],[1,0,0,0,1],[1,1,1,1,1]];
  const act=[[0.9,.2,.9,.2,.2],[.3,.9,.3,.3,.9],[.4,.3,.3,.9,.2]];
  const cyc=Math.floor((t-39.8)/1.6)%3;const lit=(t<41.2?[.7,.7,.7,.7,.7]:act[cyc]).map((v,i)=>v*(.85+.15*Math.sin(t*5+i)));
  const emj=['📖','🏃','🎵'][cyc];
  let fg=brain(540,950,1.55,{lit:t>=47.8?[1,1,1,1,1].map(v=>v*(.7+.3*Math.sin(t*5))):lit,face:t>47.8?1:0,mouth:'grin',seed:3});
  if(t>41.2&&t<47.8)fg+=`<g transform="translate(540,470) scale(${pop((t-39.8)%1.6,0,.3)})"><circle r="82" fill="#fff" stroke="#6A3FD6" stroke-width="10"/><text y="30" text-anchor="middle" font-size="90" font-family="Noto Color Emoji">${emj}</text></g>`;
  let h=label('SÜREKLİ ÇALIŞIR 🔄','blk',200,86,pop(t,39.8),-2)+label('İŞE GÖRE DEVREYE GİRER','org',340,66,pop(t,45.4),2);
  return {bg,fg,h,cam};
}
function s8(t,lt){
  let bg=BGW('#7C5CFF','#B68CFF')+rays(540,1000,t,'#fff',.12)+dust(t,30,19,{col:'#F0E8FF',a:.6,rmin:6,rmax:24,spd:30});
  let fg=brain(540,1050,1.5,{lit:[1,1,1,1,1].map((v,i)=>.6+.4*Math.sin(t*4+i)),face:1,mouth:'grin',seed:4,rot:Math.sin(t*3)*2})+confetti(t,48.8,34,540,780,5);
  let h=label('SIRADAKİ EFSANE?','wht',300,70,pop(t,48.6),-2)+label('YORUMLARA YAZ 👇','org',430,92,pop(t,49.4),2);
  return {bg,fg,h,cam:{z:1,x:0,y:0}};
}
SC=[{a:0,b:6.0,f:s1},{a:6.0,b:13.4,f:s2,tr:'whip'},{a:13.4,b:19.2,f:s3,tr:'iris'},{a:19.2,b:22.6,f:s4,tr:'zoom'},{a:22.6,b:30.4,f:s5,tr:'whip'},{a:30.4,b:39.5,f:s6,tr:'wipeup'},{a:39.5,b:48.3,f:s7,tr:'iris'},{a:48.3,b:99,f:s8,tr:'whip'}];
