/* ---------------- SU HELPERS ---------------- */
function cuteHeart(x,y,s,t,erratic=0){const ph=erratic?Math.sin(t*8+Math.sin(t*3)*3*erratic):Math.sin(t*8);const b=1+0.14*Math.pow(Math.max(0,ph),3);return `<g transform="translate(${x},${y}) scale(${s*b})"><path d="M0,140 C-340,-80 -200,-380 0,-190 C200,-380 340,-80 0,140Z" fill="#E8434B"/><path d="M-130,-230 Q-200,-180 -190,-90" stroke="#FF8A8A" stroke-width="26" fill="none" stroke-linecap="round"/><circle cx="-60" cy="-80" r="26" fill="#fff"/><circle cx="60" cy="-80" r="26" fill="#fff"/><circle cx="-56" cy="-76" r="13" fill="#222"/><circle cx="64" cy="-76" r="13" fill="#222"/>${erratic?`<path d="M-40,0 l13,-10 l13,10 l14,-10 l13,10 l13,-10" stroke="#5B1B22" stroke-width="10" fill="none" stroke-linecap="round"/>`:`<path d="M-36,-10 Q0,22 36,-10" stroke="#5B1B22" stroke-width="12" fill="none" stroke-linecap="round"/>`}</g>`;}
function glass(x,y,s,lv=0.8){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-60,-120 L60,-120 L48,110 L-48,110Z" fill="#E6F6FF" opacity=".7" stroke="#fff" stroke-width="8"/><path d="M${-60+12*(1-lv)},${110-230*lv} L${60-12*(1-lv)},${110-230*lv} L48,110 L-48,110Z" fill="#7FD4FF" opacity=".85"/><path d="M-36,-90 L-30,80" stroke="#fff" stroke-width="10" opacity=".7" stroke-linecap="round"/></g>`;}
function plate(x,y,s,food=0){let g=`<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="0" rx="190" ry="56" fill="#fff"/><ellipse cx="0" cy="-4" rx="140" ry="36" fill="#EEF2F7"/>`;if(food){g+=`<ellipse cx="-50" cy="-24" rx="70" ry="34" fill="#E8B27A"/><circle cx="40" cy="-30" r="30" fill="#4BD37B"/><circle cx="76" cy="-20" r="24" fill="#5DBB4A"/><circle cx="20" cy="-14" r="14" fill="#E8434B"/>`;}return g+`</g>`;}
function battery(x,y,s,lv){const c=lv>0.5?'#4BD37B':lv>0.2?'#FFC93C':'#E8434B';return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-200" y="-100" width="400" height="200" rx="30" fill="#fff" stroke="#14151c" stroke-width="14"/><rect x="200" y="-40" width="30" height="80" rx="10" fill="#14151c"/><rect x="-180" y="-80" width="${360*lv}" height="160" rx="16" fill="${c}"/><text y="26" text-anchor="middle" font-size="72" font-weight="900" font-family="Inter" fill="#14151c">%${Math.round(lv*100)}</text></g>`;}
function liver(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-330,-60 C-320,-200 -40,-230 200,-170 C330,-140 360,-60 280,-10 C150,60 40,180 -120,160 C-260,140 -340,60 -330,-60Z" fill="#B8453A"/><path d="M-280,-80 C-240,-170 -60,-190 120,-150" stroke="#D86A5E" stroke-width="22" fill="none" stroke-linecap="round"/></g>`;}
function fatCell(x,y,s,burn,t,i){const k=1-0.3*burn;let g=`<g transform="translate(${x},${y}) scale(${s*k})"><circle r="70" fill="#FFD66B"/><circle cx="-20" cy="-22" r="20" fill="#FFF1B8"/>`;if(burn>0){const f=1+0.15*Math.sin(t*14+i);g+=`<path d="M0,-40 C-50,-90 -30,-150 0,-${190*f} C30,-150 50,-90 0,-40Z" fill="#FF7A1F" opacity="${clamp(burn*2)}"/><path d="M0,-50 C-25,-90 -15,-120 0,-${150*f} C15,-120 25,-90 0,-50Z" fill="#FFC531" opacity="${clamp(burn*2)}"/>`;}return g+`</g>`;}
function ketone(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})"><polygon points="0,-24 21,-12 21,12 0,24 -21,12 -21,-12" fill="#4BD37B" stroke="#2E9C55" stroke-width="5"/></g>`;}
function arm(x,y,s,mus){const bul=lerp(22,95,mus);return `<g transform="translate(${x},${y}) scale(${s})"><path d="M0,0 L320,0" stroke="#F6C7A1" stroke-width="${lerp(70,120,mus)}" stroke-linecap="round"/><ellipse cx="170" cy="${-30-bul*0.3}" rx="${110}" ry="${bul}" fill="#F6C7A1"/><path d="M320,0 L360,-300" stroke="#F6C7A1" stroke-width="${lerp(60,90,mus)}" stroke-linecap="round"/><circle cx="365" cy="-330" r="62" fill="#F6C7A1"/><path d="M0,0 L-80,0" stroke="#4C7BD9" stroke-width="160" stroke-linecap="round"/></g>`;}
function star5(x,y,r,col){let p='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*0.45:r;p+=(i?'L':'M')+(x+Math.cos(a)*rr).toFixed(1)+','+(y+Math.sin(a)*rr).toFixed(1);}return `<path d="${p}Z" fill="${col}"/>`;}
function scale(x,y,s,val,col='#fff'){return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-170" y="-30" width="340" height="60" rx="20" fill="#C9CED8"/><rect x="-110" y="-10" width="220" height="70" rx="14" fill="#14151c"/><text y="45" text-anchor="middle" font-size="52" font-weight="900" font-family="Inter" fill="${col}">${val}</text></g>`;}
function wideGuy(o,sx){return `<g transform="translate(${o.x},0) scale(${sx},1) translate(${-o.x},0)">`+guy(o)+`</g>`;}
function dayHud(t,txt,prog){return `<div class="hud" style="transform:translateX(-50%)"><div class="hudpill">🍽️ ${txt} <small>YEMEKSİZ</small></div><div class="bar"><i style="width:${prog*100}%"></i></div></div>`;}

/* ---------------- SCENES ---------------- */
const SC=[
 {a:0,b:3.1,f:e1},{a:3.1,b:12.0,f:e2},{a:12.0,b:22.1,f:e3},{a:22.1,b:25.9,f:e4},{a:25.9,b:33.3,f:e5},{a:33.3,b:38.9,f:e6},
 {a:38.9,b:48.9,f:e7},{a:48.9,b:54.6,f:e8},{a:54.6,b:99,f:e9}];
function kitchen(t,tint=0){let g=`<rect width="1080" height="1920" fill="${mix('#BFE6F5','#A9C3D6',tint)}"/>`;for(let i=0;i<9;i++)for(let j=0;j<6;j++)g+=`<rect x="${j*190+10}" y="${i*140+10}" width="170" height="120" rx="12" fill="#fff" opacity=".18"/>`;g+=`<rect y="1180" width="1080" height="740" fill="#C7864A"/><rect y="1180" width="1080" height="40" fill="#A86B37"/>`;return g;}
function e1(t){
  let g=kitchen(t);
  g+=guy({x:540,y:900,s:1.0,mouth:'flat',armL:-30,armR:20,eyeDy:.6});
  g+=`<rect x="60" y="1150" width="960" height="60" rx="20" fill="#8A5A3C"/>`+plate(440,1140,1)+glass(760,1040,.9,.85);
  const q=pop(t,1.1);if(q>0)g+=`<text x="440" y="1080" text-anchor="middle" font-size="${90*q}" font-weight="900" font-family="Inter" fill="#14151c" opacity=".5">?</text>`;
  let h=label('SADECE SU İÇEREK','blk',300,80,pop(t,.05),-2)+label('YAŞASAYDIN','blk',420,80,pop(t,.65),1)+label('NE OLURDU?','org',560,100,pop(t,1.75),-1);
  return {g,h};
}
function e2(t){
  let g=kitchen(t);
  if(t<7.6){
    g+=liver(540,820,1.15*pop(t,3.15));
    const lv=1-eio(P(t,5.5,7.4));
    g+=battery(540,830,.9*pop(t,3.3),lv);
    let h=dayHud(t,'1. GÜN',P(t,3.1,12)/60*1)+labelAt('ŞEKER DEPOSU','wht',540,1080,52,pop(t,5.55),-2)+labelAt('KARACİĞER','red',540,560,50,pop(t,4.9),2);
    return {g,h};
  }
  const an=P(t,8.7,9.2);
  g+=guy({x:540,y:900+Math.sin(t*20)*3*an,s:1.0,mouth:an>0?'wavy':'flat',bags:.2,armL:-20,armR:-20,eyeDx:Math.sin(t*3)*.4});
  if(an>0)g+=`<path d="M410,700 L470,740 M670,700 L610,740" stroke="#4a2e22" stroke-width="12" stroke-linecap="round"/>`;
  g+=`<rect x="60" y="1150" width="960" height="60" rx="20" fill="#8A5A3C"/>`+plate(540,1140,1);
  const gr=pop(t,7.7);
  if(gr>0)g+=`<g transform="translate(${540+Math.sin(t*30)*6},1050) rotate(${Math.sin(t*12)*5}) scale(${gr})"><text text-anchor="middle" font-size="80" font-weight="900" font-family="Inter" fill="#E8434B" stroke="#fff" stroke-width="10" paint-order="stroke">GURRR~</text></g>`;
  if(an>0)g+=`<g opacity="${an}">${[0,1,2].map(i=>{const p=((t*1.2+i/3)%1);return `<circle cx="${480+i*60}" cy="${560-p*120}" r="${18+p*20}" fill="#555" opacity="${0.5*(1-p)}"/>`;}).join('')}</g>`;
  let h=dayHud(t,'1. GÜN',0.02)+labelAt('😠 AÇLIK','org',540,1660,60,pop(t,10.3));
  return {g,h};
}
function e3(t){
  let g=`<rect width="1080" height="1920" fill="#FFE8B8"/>`+rays(540,900,t,'#FFF2D2',1);
  if(t<18.25){
    const r=rng(2);const burn=P(t,14.3,15.2);
    for(let i=0;i<9;i++){const x=200+(i%3)*340+r()*40,y=620+Math.floor(i/3)*280+r()*40;g+=fatCell(x,y,1.35*pop(t,13.9+i*0.05),burn*clamp(1-((i*0.13)%0.5)),t,i);}
    let h=dayHud(t,'3. GÜN',0.05)+labelAt('YAĞ YAKIMI 🔥','org',540,1660,60,pop(t,14.4))+label('KETOZİS','red',420,96,pop(t,16.6),-2);
    return {g,h};
  }
  g+=brain({x:540,y:820,s:.85,eyes:'open',mouth:'smile',t});
  // fat cells bottom producing ketones
  for(let i=0;i<4;i++)g+=fatCell(180+i*240,1320,.7,1,t,i);
  for(let i=0;i<14;i++){const p=((t*0.6+i/14)%1);const sx=180+(i%4)*240,sy=1250;const x=lerp(sx,540+(i%3-1)*120,p),y=lerp(sy,980,p)-Math.sin(p*Math.PI)*80;g+=ketone(x,y,.9*pop(t,19.5));}
  let h=dayHud(t,'3. GÜN',0.05)+labelAt('KETONLAR','blu',820,1120,48,pop(t,19.9),3)+label('🧠 KETON YAKITI','blk',420,72,pop(t,18.35),-2);
  return {g,h};
}
function e4(t){
  let g=`<rect width="1080" height="1920" fill="#FFD6DC"/>`+rays(540,900,t,'#FFE3E7',1);
  const m=1-eio(P(t,24.0,25.3));
  g+=arm(330,1080,1.3,m);
  if(t>24){for(let i=0;i<8;i++){const p=((t*0.9+i/8)%1);g+=`<circle cx="${470+Math.cos(i)*80+p*120}" cy="${950-p*200}" r="${10+(i%3)*5}" fill="#E8434B" opacity="${(1-p)*0.8}"/>`;}}
  let h=dayHud(t,'10. GÜN',0.17)+label('KAS KAYBI 💪↘','red',420,80,pop(t,23.98),-2);
  return {g,h};
}
function e5(t){
  let g=`<rect width="1080" height="1920" fill="#D6E4F0"/>`+rays(540,900,t,'#E2ECF5',1);
  if(t<29.2){
    // salt + mineral bars
    g+=`<g transform="translate(260,860) scale(${pop(t,27.0)})"><rect x="-90" y="-60" width="180" height="260" rx="40" fill="#fff" stroke="#14151c" stroke-width="10"/><path d="M-90,-60 Q0,-170 90,-60Z" fill="#C9CED8" stroke="#14151c" stroke-width="10"/>${[-30,0,30].map(x=>`<circle cx="${x}" cy="-90" r="8" fill="#14151c"/>`).join('')}<text y="110" text-anchor="middle" font-size="56" font-weight="900" font-family="Inter" fill="#14151c">TUZ</text></g>`;
    const dec=eio(P(t,27.4,28.8));
    [['Na','#FFC531'],['K','#4BD37B'],['Mg','#2F7BF0']].forEach(([n,c],i)=>{const x=560+i*170;const hgt=lerp(420,120,dec)*(1-i*0.08);g+=`<rect x="${x}" y="${1100-hgt}" width="110" height="${hgt}" rx="16" fill="${c}"/><text x="${x+55}" y="1170" text-anchor="middle" font-size="54" font-weight="900" font-family="Inter" fill="#14151c">${n}</text>`;});
    let h=dayHud(t,'3. HAFTA',0.4)+labelAt('MİNERALLER ↓','red',720,1300,52,pop(t,27.5),2);
    return {g,h};
  }
  g+=guy({x:330,y:960,s:.85,legs:true,rot:Math.sin(t*2.6)*8,lid:.45,bags:.8,pale:.55,mouth:'wavy',eyeDx:Math.sin(t*4)*.8,armL:20,armR:20});
  for(let i=0;i<4;i++){const a=t*3+i*Math.PI/2;g+=star5(330+Math.cos(a)*150+Math.sin(t*2.6)*20,700+Math.sin(a)*40,26,'#FFC531');}
  const hp=pop(t,30.95);
  if(hp>0){g+=cuteHeart(810,820,.55*hp,t,1);let d='M560,1250';for(let x=560;x<=1060;x+=8){const ph=((x-560)/120-t*1.8+Math.sin(x/30)*0.3)%1;const p=ph<0?ph+1:ph;let y=1250;if(p>0.48&&p<0.53)y-=150*Math.sin((p-0.48)/0.05*Math.PI)*(0.6+0.4*Math.sin(x));d+=` L${x},${y}`;}g+=`<path d="${d}" stroke="#E8434B" stroke-width="9" fill="none" opacity="${hp}"/>`;}
  let h=dayHud(t,'3. HAFTA',0.4)+labelAt('😵 BAŞ DÖNMESİ','wht',330,520,50,pop(t,29.25),-3)+labelAt('⚠️ KALP RİTMİ','red',800,1420,50,pop(t,31.0),2);
  return {g,h};
}
function e6(t){
  let g=`<rect width="1080" height="1920" fill="#C7B4F4"/>`+rays(540,900,t,'#D6C7FA',1);
  const cp=pop(t,33.4);
  const months=t<37.6?1:2;
  g+=`<g transform="translate(540,880) scale(${cp}) rotate(-3)"><rect x="-260" y="-260" width="520" height="560" rx="40" fill="#fff"/><rect x="-260" y="-260" width="520" height="140" rx="40" fill="#E8434B"/><rect x="-260" y="-160" width="520" height="40" fill="#E8434B"/><circle cx="-140" cy="-260" r="22" fill="#14151c"/><circle cx="140" cy="-260" r="22" fill="#14151c"/><text y="-160" text-anchor="middle" font-size="64" font-weight="900" fill="#fff" font-family="Inter">AY</text><text y="140" text-anchor="middle" font-size="${t>37.2?300:260}" font-weight="900" fill="#14151c" font-family="Inter">${t<37.2?'?':months===1?'1':'1–2'}</text></g>`;
  if(t>35.4)g+=guy({x:200,y:1340,s:.45,legs:true,mouth:'flat',armL:20,armR:20})+guy({x:880,y:1340,s:.45,legs:true,shirt:'#E8434B',mouth:'flat',armL:20,armR:20});
  let h=label('⏳ NE KADAR?','blk',380,80,pop(t,33.4),-2)+labelAt('kişiden kişiye değişir','wht',540,1640,46,pop(t,35.5),2);
  return {g,h};
}
function e7(t){
  let g=`<rect width="1080" height="1920" fill="#FFD866"/>`+rays(540,900,t,'#FFE592',1);
  const tr=pop(t,38.95)*(1-P(t,40.2,40.45));
  if(tr>0.01)g+=trophy(540,900,1.5*tr);
  const pp=eout(P(t,40.4,40.9));
  if(pp>0){
    const kg=Math.round(lerp(207,82,eio(P(t,46.8,47.8))));
    const sx=lerp(1.75,1.0,eio(P(t,46.8,47.8)));
    const fid=id('sep');DEFS+=`<filter id="${fid}"><feColorMatrix type="matrix" values="0.39 0.77 0.19 0 0  0.35 0.69 0.17 0 0  0.27 0.53 0.13 0 0  0 0 0 1 0"/></filter>`;
    const cid=id('pc');DEFS+=`<clipPath id="${cid}"><rect x="-230" y="-260" width="460" height="420"/></clipPath>`;
    g+=`<g transform="translate(${lerp(-400,380,pp)},860) rotate(-4)"><rect x="-265" y="-295" width="530" height="620" rx="10" fill="#fff"/><g clip-path="url(#${cid})"><g filter="url(#${fid})"><rect x="-230" y="-260" width="460" height="420" fill="#9FB7D9"/>${wideGuy({x:0,y:40,s:.8,mouth:'smile',shirt:'#C24B3E'},sx)}</g></g><text x="0" y="230" text-anchor="middle" font-size="44" font-weight="900" font-family="Inter" fill="#14151c">Angus Barbieri</text><text x="0" y="285" text-anchor="middle" font-size="46" font-weight="900" font-family="Inter" fill="#E8434B">${kg} kg</text></g>`;
  }
  const cp=pop(t,45.0);
  if(cp>0){const day=Math.round(382*eout(P(t,45.25,46.1)));g+=`<g transform="translate(830,800) scale(${cp}) rotate(4)"><rect x="-170" y="-180" width="340" height="360" rx="26" fill="#fff"/><rect x="-170" y="-180" width="340" height="100" rx="26" fill="#E8434B"/><rect x="-170" y="-110" width="340" height="30" fill="#E8434B"/><text x="0" y="-112" text-anchor="middle" font-size="44" font-weight="900" fill="#fff" font-family="Inter">GÜN</text><text x="0" y="110" text-anchor="middle" font-size="150" font-weight="900" fill="#14151c" font-family="Inter">${day}</text></g>`;}
  let h=label('🏆 REKOR','blk',330,70,pop(t,38.95)*(1-P(t,40.2,40.35)),-2)+label('1965','blk',330,110,pop(t,40.45),-3);
  h+=labelAt('🩺 doktor gözetiminde','blu',540,1640,46,pop(t,42.9),-2)+labelAt('💊 vitamin takviyesi','wht',540,1740,46,pop(t,43.9),2);
  h+=labelAt('−125 kg','org',830,1080,62,pop(t,46.9),3);
  return {g,h};
}
function e8(t){
  let g=`<rect width="1080" height="1920" fill="#F3E2C4"/>`;
  g+=`<rect y="1350" width="1080" height="570" fill="#C7864A"/>`;
  g+=wideGuy({x:300,y:930,s:.8,legs:true,mouth:'smile',armL:20,armR:20,shirt:'#C24B3E'},1.75)+scale(300,1290,1.2*pop(t,49.95),'207 kg');
  const nb=pop(t,51.9);
  if(nb>0){const warn=P(t,53.0,53.4);g+=guy({x:790,y:930,s:.8*nb,legs:true,mouth:warn>0?'o':'smile',pale:.3*warn,armL:20,armR:20})+scale(790,1290,1.2*nb,'70 kg');}
  let h=labelAt('başlangıçta','wht',300,500,46,pop(t,49.3),-2)+labelAt('normal biri','wht',790,500,46,pop(t,51.95),2)+label('☠️ ÖLÜMCÜL','red',1660,80,pop(t,53.06),-2);
  return {g,h};
}
function e9(t){
  let g=kitchen(t);
  if(t<56.7){
    const w=pop(t,55.2);
    g+=`<g transform="translate(540,880) scale(${w}) rotate(${Math.sin(t*10)*3})"><path d="M0,-300 L320,240 L-320,240Z" fill="#FFC531" stroke="#14151c" stroke-width="22" stroke-linejoin="round"/><rect x="-24" y="-150" width="48" height="230" rx="20" fill="#14151c"/><circle cx="0" cy="160" r="30" fill="#14151c"/></g>`;
    let h=label('SAKIN DENEME!','red',380,100,pop(t,55.25),-2);
    return {g,h};
  }
  g+=guy({x:540,y:900,s:1.0,mouth:'smile',armL:-30,armR:-30});
  g+=`<rect x="60" y="1150" width="960" height="60" rx="20" fill="#8A5A3C"/>`+plate(440,1140,1,1)+glass(760,1040,.9,.85);
  let h=label('SIRADAKİ KONU NE OLSUN?','wht',330,58,pop(t,56.8),-2)+label('YORUMLARA YAZ 👇','org',440,80,pop(t,57.3),2);
  return {g,h};
}

/* ---------------- CAPTIONS ---------------- */
let WORDS=[];const HL=new Set(['24','ketozis','ketonlarla','kaslarını','ay','382','125','207','ölümcül','sakın']);
function setWords(w){WORDS=w.map(x=>[x[0]==="1965'te"?"1965'te":x[0],x[1],x[2]]);}
