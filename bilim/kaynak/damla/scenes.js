/* ===== PROPS ===== */
const keyp=(t,K)=>{ // K=[[t,x,y],...] eased
  if(t<=K[0][0])return [K[0][1],K[0][2]];
  for(let i=1;i<K.length;i++){if(t<=K[i][0]){const p=eio(P(t,K[i-1][0],K[i][0]));return [lerp(K[i-1][1],K[i][1],p),lerp(K[i-1][2],K[i][2],p)];}}
  const L=K[K.length-1];return [L[1],L[2]];};
function drop(x,y,s=1,o={}){
  const d=Object.assign({rot:0,sx:1,sy:1,op:1,mouth:'smile',eyeDx:0,eyeDy:0,sweat:0,glow:0,seed:0,blush:1,shadow:0,face:1,lid:0},o);
  const w=1+.03*Math.sin(NOW*3+d.seed),h=1-.03*Math.sin(NOW*3+d.seed);
  const body='M0,-118 C34,-62 86,-18 86,44 A86,86 0 0 1 -86,44 C-86,-18 -34,-62 0,-118Z';
  let g=`<g transform="translate(${x},${y}) rotate(${d.rot}) scale(${s*d.sx*w},${s*d.sy*h})" opacity="${d.op}">`;
  if(d.shadow)g+=shadowE(0,140,100,16,d.shadow);
  if(d.glow)g+=glow(0,20,190,'#C8F4FF',d.glow);
  g+=`<path d="${body}" fill="${rg('#C2F1FF','#2C86EE',.36,.3,.85)}" stroke="#1F6FD0" stroke-width="5"/>`;
  g+=`<path d="M-56,14 C-64,-10 -46,-36 -30,-52" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".75"/><circle cx="-62" cy="34" r="6" fill="#fff" opacity=".75"/>`;
  if(d.face){
    const bl=1-.9*blinkAmt(d.seed+2);
    [-30,30].forEach(ex=>{g+=`<g transform="translate(${ex},36)"><ellipse rx="17" ry="${19*bl*(1-d.lid*.6)}" fill="url(#eyeWhite)"/><ellipse cx="${d.eyeDx*6}" cy="${d.eyeDy*6+1}" rx="9" ry="${10*bl}" fill="url(#irisG)"/><circle cx="${d.eyeDx*6+3}" cy="${d.eyeDy*6-3}" r="3.2" fill="#fff"/></g>`;});
    if(d.blush)g+=`<ellipse cx="-56" cy="64" rx="18" ry="11" fill="url(#blushG)"/><ellipse cx="56" cy="64" rx="18" ry="11" fill="url(#blushG)"/>`;
    const m=d.mouth;
    if(m==='smile')g+=`<path d="M-20,66 Q0,86 20,66" stroke="#12427F" stroke-width="6" fill="none" stroke-linecap="round"/>`;
    else if(m==='grin')g+=`<path d="M-26,62 Q0,102 26,62Z" fill="#7A1F3A" stroke="#12427F" stroke-width="5" stroke-linejoin="round"/><path d="M-14,82 Q0,74 14,82 Q0,94 -14,82Z" fill="#FF7C9A"/>`;
    else if(m==='o')g+=`<ellipse cx="0" cy="74" rx="11" ry="14" fill="#12427F"/>`;
    else if(m==='worry')g+=`<path d="M-18,78 Q0,64 18,78" stroke="#12427F" stroke-width="6" fill="none" stroke-linecap="round"/>`;
    if(d.sweat)g+=`<path d="M78,-6 C88,12 96,22 78,34 C62,22 70,12 78,-6Z" fill="#fff" opacity="${d.sweat}"/>`;
  }
  return g+`</g>`;}
function cloud(x,y,s=1,op=1,tint='#ffffff',shade='#BFD0E8'){
  const C=[[-120,24,70],[-40,-34,92],[64,-14,84],[138,28,62],[0,46,92]];
  let g=`<g transform="translate(${x},${y}) scale(${s})" opacity="${op}">`+shadowE(0,150,240,26,.5);
  g+=`<g transform="translate(0,14)" fill="${shade}">`+C.map(([a,b,r])=>`<circle cx="${a}" cy="${b}" r="${r}"/>`).join('')+`<rect x="-150" y="40" width="300" height="60" rx="30"/></g>`;
  g+=`<g fill="${tint}">`+C.map(([a,b,r])=>`<circle cx="${a}" cy="${b}" r="${r}"/>`).join('')+`<rect x="-150" y="40" width="300" height="60" rx="30"/></g>`;
  g+=`<ellipse cx="-30" cy="-60" rx="60" ry="26" fill="#fff" opacity=".6"/>`;
  return g+`</g>`;}
