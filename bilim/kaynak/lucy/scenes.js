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


function cape(x,y,s,t){const w=Math.sin(t*3)*18;return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-210,-110 C-330,${30+w} -360,${170+w} -400,${280+w} C-300,${250-w} -230,${260+w} -150,${200} C-90,${140} -60,60 -40,-60Z" fill="${lg('#FF5A6A','#B81E34')}" stroke="#8C1428" stroke-width="7"/><path d="M-210,-110 C-300,0 -330,100 -360,200" stroke="#fff" stroke-width="8" fill="none" opacity=".35" stroke-linecap="round"/></g>`;}
function s1(t,lt){
  const k=eio(P(t,0,10.6));const cam={z:lerp(1.1,1,k),x:0,y:lerp(-30,0,k)};
  let bg=BGW('#DCD3FF','#8A78EE')+rays(540,950,t*.5,'#fff',.1)+dust(t,22,2,{col:'#fff',a:.5,rmin:5,rmax:16,spd:14});
  const pc=eio(P(t,5.2,7.4));const num=Math.round(lerp(10,100,pc));
  const l=pop(t,.9,.5);
  const lit=[0,1,2,3,4].map((v,i)=>t<5.2?(i===0?(.55+.45*Math.sin(t*4))*l:0):lerp(i===0?.6:0,.9,clamp(pc*1.4-i*.12)));
  const fl=pc>=1?Math.sin(t*3)*14:0;
  let fg='';
  const capeOn=P(t,6.4,7.3);
  if(capeOn>0)fg+=`<g opacity="${capeOn}">`+cape(540,1010+fl-40,1.4,t)+`</g>`;
  if(pc>.9)fg+=glow(540,1000+fl,420,'#FFE27A',.5*pop(t,6.7,.4));
  fg+=brain(540,1010+fl,1.45,{lit,face:1,mouth:t>8.8?'o':(pc>.9?'grin':'smile'),seed:1,rot:t>8.8?Math.sin(t*4)*4:0});
  fg+=`<g transform="translate(540,640) scale(${pop(t,1.6,.5)})"><text text-anchor="middle" font-size="230" font-weight="900" font-family="Inter" fill="#fff" stroke="#6A3FD6" stroke-width="14" paint-order="stroke">%${num}</text></g>`;
  if(pc>.9)for(let i=0;i<7;i++){const a=t*1.5+i*.9;fg+=sparkle(540+Math.cos(a)*400,1000+Math.sin(a*1.2)*330,.6*pop(t,6.7+i*.06),'#FFE27A',.95,t*70);}
  if(t>8.7)fg+=emo(190,930,150,'❓',pop(t,8.8,.4),-12)+emo(900,880,140,'❓',pop(t,9.0,.4),12);
  let h=label('BEYNİN %10’U','blk',200,96,pop(t,.2)*(1-P(t,3.7,3.95)),-2)+label('LUCY FİLMİNDE 🎬','blk',200,86,pop(t,4.0),-2)+label('%100 = SÜPER GÜÇ? 🦸','org',350,76,pop(t,6.6),2);
  if(t>8.7)h=label('GERÇEK OLABİLİR Mİ? 🤔','org',350,76,pop(t,8.8),2)+label('LUCY FİLMİNDE 🎬','blk',200,86,1,-2);
  return {bg,fg,h,cam};
}
function s2(t,lt){
  const T0=10.6,cam={z:lerp(1.04,1,P(t,T0,17.4)),x:0,y:0};
  let bg=BGW('#FFD9D9','#FF8F8F')+rays(540,1000,t*.4,'#fff',.1)+dust(t,18,4,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12});
  const g=P(t,14.2,16.8);
  let fg=brain(540,1050,1.5,{lit:[0,1,2,3,4].map(i=>lerp(.2,.9,clamp(g*1.5-i*.12))),face:1,mouth:t>14.3?'smile':'o',seed:2});
  const st=pop(t,12.7,.35);if(st>0)fg+=stamp(540,700,st*1.1,'EFSANE!','#E53E4A',-8,1);
  let h=label('HAYIR! ❌','red',200,120,pop(t,10.9),-2)+label('BEYİN ZATEN ÇALIŞIYOR 💪','grn',350,70,pop(t,14.4),2);
  return {bg,fg,h,cam};
}
function s3(t,lt){
  const T0=17.4,cam={z:lerp(1.04,1,P(t,T0,25)),x:0,y:0};
  let bg=BGW('#FFF0C9','#FFC96A')+rays(540,1000,t*.4,'#fff',.1)+dust(t,18,4,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12});
  const a=eio(P(t,18.4,20.0)),b=eio(P(t,22.0,23.6));
  let fg=donut(300,1010,190,.02*a,'#4F8BFF',t,'%2','AĞIRLIK ⚖️')+donut(780,1010,190,.2*b,'#FF7A12',t,'%20','ENERJİ ⚡');
  fg+=brain(300,640,.34,{lit:lit1(0,.8),op:pop(t,18.0,.4)})+brain(780,640,.34,{lit:[1,1,1,1,1].map(v=>v*(.5+.5*Math.sin(t*3))),op:pop(t,21.2,.4)});
  let h=label('BEYİN','blk',200,96,pop(t,17.6),-2)+label('KÜÇÜK AMA ÇOK AÇ 🔋','org',350,70,pop(t,21.0),2);
  return {bg,fg,h,cam};
}
function s4(t,lt){
  const T0=25.0,cam={z:lerp(1.02,1.08,P(t,T0,32.2)),x:0,y:0};
  const nt=P(t,30.4,30.9);
  let bg=BGW(mix('#C9F1FF','#1A2455',nt),mix('#7EC4F2','#3C4FA8',nt))+dust(t,18,5,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12});
  const lit=[0,1,2,3,4].map(i=>pop(t,26.0+i*.45,.3)*(.65+.35*Math.sin(t*3+i)));
  let fg=brain(540,1000,1.6,{lit,face:nt>.5?1:0,lid:nt>.5?.8:0,mouth:'smile'});
  const sx=lerp(120,960,(Math.sin(t*1.6)+1)/2);
  if(nt<.5)fg+=`<g transform="translate(${sx},1000)"><ellipse rx="70" ry="300" fill="none" stroke="#fff" stroke-width="18" opacity=".7"/><ellipse rx="70" ry="300" fill="none" stroke="#2A6FD6" stroke-width="6"/></g>`;
  if(nt>.5){[[760,560,70,0],[830,480,56,.6],[890,410,44,1.2]].forEach(([x,y,s,o])=>{fg+=`<text x="${x}" y="${y+Math.sin(t*2+o)*10}" font-size="${s}" font-weight="900" font-family="Inter" fill="#fff" opacity="${.9*(.5+.5*Math.sin(t*2+o))}">Z</text>`;});}
  let h=label('BEYİN GÖRÜNTÜLEME 🧲','blk',200,70,pop(t,25.2)*(1-P(t,30.2,30.5)),-2)+label('NEREDEYSE HER BÖLGE AKTİF','org',330,58,pop(t,27.9)*(1-P(t,30.2,30.5)),2);
  if(t>30.5)h=label('UYURKEN BİLE 😴','blk',200,92,pop(t,30.7),-2);
  return {bg,fg,h,cam};
}
function s5(t,lt){
  const T0=32.2,cam={z:lerp(1.05,1,P(t,T0,40.3)),x:0,y:0};
  let bg=BGW('#E5FFE9','#94E2B0')+rays(540,1000,t*.4,'#fff',.1)+dust(t,18,6,{col:'#fff',a:.5,rmin:6,rmax:16,spd:12});
  let fg=brain(540,1040,1.5,{lit:[0,1,2,3,4].map(i=>pop(t,33.0+i*.3,.3)*.85)});
  const IC=[['👁️',2,34.0,820,740],['🗣️',0,34.45,300,820],['⚖️',4,35.05,800,1240],['🏃',1,35.5,540,700]];
  IC.forEach(([e,i,t0,x,y])=>{const q=pop(t,t0,.4);fg+=`<g transform="translate(${x},${y}) scale(${q})"><circle r="68" fill="#fff" stroke="${LB[i][0]}" stroke-width="10"/><text y="26" text-anchor="middle" font-size="74" font-family="Noto Color Emoji">${e}</text></g>`;});
  [['🦸',350,1380,37.2],['🔮',730,1380,37.85]].forEach(([e,x,y,t0])=>{const q=pop(t,t0,.4);fg+=`<g transform="translate(${x},${y}) scale(${q})"><circle r="74" fill="#fff" stroke="#E53E4A" stroke-width="10"/><text y="28" text-anchor="middle" font-size="80" font-family="Noto Color Emoji" opacity=".7">${e}</text><path d="M-56,-56 L56,56 M56,-56 L-56,56" stroke="#E53E4A" stroke-width="16" stroke-linecap="round"/></g>`;});
  let h=label('HER BÖLGENİN BİR GÖREVİ VAR','blk',200,62,pop(t,32.6)*(1-P(t,36.8,37.1)),-2);
  if(t>37)h=label('UÇMA / TELEKİNEZİ BÖLGESİ YOK ❌','red',200,52,pop(t,37.2),-2);
  return {bg,fg,h,cam};
}
function s6(t,lt){
  const T0=40.3,cam={z:lerp(1.02,1.06,P(t,T0,49.6)),x:0,y:0};
  const warn=P(t,44.0,45.5);
  let bg=BGW(mix('#FFE8C2','#FFB3A3',warn),mix('#FFB06A','#E8505B',warn))+dust(t,18,8,{col:'#fff',a:.5,rmin:6,rmax:16,spd:12});
  const al=pop(t,41.0,.4);
  const lit=[0,1,2,3,4].map(i=>al*(.8+.2*Math.sin(t*2.6+i)));
  let fg=brain(540,1050,1.55,{lit,face:1,mouth:t>45?'worry':'o',seed:5});
  if(t>44.6){const q=pop(t,44.7,.4);fg+=emo(200,760,140,'⚠️',q,-10)+emo(880,720,140,'⚠️',q,10);}
  if(t>46.0){for(let i=0;i<8;i++){const a=t*.9+i*.8;fg+=`<text x="${540+Math.cos(a)*400}" y="${1050+Math.sin(a*1.1)*320}" font-size="84" text-anchor="middle" font-family="Noto Color Emoji" opacity="${.9*pop(t,46.0+i*.05)}">⚡</text>`;}}
  let h=label('HEPSİ AYNI ANDA TAM GÜÇ?','blk',200,66,pop(t,40.6)*(1-P(t,43.6,43.9)),-2);
  if(t>43.8)h=label('SÜPER GÜÇ DEĞİL','red',200,104,pop(t,43.9),-2);
  if(t>48.0)h+=label('NÖBET ⚠️','blk',350,100,pop(t,48.2),2);
  return {bg,fg,h,cam};
}
function s7(t,lt){
  const T0=49.6,cam={z:1.0,x:0,y:0};
  let bg=BGW('#BDEBFF','#7CC4F2')+cloud0(220,380,.6)+cloud0(850,560,.5)+dust(t,16,9,{col:'#fff',a:.5,rmin:6,rmax:16,spd:12});
  const cyc=((t-50.0)%1.7)/1.7;const jump=t>50.0&&t<52.3?Math.sin(Math.PI*Math.min(1,cyc*1.4))*Math.max(0,1-0):0;
  const jy=t>50.0&&t<52.3?-Math.abs(Math.sin(Math.PI*cyc))*260:0;
  let fg=`<rect x="-40" y="1400" width="1160" height="600" fill="${lg('#6FD08C','#2F9F5E')}"/>`;
  fg+=shadowE(540,1400,150*(1+jy/900),20,.7);
  fg+=guy2({x:540,y:1090+jy,s:1.0,legs:true,armL:150,armR:150,mouth:t>51.8?'o':'grin',worry:t>51.8?.8:0,seed:3});
  fg+=brain(540,560,.28,{lit:[1,1,1,1,1].map(v=>v*(.7+.3*Math.sin(t*3))),op:pop(t,50.0,.4)});
  const bx=((t-50)*160)%1400-150;
  fg+=emo(bx,360,120,'🦅',1,0);
  [['🦅','KANAT',52.3,200],['💪','KAS',53.2,540],['🦴','HAFİF KEMİK',54.06,880]].forEach(([e,w,t0,x])=>{const q=pop(t,t0,.4);fg+=`<g transform="translate(${x},800) scale(${q})"><circle r="90" fill="#fff" stroke="#6A3FD6" stroke-width="10"/><text y="30" text-anchor="middle" font-size="90" font-family="Noto Color Emoji">${e}</text></g>`;});
  let h=label('UÇMAK İÇİN BEYİN YETMEZ','blk',200,66,pop(t,49.9),-2)+label('GEREKENLER 👇','org',330,70,pop(t,52.2),2);
  return {bg,fg,h,cam};
}
function cloud0(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})"><circle cx="-80" cy="20" r="70" fill="#fff"/><circle cx="0" cy="-20" r="90" fill="#fff"/><circle cx="90" cy="20" r="70" fill="#fff"/><rect x="-150" y="20" width="300" height="70" rx="35" fill="#fff"/></g>`;}
function s8(t,lt){
  const T0=55.6,cam={z:lerp(1.05,1,P(t,T0,61.8)),x:0,y:0};
  let bg=BGW('#FFF3C9','#FFC95A')+rays(540,1000,t*.5,'#fff',.12)+dust(t,18,10,{col:'#fff',a:.6,rmin:6,rmax:18,spd:12});
  let fg=brain(540,1050,1.5,{lit:[1,1,1,1,1].map((v,i)=>.6+.3*Math.sin(t*3+i)),face:1,mouth:'grin',seed:6});
  ['💡','📚','🎓'].forEach((e,i)=>{const a=t*1.1+i*2.1;const q=pop(t,58.9+i*.25,.4);fg+=`<text x="${540+Math.cos(a)*420}" y="${760+Math.sin(a)*160}" font-size="${120*q}" text-anchor="middle" font-family="Noto Color Emoji">${e}</text>`;});
  let h=label('FİLM EĞLENCELİ AMA BİLİM KURGU 🎬','blk',200,54,pop(t,55.9)*(1-P(t,58.6,58.9)),-2);
  if(t>58.8)h=label('ASIL GÜÇ','blk',200,96,pop(t,58.9),-2)+label('ÖĞRENMEK 📚','org',350,110,pop(t,59.6),2);
  return {bg,fg,h,cam};
}
function s9(t,lt){
  let bg=BGW('#7C5CFF','#B68CFF')+rays(540,1000,t,'#fff',.12)+dust(t,30,19,{col:'#F0E8FF',a:.6,rmin:6,rmax:24,spd:30});
  let fg=brain(540,1050,1.5,{lit:[1,1,1,1,1].map((v,i)=>.6+.4*Math.sin(t*3+i)),face:1,mouth:'grin',seed:4,rot:Math.sin(t*3)*2})+confetti(t,62.2,34,540,780,5);
  let h=label('SIRADAKİ EFSANE?','wht',300,70,pop(t,62.0),-2)+label('YORUMLARA YAZ 👇','org',430,92,pop(t,62.8),2);
  return {bg,fg,h,cam:{z:1,x:0,y:0}};
}
SC=[{a:0,b:10.6,f:s1},{a:10.6,b:17.4,f:s2,tr:'whip'},{a:17.4,b:25.0,f:s3,tr:'iris'},{a:25.0,b:32.2,f:s4,tr:'zoom'},{a:32.2,b:40.3,f:s5,tr:'whip'},{a:40.3,b:49.6,f:s6,tr:'iris'},{a:49.6,b:55.6,f:s7,tr:'wipeup'},{a:55.6,b:61.8,f:s8,tr:'zoom'},{a:61.8,b:99,f:s9,tr:'whip'}];
