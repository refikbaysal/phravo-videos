/* ===== PROPS ===== */
const keyp=(t,K)=>{if(t<=K[0][0])return [K[0][1],K[0][2]];for(let i=1;i<K.length;i++){if(t<=K[i][0]){const p=eio(P(t,K[i-1][0],K[i][0]));return [lerp(K[i-1][1],K[i][1],p),lerp(K[i-1][2],K[i][2],p)];}}const L=K[K.length-1];return [L[1],L[2]];};
const TC={sweet:'#FF3E8E',salty:'#FFC81E',sour:'#5BD04F',bitter:'#8A5CFF',umami:'#FF8A2B'};
const TK=['sweet','salty','sour','bitter','umami'];
const TTR={sweet:'TATLI',salty:'TUZLU',sour:'EKŞİ',bitter:'ACI',umami:'UMAMİ'};
function tongue(x,y,s,o={}){
  const d=Object.assign({map:0,dots:0,face:0,mouth:'smile',rot:0,op:1,seed:0,lid:0,hot:null,blink:1,eyeDy:0},o);
  const PT='M-190,-300 C-235,-100 -205,150 -112,290 C-62,362 62,362 112,290 C205,150 235,-100 190,-300 Z';
  const cid=id('tg');DEFS+=`<clipPath id="${cid}"><path d="${PT}"/></clipPath>`;
  let g=`<g transform="translate(${x},${y}) rotate(${d.rot}) scale(${s})" opacity="${d.op}">`+shadowE(0,372,240,30,.7);
  g+=`<path d="${PT}" fill="${rg('#FFB0B0','#E4647C',.4,.32,.9)}" stroke="#C04865" stroke-width="9" stroke-linejoin="round"/>`;
  g+=`<g clip-path="url(#${cid})">`;
  const r=rng(7);for(let i=0;i<90;i++){const a=(r()-.5)*400,b=-290+r()*640;g+=`<circle cx="${a.toFixed(0)}" cy="${b.toFixed(0)}" r="${3+r()*5}" fill="#FFC9C9" opacity=".55"/>`;}
  g+=`<path d="M0,-290 Q-8,0 0,300" stroke="#C04865" stroke-width="9" fill="none" opacity=".3"/>`;
  if(d.map>0){const m=d.map,Z=[['sweet',0,265,125,95],['salty',-150,100,62,135],['salty',150,100,62,135],['sour',-165,-70,56,105],['sour',165,-70,56,105],['bitter',0,-235,150,85]];
    Z.forEach(([k,cx,cy,rx,ry],i)=>{const q=P(m,i*.08,.45+i*.08);g+=`<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry*q}" fill="${TC[k]}" opacity=".88"/>`;});
    if(d.labels!==0){const L=[['TATLI',0,285,0],['TUZLU',-150,105,-90],['TUZLU',150,105,90],['EKŞİ',-165,-68,-90],['EKŞİ',165,-68,90],['ACI',0,-222,0]];
      L.forEach(([w,cx,cy,rt])=>{g+=`<text x="${cx}" y="${cy+16}" text-anchor="middle" font-size="46" font-weight="900" font-family="Inter" fill="#fff" stroke="#00000044" stroke-width="3" paint-order="stroke" transform="rotate(${rt} ${cx} ${cy})" opacity="${P(m,.5,.9)}">${w}</text>`;});}}
  if(d.dots>0){const rr=rng(3);for(let i=0;i<110;i++){const a=(rr()-.5)*380,b=-285+rr()*620;const k=TK[i%5];const p=pop(d.dots*1.6,i/110*1.0,.25)*(1);const hotm=d.hot&&d.hot!==k?0.25:1;
      g+=`<circle cx="${a.toFixed(0)}" cy="${b.toFixed(0)}" r="${15*p}" fill="${TC[k]}" opacity="${.92*hotm}" stroke="#fff" stroke-width="3"/>`;}}
  g+=`</g><path d="M-175,-250 C-205,-90 -185,60 -140,170" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".45"/>`;
  if(d.face){const bl=(1-.9*blinkAmt(d.seed+1))*d.blink*(1-d.lid*.8);
    [-62,62].forEach(ex=>{g+=`<g transform="translate(${ex},-70)"><ellipse rx="34" ry="${38*bl}" fill="url(#eyeWhite)" stroke="#8C3350" stroke-width="4"/><ellipse cx="0" cy="${d.eyeDy*8+3}" rx="17" ry="${19*bl}" fill="url(#irisG)"/><circle cx="6" cy="${d.eyeDy*8-4}" r="6" fill="#fff"/></g>`;});
    g+=`<ellipse cx="-112" cy="-6" rx="30" ry="18" fill="url(#blushG)"/><ellipse cx="112" cy="-6" rx="30" ry="18" fill="url(#blushG)"/>`;
    const m=d.mouth;
    if(m==='smile')g+=`<path d="M-44,10 Q0,66 44,10" stroke="#8C2742" stroke-width="10" fill="none" stroke-linecap="round"/>`;
    else if(m==='grin')g+=`<path d="M-56,6 Q0,96 56,6Z" fill="#8C2742" stroke="#8C2742" stroke-width="8" stroke-linejoin="round"/><path d="M-26,52 Q0,30 26,52 Q0,70 -26,52Z" fill="#FF8FA8"/>`;
    else if(m==='o')g+=`<ellipse cx="0" cy="30" rx="22" ry="28" fill="#8C2742"/>`;
    else if(m==='yum')g+=`<path d="M-50,8 Q0,90 50,8Z" fill="#8C2742"/><path d="M-20,46 Q0,34 20,46 Q0,66 -20,46Z" fill="#FF8FA8"/>`;
    else if(m==='worry')g+=`<path d="M-40,40 Q0,12 40,40" stroke="#8C2742" stroke-width="10" fill="none" stroke-linecap="round"/>`;}
  return g+`</g>`;}