function sun(x,y,r,t){let g=glow(x,y,r*3,'#FFE27A',.55)+`<g transform="translate(${x},${y}) rotate(${t*14})">`;
  for(let i=0;i<12;i++)g+=`<rect x="-8" y="${-r*1.55}" width="16" height="${r*.45}" rx="8" fill="#FFC531" transform="rotate(${i*30})"/>`;
  return g+`</g><circle cx="${x}" cy="${y}" r="${r}" fill="${rg('#FFF3A0','#FFB22E',.4,.35,.8)}"/>`;}
function waves(t,y,col1,col2,amp=14,ph=0,sp=1.2){let p=`M-60,2000 L-60,${y}`;for(let x=-60;x<=1140;x+=30)p+=` L${x},${(y+Math.sin(x*.011+t*sp+ph)*amp+Math.sin(x*.027-t*sp*1.3+ph)*amp*.4).toFixed(1)}`;return `<path d="${p} L1140,2000Z" fill="${lg(col1,col2)}"/>`;}
function faucet(x,y,t){ // tip at (x, y+160)
  const st=(w,c)=>`<path d="M1300,${y} L${x+90},${y} Q${x},${y} ${x},${y+90} L${x},${y+150}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="butt" stroke-linejoin="round"/>`;
  return st(104,'#7B8CA6')+st(92,'#CAD6E6')+`<path d="M1300,${y-26} L${x+90},${y-26} Q${x+40},${y-26} ${x+30},${y+20}" stroke="#fff" stroke-width="14" fill="none" opacity=".75" stroke-linecap="round"/>`+
   `<rect x="${x-58}" y="${y+146}" width="116" height="32" rx="12" fill="${lg('#EAF0F8','#8FA0BB')}"/><rect x="${x+330}" y="${y-84}" width="44" height="60" rx="10" fill="#8FA0BB"/><rect x="${x+290}" y="${y-114}" width="124" height="38" rx="19" fill="${lg('#FF7A7A','#D63440')}"/>`;}
function glassC(x,y,s,fill,t,op=1){ // y = bottom
  const hw=110,bw=84,h=290,top=y-h;
  let g=`<g transform="translate(${x},${y}) scale(${s}) translate(${-x},${-y})" opacity="${op}">`+shadowE(x,y+10,170,22,.7);
  const wl=top+h*(1-fill);const wp=`M${x-hw},${top} L${x+hw},${top} L${x+bw},${y} L${x-bw},${y}Z`;
  const cid=id('gc');DEFS+=`<clipPath id="${cid}"><path d="${wp}"/></clipPath>`;
  g+=`<path d="${wp}" fill="#DFF3FF" opacity=".5"/>`;
  if(fill>0)g+=`<g clip-path="url(#${cid})"><rect x="${x-hw}" y="${wl}" width="${2*hw}" height="${h}" fill="${lg('#7CCBFF','#2C86EE')}" opacity=".95"/><path d="M${x-hw},${wl} q${hw/2},${-10+Math.sin(t*5)*5} ${hw},0 t${hw},0" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/></g>`;
  g+=`<path d="${wp}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round" opacity=".9"/><path d="M${x-hw+22},${top+20} L${x-bw+16},${y-30}" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".6"/>`;
  return g+`</g>`;}