function bar4(x,y,h4,t,o={}){ // chart card centered x
  const d=Object.assign({w:560,hh:420,lab:1},o);let g=`<g transform="translate(${x},${y})">${shadowE(0,d.hh/2+30,d.w*.5,22,.6)}<rect x="${-d.w/2}" y="${-d.hh/2}" width="${d.w}" height="${d.hh}" rx="30" fill="url(#whiteG)" stroke="#D5DAE6" stroke-width="5"/>`;
  const K=['sweet','salty','sour','bitter'];const bw=82,gap=36,x0=-(4*bw+3*gap)/2;
  K.forEach((k,i)=>{const hh=h4[i];const bx=x0+i*(bw+gap);g+=`<rect x="${bx}" y="${d.hh/2-70-hh}" width="${bw}" height="${hh}" rx="12" fill="${lg(lighten(TC[k],.25),TC[k])}"/>`;
    if(d.lab)g+=`<text x="${bx+bw/2}" y="${d.hh/2-26}" text-anchor="middle" font-size="26" font-weight="900" font-family="Inter" fill="#2A2F55">${TTR[k]}</text>`;});
  g+=`<path d="M${-d.w/2+30},${d.hh/2-70} L${d.w/2-30},${d.hh/2-70}" stroke="#2A2F55" stroke-width="5" stroke-linecap="round"/>`;
  return g+`</g>`;}
function dropper(x,y,s,sq){return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-26" y="-190" width="52" height="120" rx="16" fill="${lg('#EAF0F8','#9CB0CE',0,0,1,0)}" stroke="#7B8CA6" stroke-width="5"/><ellipse cx="0" cy="-200" rx="42" ry="46" fill="${rg('#FF7A7A','#C02838',.4,.3,.8)}"/><path d="M-20,-70 L-8,0 L8,0 L20,-70Z" fill="#DDE6F2" stroke="#7B8CA6" stroke-width="5"/><rect x="-18" y="-168" width="36" height="80" rx="10" fill="#fff" opacity=".85"/></g>`;}
function bowl(x,y,s,col,t,steam=1){let g=`<g transform="translate(${x},${y}) scale(${s})">${shadowE(0,70,190,22,.7)}<ellipse cx="0" cy="0" rx="150" ry="30" fill="${col}"/>`;
  g+=`<path d="M-160,-4 Q-150,110 0,116 Q150,110 160,-4Z" fill="${lg('#fff','#D8DEEC')}" stroke="#C5CCDD" stroke-width="5"/><ellipse cx="0" cy="-4" rx="160" ry="34" fill="#fff" stroke="#C5CCDD" stroke-width="5"/><ellipse cx="0" cy="-2" rx="138" ry="26" fill="${col}"/><ellipse cx="-30" cy="-8" rx="50" ry="8" fill="#fff" opacity=".35"/>`;
  if(steam)for(let i=0;i<3;i++){const ph=(t*.6+i/3)%1;g+=`<path d="M${-60+i*60},${-30-ph*120} q14,-24 0,-48 t0,-48" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity="${.85*Math.sin(Math.PI*ph)}"/>`;}
  return g+`</g>`;}
function stamp(x,y,s,txt,col,rot,op=1){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})" opacity="${op}"><rect x="-250" y="-70" width="500" height="140" rx="22" fill="none" stroke="${col}" stroke-width="14"/><text x="0" y="36" text-anchor="middle" font-size="100" font-weight="900" font-family="Inter" fill="${col}">${txt}</text></g>`;}
function xmark(x,y,s,col='#E53E4A',op=1){return `<g transform="translate(${x},${y}) scale(${s})" opacity="${op}"><path d="M-60,-60 L60,60 M60,-60 L-60,60" stroke="${col}" stroke-width="30" stroke-linecap="round"/></g>`;}
function book(x,y,s,rot,op=1){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})" opacity="${op}">${shadowE(0,130,120,16,.6)}<rect x="-100" y="-130" width="200" height="260" rx="14" fill="${lg('#4F7BE8','#2A4FB8')}"/><rect x="-100" y="-130" width="22" height="260" rx="8" fill="#1F3C94"/><rect x="-60" y="-100" width="140" height="150" rx="10" fill="#fff"/>${tongue(10,-24,.15,{map:1,labels:0})}<rect x="-60" y="68" width="110" height="12" rx="6" fill="#fff" opacity=".7"/></g>`;}
function wisps(x,y,t,n,col='#fff',op=.8){let g='';for(let i=0;i<n;i++){const ph=(t*.9+i/n)%1;g+=`<path d="M${x+(i-(n-1)/2)*52},${y-ph*80+30} q10,-18 0,-34 t0,-34" stroke="${col}" stroke-width="7" fill="none" stroke-linecap="round" opacity="${op*Math.sin(Math.PI*ph)}"/>`;}return g;}
function confetti(t,t0,n,cx,cy,seed){const p=P(t,t0,t0+1.6);if(p<=0||p>=1)return '';const r=rng(seed);let g='';for(let i=0;i<n;i++){const a=r()*6.28,v=250+r()*500;const x=cx+Math.cos(a)*v*eout(p),y=cy+Math.sin(a)*v*eout(p)+500*p*p;g+=`<rect x="${x}" y="${y}" width="${16+r()*10}" height="${9+r()*8}" rx="2" fill="${['#FFC531','#FF7A12','#fff','#4BD37B','#F4626C'][i%5]}" transform="rotate(${r()*360+p*400} ${x} ${y})" opacity="${1-p*p}"/>`;}return g;}
const BGW=(a='#FFE3EA',b='#FFB9C9')=>bgRect(a,b);