function house(x,y,s,col,win=true){return `<g transform="translate(${x},${y}) scale(${s})">${shadowE(0,4,120,14,.6)}<rect x="-80" y="-120" width="160" height="120" fill="${lg(lighten(col,.2),darken(col,.12))}"/><path d="M-100,-118 L0,-200 L100,-118Z" fill="${lg('#E8644E','#A8362A')}"/>${win?`<rect x="-52" y="-92" width="34" height="38" rx="5" fill="#FFE9A0"/><rect x="18" y="-92" width="34" height="38" rx="5" fill="#FFE9A0"/>`:''}<rect x="-16" y="-62" width="32" height="62" rx="5" fill="#6B4630"/></g>`;}
function mini(x,y,s,op=1,rot=0){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})" opacity="${op}"><path d="M0,-70 C20,-34 52,-10 52,24 A52,52 0 0 1 -52,24 C-52,-10 -20,-34 0,-70Z" fill="${rg('#C2F1FF','#3A94F0',.36,.3,.85)}" stroke="#1F6FD0" stroke-width="4"/><path d="M-30,6 C-36,-6 -28,-20 -18,-30" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/></g>`;}
function mtn(x,y,w,h,col,snow=true){return `<g transform="translate(${x},${y})"><path d="M${-w/2},0 L0,${-h} L${w/2},0Z" fill="${lg(lighten(col,.15),darken(col,.2),0,0,1,1)}"/>${snow?`<path d="M${-w*.16},${-h*.7} L0,${-h} L${w*.16},${-h*.7} L${w*.07},${-h*.64} L0,${-h*.72} L${-w*.07},${-h*.64}Z" fill="#fff"/>`:''}</g>`;}
function tree(x,y,s,t,seed=0){const sw=Math.sin(t*1.5+seed)*3;return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-10" y="-70" width="20" height="70" fill="#7A4B2C"/><g transform="rotate(${sw} 0 -60)"><circle cx="0" cy="-110" r="56" fill="${rg('#6BE08C','#2B9A58',.4,.3,.8)}"/><circle cx="-34" cy="-80" r="38" fill="#35AB62"/><circle cx="34" cy="-82" r="38" fill="#35AB62"/></g></g>`;}
function wisps(x,y,t,n,col='#fff',op=.8){let g='';for(let i=0;i<n;i++){const ph=(t*.9+i/n)%1;g+=`<path d="M${x+(i-(n-1)/2)*52},${y-ph*80+30} q10,-18 0,-34 t0,-34" stroke="${col}" stroke-width="7" fill="none" stroke-linecap="round" opacity="${op*Math.sin(Math.PI*ph)}"/>`;}return g;}
function kitchen(t){
  let b=bgRect('#D8F4EE','#A6DDD2');
  for(let y=0;y<1500;y+=120)for(let x=-60;x<1200;x+=120)b+=`<rect x="${x+((y/120)%2)*60}" y="${y}" width="112" height="112" rx="10" fill="#fff" opacity=".22"/>`;
  b+=`<rect x="-100" y="1420" width="1300" height="600" fill="${lg('#EFE3CC','#CDB892')}"/><rect x="-100" y="1404" width="1300" height="26" fill="#fff" opacity=".6"/>`;
  return b;}

/* ===== SCENES ===== */
function s1(t,lt){
  const k=eio(P(t,0,6));const cam={z:lerp(1,1.1,k),x:0,y:lerp(0,-40,k)};
  const fall=P(t,4.35,5.25);const swell=back(P(t,.25,1.3));
  let bg=kitchen(t)+dust(t,20,2,{col:'#fff',a:.5,rmin:5,rmax:16,spd:12});
  let fg=faucet(540,640,t);
  fg+=glassC(540,1440,1,t>5.2?clamp(.12+(t-5.2)*.15,0,.5):.1,t);
  if(t<5.25){const hang=t<4.35;const q=P(t,3.4,4.35);
    fg+=drop(540,hang?lerp(946,972,q):lerp(972,1350,fall*fall),1.0*(hang?swell:1),{sy:hang?lerp(1,1.12,q):1.25,sx:hang?lerp(1,.94,q):.85,eyeDx:hang?Math.sin(t*1.4)*.6:0,eyeDy:hang?.2:.5,mouth:hang?(t>.9&&t<2.4?'smile':'grin'):'o',seed:1,glow:.4});}
  if(t>=5.2){const p=P(t,5.25,6.2);for(let i=0;i<3;i++){const q=P(p,i*.18,i*.18+.6);if(q>0&&q<1)fg+=`<ellipse cx="540" cy="1240" rx="${70+q*130}" ry="${14+q*22}" fill="none" stroke="#fff" stroke-width="${8*(1-q)}" opacity="${.9*(1-q)}"/>`;}
    for(let i=0;i<9;i++){const a=-Math.PI*(.15+i*.09),v=300+(i%3)*80,q=P(t,5.25,5.9);fg+=`<circle cx="${540+Math.cos(a)*v*q*.6}" cy="${1250+Math.sin(a)*v*q}" r="${9*(1-q)+2}" fill="#8FD6FF" opacity="${1-q}"/>`;}}
  let h=label('BİR DAMLA SUYUN','blk',200,92,pop(t,.2),-2)+label('YOLCULUĞU','org',350,128,pop(t,.7),2);
  h+=label('🚰 SENİN MUSLUĞUNDAKİ SU?','wht',500,52,pop(t,4.4),-1.5);
  return {bg,fg,h,cam};
}
function s2(t,lt){
  const T0=6.4,k=P(t,T0,17.2);const cam={z:lerp(1,1.06,k),x:0,y:lerp(0,-40,k)};
  let bg=bgRect('#6CCBFF','#E6F8FF')+dust(t,18,4,{col:'#fff',a:.5,rmin:6,rmax:20,spd:18});
  const sx=860,sy=lerp(560,430,P(t,T0,17));bg+=sun(sx,sy,92,t);
  bg+=cloud(220,360,.6,.9)+cloud(760,680,.45,.8);
  let fg='';
  // sunbeam
  const bm=P(t,9.1,10.2);if(bm>0)fg+=`<polygon points="${sx-40},${sy+60} ${sx+10},${sy+30} 520,1260 260,1260" fill="${lg('#FFF3A8','#FFF3A8',0,0,0,1,.5*bm,.05)}"/>`;
  fg+=waves(t,1240,'#4FB6F5','#1A5FC0',14,0)+waves(t,1290,'#3A9AE8','#14489F',12,2,1.0);
  // salt
  const saltOp=P(t,12.5,13.2);
  for(let i=0;i<7;i++){const x=290+i*38+(i%2)*10,y=1265+(i%3)*14;fg+=`<rect x="${x}" y="${y+Math.sin(t*1.6+i)*3}" width="22" height="22" rx="4" fill="#fff" stroke="#BFD0E8" stroke-width="2" opacity="${.35+.65*saltOp}"/>`;}
  // hero
  const [hx,hy]=keyp(t,[[T0,380,1210],[9.0,380,1196],[10.7,400,1160],[12.6,500,520],[14.6,560,450],[17.2,540,420]]);
  const hot=P(t,9.3,10.8),vap=P(t,10.7,11.6);
  const bobY=t<10.7?Math.sin(t*2)*8:0;
  let hd=drop(hx+Math.sin(t*5)*vap*14*(1-P(t,12.6,13)),hy+bobY,lerp(1.0,.78,vap),{op:lerp(1,.8,vap),mouth:hot>.2&&t<10.7?'worry':'grin',sweat:t<10.7?hot*.9:0,eyeDy:-.3*vap,seed:3,glow:.25+.5*vap,sx:1-.12*vap,sy:1+.18*vap});
  fg+=hd;
  if(vap>0&&t<14.5)fg+=wisps(hx,hy+130,t,5,'#fff',.9);
  if(P(t,14.7,16.6)>0&&t<17.2){for(let i=0;i<7;i++){const a=t*1.4+i*.9,r=140+(i%3)*28;fg+=sparkle(hx+Math.cos(a)*r,hy+20+Math.sin(a)*r*.7,.55+.2*Math.sin(t*5+i),'#fff',.9*pop(t,14.7+i*.1),t*60);}}
  let h='';
  const l1=pop(t,9.3,.4)*(1-P(t,14.4,14.8));
  h+=label('BUHARLAŞMA ☀️','blu',200,92,l1,-2);
  h+=label('TERTEMİZ ✨','grn',200,110,pop(t,15.8,.4),2);
  h+=labelAt('TUZ GERİDE KALIR 🧂','wht',540,1415,54,pop(t,12.9,.4),-1.5);
  return {bg,fg,h,cam};
}
function s3(t,lt){
  const T0=17.2,k=P(t,T0,27.2);const cam={z:lerp(1.02,1.1,k),x:0,y:lerp(-20,-60,k)};
  const cold=P(t,17.6,20);
  let bg=bgRect(mix('#6CCBFF','#3552C4',cold),mix('#CFF1FF','#7C9AE8',cold))+dust(t,26,6,{col:'#E8F4FF',a:.6,rmin:5,rmax:18,spd:20});
  let fg='';
  const cx=540,cy=900;
  // snow sparkle (cold)
  if(cold>0)for(let i=0;i<9;i++){const x=(i*127+t*20)%1180-50,y=(i*263+t*35)%1500+100;fg+=sparkle(x,y,.35+.15*Math.sin(t*3+i),'#fff',.6*cold,t*30);}
  const gather=eio(P(t,20.5,23.0)),cond=P(t,22.4,24.2),cl=eio(P(t,24.9,26.4));
  // dust speck
  const dp=pop(t,20.6,.4);
  if(t<25.6)fg+=`<g transform="translate(${cx},${cy}) rotate(${t*30})" opacity="${dp*(1-cl)}"><path d="M-22,-6 L-6,-24 L18,-14 L24,10 L4,24 L-18,16Z" fill="#8A6A4A" stroke="#5A4028" stroke-width="3"/></g>`;
  const r=rng(11);
  for(let i=0;i<14;i++){const a=r()*6.28,R=380+r()*200,rr=lerp(R,70+r()*80,gather),an=a+gather*2.2;
    const x=cx+Math.cos(an)*rr*1.0,y=cy+Math.sin(an)*rr*.8+Math.sin(t*2+i)*8;
    const sz=lerp(.26,.2+.1*r(),cond);const op=lerp(.35,1,cond)*(1-cl)*pop(t,18.4+i*.04,.3);
    fg+=mini(x,y,sz,op,Math.sin(t+i)*10);}
  // hero rising then peeks
  const [hx,hy]=keyp(t,[[T0,540,420],[19.5,540,640],[22.8,720,980],[25.8,540,1000]]);
  if(t<25.6)fg+=drop(hx,hy,.8,{op:.9,mouth:'o',seed:5,eyeDy:-.3});
  if(cl>0){fg+=cloud(cx,cy,lerp(.7,1.9,cl),cl,'#fff','#B9CBE8');fg+=drop(cx,cy+60,.62*cl,{op:cl,mouth:'grin',seed:5,sy:1});}
  if(cl>0)fg+=`<g opacity="${cl}">`+[0,1,2,3,4].map(i=>`<circle cx="${cx-260+i*130}" cy="${cy+170+Math.sin(t*2+i)*8}" r="9" fill="#9CD4FF" opacity=".8"/>`).join('')+`</g>`;
  let h='';
  h+=label('SOĞUMA ❄️','blu',200,100,pop(t,17.9,.4)*(1-P(t,22.1,22.4)),-2);
  h+=label('YOĞUŞMA','org',200,110,pop(t,22.5,.4)*(1-P(t,24.9,25.2)),2);
  h+=label('BULUT ☁️','wht',200,120,pop(t,25.3,.4),-2);
  if(dp>0&&t<24.5)h+=labelAt('TOZ PARÇACIĞI','blk',cx,1215,44,dp,-1.5,1-P(t,23.5,24.4));
  return {bg,fg,h,cam};
}
function s4(t,lt){
  const T0=27.2,k=P(t,T0,33.3);const cam={z:lerp(1.12,1,k),x:0,y:0};
  let bg=bgRect('#6CCBFF','#D9F3FF')+sun(180,300,70,t);
  const sh=-(t*40)%600;
  bg+=`<g transform="translate(${sh*0.5},0)">`+[0,1,2].map(i=>`<path d="M${-100+i*600},1500 Q${100+i*600},1260 ${300+i*600},1380 T${500+i*600},1500Z" fill="#7DD79E"/>`).join('')+`</g>`;
  bg+=`<rect x="-100" y="1560" width="1300" height="700" fill="#4FBF7C"/>`;
  bg+=`<g transform="translate(${sh},0)">`+[0,1,2,3].map(i=>`<path d="M${-200+i*600},1700 Q${100+i*600},1390 ${400+i*600},1560 T${600+i*600},1700Z" fill="#4FBF7C"/>`).join('')+`</g>`;
  let fg='';
  for(let i=0;i<4;i++){const x=((i*330-t*260)%1320+1320)%1320-120;fg+=house(x,1560,.7,['#FFD9A0','#CFE3FF','#FFC6D0','#D4F2C4'][i]);}
  const cx=lerp(420,660,eio(k)),cy=800+Math.sin(t*1.4)*14;
  fg+=cloud(cx,cy,2.0,1,'#fff','#B9CBE8')+drop(cx,cy+40,.7,{mouth:'grin',seed:6,eyeDx:.8});
  // wind lines
  const wp=P(t,30.4,32.6);
  for(let i=0;i<8;i++){const y=560+i*110,x0=((t*900+i*210)%1500)-300;fg+=`<rect x="${x0}" y="${y}" width="${260+(i%3)*80}" height="8" rx="4" fill="#fff" opacity="${.65*wp}"/>`;}
  // weight counter drops
  const wd=pop(t,28.5,.4);
  for(let i=0;i<8;i++)fg+=mini(cx-210+i*60,cy+260+((t*3+i)%1)*60,.22,.9*wd*(1-((t*3+i)%1)));
  let h=label('BİR BULUTTA','blk',200,84,pop(t,27.6,.4),-2)+label('YÜZLERCE TON SU 💧','org',330,86,pop(t,28.4,.4),2);
  h+=label('RÜZGÂR 💨','blu',1330,92,pop(t,30.5,.4),-2);
  return {bg,fg,h,cam};
}
function s5(t,lt){
  const T0=33.3,k=P(t,T0,40.4);const cam={z:lerp(1,1.06,k),x:lerp(0,-20,k),y:0};
  const rain=P(t,38.5,40.4);
  let bg=bgRect(mix('#6CCBFF','#6F83B8',rain),mix('#D9F3FF','#B3C0DE',rain))+dust(t,14,8,{col:'#fff',a:.4,rmin:5,rmax:15,spd:10});
  bg+=mtn(180,1330,720,640,'#8E9AB8',true)+mtn(800,1360,860,740,'#6E7DA4',true);
  let fg=mtn(540,1500,1000,900,'#7A8CB8',true);
  fg+=`<path d="M-100,1500 L1200,1500 L1200,2200 L-100,2200Z" fill="${lg('#5EC587','#2F8F5A')}"/>`;
  const up=eio(P(t,33.6,36.4));
  const cx=lerp(100,640,eio(P(t,33.3,35.0))),cy=lerp(1020,520,up);
  const dark=rain;
  fg+=cloud(cx,cy,lerp(1.5,1.9,P(t,36.5,38.8)),1,mix('#ffffff','#8E9BB8',dark),mix('#B9CBE8','#5E6C8C',dark));
  fg+=drop(cx,cy+36,.6,{mouth:t>38.9?'o':'grin',seed:7,sweat:t>34.8?P(t,34.8,36)*.8:0,eyeDy:.3});
  if(P(t,34.6,36.4)>0)fg+=`<g opacity="${P(t,34.6,35.2)}">`+[0,1,2,3].map(i=>sparkle(cx-200+i*130,cy-150+Math.sin(t*3+i)*8,.4,'#fff',.8,t*40)).join('')+`</g>`;
  // rain
  if(rain>0){const r=rng(21);for(let i=0;i<60;i++){const x=cx-300+r()*600,sp=700+r()*500,y0=cy+100;const y=y0+(((t-38.5)*sp+r()*900)%(1520-y0));const al=P(t,38.5+r()*.8,39.2+r()*.5);
      fg+=`<path d="M${x},${y} l-8,26" stroke="#9CD4FF" stroke-width="6" stroke-linecap="round" opacity="${.8*al}"/>`;}
    if(t>39.2)fg+=drop(lerp(cx,500,.5)+Math.sin(t*3)*10,lerp(cy+200,1400,eio(P(t,38.9,40.3))),.5,{mouth:'grin',seed:2,rot:Math.sin(t*4)*6});}
  let h=label('DAĞA ÇARPAR ⛰️','blk',200,92,pop(t,33.8,.4)*(1-P(t,38.5,38.8)),-2)+label('YAĞMUR 🌧️','blu',200,120,pop(t,38.9,.4),2);
  if(P(t,35,36)>0)h+=label('YÜKSELİNCE SOĞUR','wht',330,56,pop(t,35.2,.4)*(1-P(t,37,37.4)),1.5);
  if(P(t,36.8,38.8)>0)h+=label('DAMLALAR BİRLEŞİR','wht',330,56,pop(t,36.8,.4)*(1-P(t,38.5,38.8)),-1.5);
  return {bg,fg,h,cam};
}
function s6(t,lt){
  const T0=40.4,k=P(t,T0,46.3);const cam={z:lerp(1,1.04,k),x:0,y:0};
  let bg=bgRect('#9BD9FF','#E3F6FF')+cloud(250,360,.7,.9)+cloud(850,300,.5,.8);
  bg+=`<path d="M-100,820 L1200,820 L1200,2200 L-100,2200Z" fill="${lg('#8A5A3C','#4D3020')}"/>`;
  const r=rng(31);for(let i=0;i<40;i++)bg+=`<circle cx="${r()*1100}" cy="${880+r()*600}" r="${5+r()*14}" fill="${['#A67A55','#6B4630','#C49A74'][i%3]}" opacity=".55"/>`;
  // groundwater
  bg+=`<path d="M-100,1130 Q300,1090 640,1150 T1200,1130 L1200,1230 Q800,1260 500,1210 T-100,1230Z" fill="#5FB4F5" opacity=".45"/>`;
  // river + lake + dam
  bg+=`<path d="M560,820 Q640,860 700,862 L1000,862 L1000,820Z" fill="#fff" opacity="0"/>`;
  let fg=`<path d="M-100,800 L560,800 Q620,800 650,850 L1000,850 L1000,800 L1200,800 L1200,830 L-100,830Z" fill="${lg('#5EC587','#2F8F5A')}"/>`;
  // lake basin
  fg+=`<path d="M560,820 Q620,820 650,850 L900,850 L900,1010 Q760,1050 640,980 Q600,900 560,820Z" fill="${lg('#5AB8FA','#1F6FD0')}"/>`+waves(t,860,'#7FD0FF','#2C86EE',6,0,2.2).replace('L-60,2000','L-60,1010').replace(/L1140,2000Z/,'L1140,1010Z').replace(/^.{0}/,'').split('').length*0;
  fg+=`<rect x="900" y="800" width="120" height="300" rx="10" fill="${lg('#D9DEE8','#8E98AE',0,0,1,0)}"/><rect x="900" y="800" width="120" height="26" fill="#fff" opacity=".5"/>`;
  // stream flows
  for(let i=0;i<8;i++){const x=640+((t*160+i*45)%320);fg+=`<rect x="${x}" y="838" width="30" height="5" rx="2.5" fill="#fff" opacity=".6"/>`;}
  fg+=tree(120,820,.9,t,1)+tree(400,820,.7,t,3);
  const [hx,hy]=keyp(t,[[T0,260,420],[41.4,260,760],[42.3,260,1010],[43.1,560,1120],[43.8,680,900],[44.6,780,830],[45.4,760,900],[46.3,760,905]]);
  const under=hy>830&&hx<680;
  fg+=drop(hx,hy,under?.5:.55,{op:under?.9:1,mouth:'o',seed:9,eyeDy:.2,glow:.3,rot:Math.sin(t*3)*5});
  let h=label('TOPRAĞA SIZAR','blk',200,92,pop(t,41.4,.4)*(1-P(t,42.5,42.8)),-2)+label('DERE → NEHİR 🏞️','blu',200,92,pop(t,42.9,.4)*(1-P(t,44.5,44.8)),2)+label('BARAJ GÖLÜ 💧','org',200,100,pop(t,44.9,.4),-1.5);
  return {bg,fg,h,cam};
}
function s7(t,lt){
  const T0=46.3,k=P(t,T0,52.6);const cam={z:lerp(1.02,1,k),x:0,y:0};
  let bg=bgRect('#CFE4F7','#9CB8D8')+dust(t,12,13,{col:'#fff',a:.4,rmin:6,rmax:16,spd:10});
  let fg='';
  fg+=`<rect x="-100" y="1440" width="1300" height="700" fill="${lg('#8C9DB8','#5C6C88')}"/><rect x="-100" y="1430" width="1300" height="16" fill="#fff" opacity=".4"/>`;
  // tanks
  const tk=(cx,lab)=>`<g>${shadowE(cx,1120,170,20,.7)}<rect x="${cx-120}" y="660" width="240" height="450" rx="22" fill="#F2F6FC" stroke="#8FA4C4" stroke-width="8"/></g>`;
  const col=['#B88B5A','#7FC0F0','#3A94F0'];
  const lvl=P(t,46.5,47.5);
  [190,540,890].forEach((cx,i)=>{
    const cid=id('tk');DEFS+=`<clipPath id="${cid}"><rect x="${cx-112}" y="668" width="224" height="434" rx="16"/></clipPath>`;
    fg+=`<rect x="${cx-120}" y="650" width="240" height="460" rx="22" fill="#F7FAFE" stroke="#8FA4C4" stroke-width="8"/>`;
    const clean=i===0?0:i===1?P(t,49.4,50.5):1;
    const wc=i===0?'#B79569':i===1?mix('#B79569','#7FC0F0',clean):'#4DA3F5';
    fg+=`<g clip-path="url(#${cid})"><rect x="${cx-112}" y="${lerp(1100,760,lvl)}" width="224" height="400" fill="${lg(lighten(wc,.2),darken(wc,.1))}" opacity=".92"/></g>`;
  });
  // filter mesh / sand layers
  fg+=`<g opacity=".9">`+[0,1,2,3,4].map(i=>`<rect x="428" y="${960+i*0}" width="224" height="0"/>`).join('')+`</g>`;
  fg+=`<rect x="436" y="940" width="208" height="46" rx="6" fill="#E9C98A"/><rect x="436" y="986" width="208" height="46" rx="6" fill="#C9A06A"/><rect x="436" y="1032" width="208" height="62" rx="6" fill="#8A7A66"/>`;
  fg+=`<path d="M82,880 L298,880" stroke="#3A4A66" stroke-width="6" stroke-dasharray="10 8"/>`;
  // dirt specks
  const dp=P(t,48.2,49.6);
  for(let i=0;i<8;i++){const sx=130+(i%4)*40,sy=lerp(760+i*14,880,P(dp,0,.4))+ (dp>.4?(dp-.4)*0:0);if(t<49.8)fg+=`<circle cx="${sx}" cy="${sy+Math.sin(t*3+i)*5}" r="9" fill="#6B4A2A" opacity="${1-P(t,49.3,49.8)}"/>`;}
  // pipes
  const pipe=(d)=>`<path d="${d}" stroke="#6F83A2" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" stroke="#BCCBE2" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
  fg+=pipe('M-40,560 L190,560 L190,640')+pipe('M310,700 Q420,700 420,760')+pipe('M660,700 Q760,700 770,760')+pipe('M890,1120 L890,1330 L130,1330');
  // city
  [[200,1390,.62,'#FFD9A0'],[420,1390,.62,'#CFE3FF'],[640,1390,.62,'#FFC6D0'],[860,1390,.62,'#D4F2C4']].forEach(([x,y,s,c])=>{fg+=house(x,y,s,c);});
  fg+=`<path d="M200,1330 L200,1380 M420,1330 L420,1380 M640,1330 L640,1380 M860,1330 L860,1380" stroke="#6F83A2" stroke-width="16"/>`;
  const [hx,hy]=keyp(t,[[T0,60,560],[47.3,190,560],[47.9,190,820],[48.6,190,880],[49.3,190,1000],[49.8,420,740],[50.4,540,780],[50.8,540,1030],[51.2,890,820],[51.8,890,1330],[52.6,620,1330]]);
  fg+=drop(hx,hy,.42,{mouth:t>50.2?'grin':'o',seed:4,glow:t>50.3?.6:0,op:t>47.4&&t<51.6?.95:1});
  if(t>50.2)for(let i=0;i<6;i++){const a=t*1.6+i;fg+=sparkle(540+Math.cos(a)*200,780+Math.sin(a)*130,.4,'#fff',.8*pop(t,50.2+i*.05),t*70);}
  let h=label('ARITMA TESİSİ 🏭','blk',200,86,pop(t,46.8,.4)*(1-P(t,49.1,49.4)),-2)+label('SÜZÜLÜR','org',200,100,pop(t,49.3,.4)*(1-P(t,50.4,50.7)),2)+label('TEMİZLENİR ✨','grn',200,100,pop(t,50.5,.4)*(1-P(t,51.9,52.3)),-2)+label('ŞEHRE DAĞILIR 🏙️','blu',200,92,pop(t,52.0,.4),2);
  return {bg,fg,h,cam};
}
function s8(t,lt){
  const T0=52.6,k=P(t,T0,59.4);const cam={z:lerp(1.1,1,eio(P(t,T0,55))),x:0,y:lerp(-60,0,eio(P(t,T0,55)))};
  let bg=kitchen(t)+dust(t,18,17,{col:'#fff',a:.5,rmin:5,rmax:16,spd:12});
  const fill=clamp(P(t,52.9,54.9)*.82,0,.82);
  let fg=faucet(540,430,t);
  const flow=P(t,52.9,54.9);
  if(flow>0&&flow<1)fg+=`<rect x="520" y="610" width="40" height="${lerp(0,700,Math.min(1,flow*5))}" rx="18" fill="${lg('#8FD6FF','#2C86EE')}" opacity=".95"/>`;
  const gp=eio(P(t,55.3,56.6));
  fg+=glassC(540,lerp(1420,1000,gp),lerp(1,1.35,gp),fill,t);
  if(t>54.9){const gb=lerp(1420,1000,gp),gs=lerp(1,1.35,gp);fg+=drop(540,gb-150*gs+Math.sin(t*3)*6,.5*gs,{mouth:'grin',seed:8,glow:.4});}
  // water cycle ring
  const rp=pop(t,56.5,.5);
  if(rp>0){const R=360,em=['☀️','☁️','🌧️','🏞️','🚰'];
    fg+=`<circle cx="540" cy="920" r="${R}" fill="none" stroke="#fff" stroke-width="14" stroke-dasharray="40 26" opacity="${.7*rp}" transform="rotate(${t*20} 540 920)"/>`;
    em.forEach((e,i)=>{const a=t*.7+i*Math.PI*2/5;fg+=`<text x="${540+Math.cos(a)*R*rp}" y="${920+Math.sin(a)*R*rp+36}" font-size="104" text-anchor="middle" font-family="Noto Color Emoji">${e}</text>`;});}
  let h=label('🚰 SONUNDA BARDAĞINDA','blk',200,70,pop(t,53.0,.4)*(1-P(t,55.4,55.7)),-2)+label('MİLYARLARCA YIL','org',200,106,pop(t,57.4,.4),2)+label('AYNI SU ♻️','grn',340,110,pop(t,58.4,.4),-2);
  return {bg,fg,h,cam};
}
function s9(t,lt){
  const T0=59.4;
  let bg=bgRect('#2F8CF0','#6CCBFF')+rays(540,1000,t,'#ffffff',.1)+dust(t,30,19,{col:'#E8F8FF',a:.6,rmin:6,rmax:24,spd:30});
  let fg=drop(540,1020,1.5,{mouth:'grin',seed:2,shadow:.6,glow:.5,rot:Math.sin(t*3)*3,eyeDx:Math.sin(t*1.5)*.4})+confetti(t,60.0,34,540,780,5);
  [[190,820,-12,59.9],[890,800,10,60.1],[160,1180,8,60.3],[920,1220,-8,60.5]].forEach(([x,y,r,t0])=>{const p=pop(t,t0,.4);if(p>0)fg+=mini(x,y+Math.sin(t*3+x)*10,p*1.4,1,r);});
  let h=label('SIRADAKİ KkONU NE OLSUN?'.replace('Kk','K'),'wht',300,62,pop(t,59.7),-2)+label('YORUMLARA YAZ 👇','org',430,92,pop(t,60.4),2);
  return {bg,fg,h,cam:{z:1,x:0,y:0}};
}
function confetti(t,t0,n,cx,cy,seed){const p=P(t,t0,t0+1.6);if(p<=0||p>=1)return '';const r=rng(seed);let g='';for(let i=0;i<n;i++){const a=r()*6.28,v=250+r()*500;const x=cx+Math.cos(a)*v*eout(p),y=cy+Math.sin(a)*v*eout(p)+500*p*p;g+=`<rect x="${x}" y="${y}" width="${16+r()*10}" height="${9+r()*8}" rx="2" fill="${['#FFC531','#FF7A12','#fff','#4BD37B','#F4626C'][i%5]}" transform="rotate(${r()*360+p*400} ${x} ${y})" opacity="${1-p*p}"/>`;}return g;}
SC=[
 {a:0,b:6.4,f:s1},{a:6.4,b:17.2,f:s2,tr:'whip'},{a:17.2,b:27.2,f:s3,tr:'iris'},{a:27.2,b:33.3,f:s4,tr:'zoom'},{a:33.3,b:40.4,f:s5,tr:'whip'},
 {a:40.4,b:46.3,f:s6,tr:'wipeup'},{a:46.3,b:52.6,f:s7,tr:'iris'},{a:52.6,b:59.4,f:s8,tr:'zoom'},{a:59.4,b:99,f:s9,tr:'whip'}];