/* ===== SCENES ===== */
function s1(t,lt){
  const k=eio(P(t,0,7.5));const cam={z:lerp(1.08,1,k),x:0,y:lerp(-30,0,k)};
  let bg=BGW('#FFE6D8','#FFB5B5')+rays(540,980,t*.5,'#fff',.1)+dust(t,22,2,{col:'#fff',a:.5,rmin:5,rmax:16,spd:14});
  const m=P(t,1.9,5.2);
  let fg=`<rect x="140" y="470" width="800" height="1000" rx="40" fill="url(#whiteG)" stroke="#E6D2C6" stroke-width="6" transform="rotate(-1.2 540 970)"/>`;
  fg+=tongue(540,1010,.98,{map:m,face:0});
  const st=pop(t,6.4,.35);
  if(st>0)fg+=stamp(540,990,st*1.15,'EFSANE!','#E53E4A',-12,1);
  let h=label('DİLİN TAT HARİTASI','blk',210,82,pop(t,.2),-2)+label('🗺️ OKULDA ÖĞRENDİK','org',350,70,pop(t,.9),2);
  return {bg,fg,h,cam};
}
function s2(t,lt){
  const T0=7.6,k=P(t,T0,16.2);const cam={z:lerp(1,1.07,k),x:0,y:0};
  let bg=BGW('#E9E3FF','#C3B5F5')+dust(t,18,4,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12})+rays(540,1000,t*.4,'#fff',.07);
  let fg='';
  const hy=[100,105,98,101];const bp=eio(P(t,12.3,14.2));
  fg+=bar4(300,1020,hy.map(v=>v*3.1*bp),t);
  fg+=guy2({x:790,y:900,s:.82,legs:true,shirt:'#F6F8FC',pants:'#6B7A99',hair:'#B9BCCB',mouth:t>12?'smile':'flat',armL:20,armR:50,talk:t>10&&t<15.2?.5+.5*Math.sin(t*14):0,seed:3});
  if(P(t,14.6,15.6)>0){const q=pop(t,14.7,.4);fg+=`<g transform="translate(300,760) scale(${q})"><path d="M-70,0 H70 M70,-6 L90,0 L70,6 M-70,-6 L-90,0 L-70,6" stroke="#E53E4A" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;}
  const yp=pop(t,9.95,.4);
  fg+=stamp(540,520,yp*.9,'1901','#6A3FD6',-5,yp);
  let h=label('ALMAN BİLİM İNSANI HÄNIG','blk',200,60,pop(t,10.9),-1.5)+label('🔬 KÜÇÜK FARKLAR','org',1330,70,pop(t,13.6),1.5);
  return {bg,fg,h,cam};
}
function s3(t,lt){
  const T0=16.2,k=P(t,T0,23.2);const cam={z:lerp(1.04,1,k),x:0,y:0};
  let bg=BGW('#FFE9C9','#FFB87A')+dust(t,18,5,{col:'#fff',a:.5,rmin:6,rmax:18,spd:12});
  let fg='';
  const grow=eio(P(t,18.7,19.9));const sp=P(t,20.7,22.6);
  const hs=[100,105,98,101].map((v,i)=>lerp(v*3.1,[70,300,160,340][i],grow));
  if(sp<1)fg+=`<g opacity="${1-P(sp,.0,.25)}">`+bar4(540,1010,hs,t)+`</g>`;
  if(t>18.5&&sp<=0.2){const q=pop(t,18.6,.4);fg+=`<g transform="translate(850,740) scale(${q})"><circle r="70" fill="#fff" stroke="#2A2F55" stroke-width="14"/><path d="M50,50 L110,110" stroke="#2A2F55" stroke-width="18" stroke-linecap="round"/></g>`;}
  if(P(t,19.1,19.5)>0&&sp<.25)fg+=stamp(540,1010,pop(t,19.1,.3)*1.1,'YANLIŞ','#E53E4A',-10,1);
  if(sp>0){const r=rng(9);for(let i=0;i<14;i++){const ang=r()*6.28,R=150+r()*520,pp=eout(clamp(sp*1.6-i*.03));const x=540+Math.cos(ang)*R*pp,y=1000+Math.sin(ang)*R*pp*1.35;fg+=book(x,y,.55+r()*.4,(r()-.5)*50,pp);}}
  let h=label('YANLIŞ YORUM 📖','blk',200,86,pop(t,18.4,.4),-2);
  if(sp>0)h=label('HARİTA HER YERE YAYILDI','org',200,70,pop(t,21.0,.4),2);
  return {bg,fg,h,cam};
}
function s4(t,lt){
  const T0=23.2,k=P(t,T0,29.4);const cam={z:lerp(1.05,1,k),x:0,y:0};
  let bg=BGW('#E3FFE9','#A8EBC0')+rays(540,1000,t*.5,'#fff',.1)+dust(t,22,6,{col:'#fff',a:.5,rmin:5,rmax:16,spd:14});
  const dp=P(t,24.3,28.4);
  let fg=tongue(540,1010,.98,{dots:dp});
  const L=[['🍬','sweet',24.4],['🧂','salty',25.3],['🍋','sour',24.9],['☕','bitter',25.8],['🍜','umami',26.2]];
  let h=label('HER TAT HER YERDE','grn',200,92,pop(t,23.6,.4),-2);
  L.forEach(([e,kk,t0],i)=>{const q=pop(t,t0,.4);const x=i<3?110:970,y=i<3?560+i*190:620+(i-3)*190;
    fg+=`<g transform="translate(${x},${y}) scale(${q})"><circle r="68" fill="${TC[kk]}" stroke="#fff" stroke-width="8"/><text y="26" text-anchor="middle" font-size="76" font-family="Noto Color Emoji">${e}</text></g>`;});
  return {bg,fg,h,cam};
}
function s5(t,lt){
  const T0=29.4,k=P(t,T0,36.4);
  const zoom=eio(P(t,32.2,33.0));
  const cam={z:1,x:0,y:0};
  let bg=BGW('#FFD3DC','#F28BA3')+dust(t,20,7,{col:'#fff',a:.4,rmin:5,rmax:14,spd:12});
  let fg='';
  // papilla field
  const r=rng(12);const fo=1-zoom;
  if(fo>0){fg+=`<g opacity="${fo}" transform="translate(540,1000) scale(${1+zoom*1.5}) translate(-540,-1000)">`;
    for(let i=0;i<80;i++){const x=80+r()*920,y=380+r()*1250,p=pop(t,30.0+i*.012,.3);fg+=`<g transform="translate(${x},${y}) scale(${p})"><circle r="${26+r()*10}" fill="${rg('#FFC9D0','#E56A82',.4,.3,.8)}" stroke="#C04865" stroke-width="4"/><circle r="6" cy="-4" fill="#9A2C48"/></g>`;}
    fg+=`</g>`;}
  if(zoom>0){const q=zoom;
    fg+=`<g transform="translate(540,1010) scale(${.5+.5*q})" opacity="${q}">${shadowE(0,380,260,30,.7)}`;
    fg+=`<path d="M-250,-330 C-300,-130 -290,150 -190,280 C-110,370 110,370 190,280 C290,150 300,-130 250,-330 C150,-390 -150,-390 -250,-330Z" fill="${rg('#FFC0C8','#E0617A',.4,.3,.9)}" stroke="#C04865" stroke-width="10"/>`;
    fg+=`<ellipse cx="0" cy="-330" rx="70" ry="30" fill="#7A1F3A"/><ellipse cx="0" cy="-336" rx="46" ry="16" fill="#3B0F20"/>`;
    TK.forEach((kk,i)=>{const x=-200+i*100,pp=pop(t,33.9+i*.2,.4);fg+=`<path d="M${x*.3},-320 Q${x*1.0},-80 ${x*.9},230" stroke="${TC[kk]}" stroke-width="${74*pp}" fill="none" stroke-linecap="round" opacity=".95"/><path d="M${x*.3},-320 Q${x*1.0},-80 ${x*.9},230" stroke="#fff" stroke-width="${12*pp}" fill="none" stroke-linecap="round" opacity=".45" transform="translate(-14,0)"/>`;});
    fg+=`</g>`;
    if(t>34.0)for(let i=0;i<6;i++){const a=t*1.2+i;fg+=sparkle(540+Math.cos(a)*400,900+Math.sin(a*1.3)*300,.5,'#fff',.8,t*60);}}
  let h=label('BİNLERCE TAT TOMURCUĞU','blk',200,72,pop(t,30.0,.4)*(1-P(t,32.4,32.8)),-2)+label('İÇİNDE 5 TÜR HÜCRE','org',200,86,pop(t,33.2,.4),2);
  return {bg,fg,h,cam};
}
function s6(t,lt){
  const T0=36.4,k=P(t,T0,42.2);const cam={z:lerp(1,1.05,k),x:0,y:0};
  let bg=BGW('#FFF2D6','#FFD58A')+rays(540,1000,t*.4,'#fff',.1)+dust(t,18,8,{col:'#fff',a:.5,rmin:5,rmax:14,spd:12});
  const [dx,dy]=keyp(t,[[T0,540,380],[37.3,540,650],[38.9,540,650]]);
  const fall=P(t,39.0,39.6);
  const tasted=t>39.7;
  let fg=tongue(540,1030,.95,{face:1,mouth:tasted?'yum':'smile',lid:tasted?.7:0,map:0,eyeDy:-.3,seed:4});
  // highlight back
  fg+=`<ellipse cx="540" cy="${1030-235*.95}" rx="${150*.95}" ry="${60*.95}" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="14 10" opacity="${.9*pop(t,38.3,.3)}"/>`;
  const dyy=lerp(dy+240,1030-235*.95-20,fall*fall);
  if(t<39.8)fg+=dropper(dx,dy,1.0)+(fall>0?`<circle cx="540" cy="${lerp(dy+10,1030-235*.95-20,fall*fall)}" r="${18*(1-P(fall,.9,1))}" fill="#fff" stroke="#8FD6FF" stroke-width="6"/>`:`<circle cx="540" cy="${dy+8}" r="${14*P(t,38.3,39)}" fill="#fff" stroke="#8FD6FF" stroke-width="6"/>`);
  if(tasted){const q=pop(t,39.7,.4);fg+=`<g transform="translate(540,${1030-235*.95}) scale(${q})"><circle r="150" fill="${TC.sweet}" opacity=".3"/>${[0,1,2,3,4,5].map(i=>sparkle(Math.cos(i*1.05+t)*190,Math.sin(i*1.05+t)*130,.5,'#fff',.9,t*60)).join('')}</g>`;
    fg+=confetti(t,39.7,22,540,820,5);}
  let h=label('ŞEKERLİ SU 🍬','org',200,92,pop(t,37.4,.4),-2)+label('DİLİN ARKASINA','blk',330,70,pop(t,38.4,.4),1.5);
  if(tasted)h=label('YİNE TATLI! 😋','grn',200,110,pop(t,40.4,.4),-2);
  return {bg,fg,h,cam};
}
function s7(t,lt){
  const T0=42.2,k=P(t,T0,50.8);const cam={z:lerp(1.03,1,k),x:0,y:0};
  const sick=P(t,47.4,48.4);
  let bg=BGW(mix('#FFEBD6','#D9DEE8',sick),mix('#FFC9A3','#AEB8CC',sick))+dust(t,16,9,{col:'#fff',a:.5,rmin:5,rmax:16,spd:12});
  let fg=guy2({x:540,y:1010,s:1.15,legs:false,shirt:'#4C7BD9',mouth:sick>.5?'flat':'smile',worry:sick*.8,pale:sick*.9,sweat:sick*.7,lid:sick*.4,bags:sick*.7,armL:20,armR:20,seed:2,mess:sick*.4});
  fg+=`<rect x="-40" y="1260" width="1160" height="700" fill="${lg('#C58A5A','#8F5C36')}"/><rect x="-40" y="1250" width="1160" height="22" fill="#fff" opacity=".35"/>`;
  fg+=bowl(540,1390,1.15,mix('#FF8F3F','#B7B7B7',sick),t,1);
  // smell waves
  const sw=P(t,45.3,47.6);
  if(sw>0&&sick<.5)for(let i=0;i<4;i++){const ph=(t*.8+i/4)%1;fg+=`<path d="M${480+i*40},${1230-ph*300} q22,-26 0,-52 t0,-52" stroke="#FFB84D" stroke-width="10" fill="none" stroke-linecap="round" opacity="${.9*Math.sin(Math.PI*ph)}"/>`;}
  if(sick>0){fg+=xmark(540,885,pop(t,48.0,.3)*.8,'#E53E4A',1);fg+=`<text x="800" y="640" font-size="130" font-family="Noto Color Emoji" opacity="${sick}" transform="rotate(${Math.sin(t*5)*8} 760 640)">🤧</text>`;}
  let h=label('TAT = DİL + BURUN 👃','blk',200,76,pop(t,43.2,.4)*(1-P(t,47.2,47.5)),-2);
  h+=label('NEZLE OLUNCA TATSIZ','red',200,80,pop(t,47.7,.4),2);
  return {bg,fg,h,cam};
}
function s8(t,lt){
  const T0=50.8,k=P(t,T0,55.0);const cam={z:lerp(1.04,1,k),x:0,y:0};
  let bg=BGW('#DDF1FF','#9FD2F6')+dust(t,16,10,{col:'#fff',a:.5,rmin:5,rmax:16,spd:12});
  let fg=`<g transform="translate(540,800)">${shadowE(0,370,420,30,.6)}<rect x="-420" y="-300" width="840" height="640" rx="40" fill="url(#whiteG)" stroke="#C5D4EA" stroke-width="6"/><rect x="-420" y="-300" width="840" height="110" rx="40" fill="${lg('#F4626C','#C92E3E')}"/><text y="-222" text-anchor="middle" font-size="64" font-weight="900" font-family="Inter" fill="#fff">2 HAFTA</text>`;
  const prog=P(t,52.4,54.8)*14;
  for(let i=0;i<14;i++){const cx=-330+(i%7)*110,cy=-120+Math.floor(i/7)*180;const done=prog>i;const pp=pop(prog-i,0,.3);
    fg+=`<rect x="${cx-42}" y="${cy-62}" width="84" height="124" rx="16" fill="${done?'#E9F8EE':'#F2F5FB'}" stroke="${done?'#4BD37B':'#D5DAE6'}" stroke-width="5"/><text x="${cx}" y="${cy+14}" text-anchor="middle" font-size="48" font-weight="900" font-family="Inter" fill="#2A2F55">${i+1}</text>`;
    if(done)fg+=`<path d="M${cx-24},${cy+30} L${cx-6},${cy+48} L${cx+26},${cy+10}" stroke="#27AE5B" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="scale(${pp}) " style="transform-origin:${cx}px ${cy}px"/>`;}
  fg+=`</g>`;
  const rn=P(t,54.0,54.8);
  fg+=tongue(540,1330,.42,{dots:rn>0?1:0,face:0,op:1});
  if(rn>0)for(let i=0;i<8;i++){const a=i*.8+t*2;fg+=sparkle(540+Math.cos(a)*190,1330+Math.sin(a)*120,.4*pop(t,54.0+i*.04),'#fff',.9,t*60);}
  let h=label('TAT HÜCRELERİ YENİLENİR 🔄','blk',200,66,pop(t,51.2,.4),-2)+label('~ 2 HAFTADA','org',330,104,pop(t,52.4,.4),2);
  return {bg,fg,h,cam};
}
function s9(t,lt){
  let bg=BGW('#FF8FB3','#FF5C8A')+rays(540,1000,t,'#fff',.12)+dust(t,30,19,{col:'#FFE8F0',a:.6,rmin:6,rmax:24,spd:30});
  let fg=tongue(540,1120,1.0,{face:1,mouth:'grin',seed:2,rot:Math.sin(t*3)*3,eyeDy:.2})+confetti(t,55.6,34,540,800,5);
  [[190,900,.8,55.9],[900,860,.7,56.1]].forEach(([x,y,s,t0])=>{const p=pop(t,t0,.4);if(p>0)fg+=`<text x="${x}" y="${y+Math.sin(t*3+x)*8}" font-size="${130*p}" text-anchor="middle" font-family="Noto Color Emoji">${x<500?'🍬':'🍋'}</text>`;});
  let h=label('SIRADAKİ EFSANE?','wht',300,70,pop(t,55.4),-2)+label('YORUMLARA YAZ 👇','org',430,92,pop(t,56.2),2);
  return {bg,fg,h,cam:{z:1,x:0,y:0}};
}
SC=[
 {a:0,b:7.6,f:s1},{a:7.6,b:16.2,f:s2,tr:'whip'},{a:16.2,b:23.2,f:s3,tr:'iris'},{a:23.2,b:29.4,f:s4,tr:'zoom'},{a:29.4,b:36.4,f:s5,tr:'whip'},
 {a:36.4,b:42.2,f:s6,tr:'wipeup'},{a:42.2,b:50.8,f:s7,tr:'iris'},{a:50.8,b:55.0,f:s8,tr:'zoom'},{a:55.0,b:99,f:s9,tr:'whip'}];
