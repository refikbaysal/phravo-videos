/* ---------------- DÜNYA HELPERS ---------------- */
const CONT=[[0.2,-0.35,95,70,'#6CC24A',1],[0.9,-0.1,120,150,'#6CC24A',2],[1.35,0.35,70,90,'#E8C26A',3],[2.1,-0.45,150,80,'#6CC24A',4],[2.6,0.1,90,120,'#6CC24A',5],[3.4,-0.25,110,90,'#E8C26A',6],[4.0,0.4,80,70,'#6CC24A',7],[4.7,-0.05,140,110,'#6CC24A',8],[5.5,0.3,90,90,'#E8C26A',9],[5.9,-0.5,70,50,'#6CC24A',10]];
const TR_LON=1.05,TR_LAT=-0.42;
function blob(rx,ry,seed){const r=rng(seed);const N=14;let pts=[];const ph=[r()*6,r()*6];for(let i=0;i<N;i++){const a=i/N*Math.PI*2;const k=0.75+0.35*r();pts.push([Math.cos(a)*rx*k,Math.sin(a)*ry*k]);}
  let d=`M${(pts[0][0]+pts[1][0])/2},${(pts[0][1]+pts[1][1])/2}`;for(let i=1;i<=N;i++){const p=pts[i%N],q=pts[(i+1)%N];d+=` Q${p[0].toFixed(1)},${p[1].toFixed(1)} ${((p[0]+q[0])/2).toFixed(1)},${((p[1]+q[1])/2).toFixed(1)}`;}return d+'Z';}
function wrapA(a){while(a>Math.PI)a-=2*Math.PI;while(a<-Math.PI)a+=2*Math.PI;return a;}
function globe(x,y,R,rot,o={}){
  const d=Object.assign({night:0,pin:0,poles:0,hotcold:0,atmo:1,face:null},o);
  const cid=id('gl');DEFS+=`<clipPath id="${cid}"><circle cx="0" cy="0" r="${R}"/></clipPath>`;
  let g=`<g transform="translate(${x},${y})">`;
  if(d.atmo) g+=`<circle r="${R+40}" fill="#7FD4FF" opacity=".18"/><circle r="${R+20}" fill="#7FD4FF" opacity=".22"/>`;
  g+=`<circle r="${R}" fill="#3FA0F0"/><g clip-path="url(#${cid})">`;
  const lp=d.poles;
  CONT.forEach(([lon,lat,rx,ry,col,seed])=>{
    const th=wrapA(lon-rot); if(Math.abs(th)>Math.PI/2+0.3)return;
    const cx=R*Math.sin(th), sx=Math.max(0.05,Math.cos(th)), cy=lat*R*(1-lp*0.6);
    g+=`<path d="${blob(rx*R/400,ry*R/400,seed)}" transform="translate(${cx},${cy}) scale(${sx},1)" fill="${col}" opacity="${1-lp*0.3}"/>`;
  });
  if(lp>0){ // equatorial supercontinent
    const h=R*0.55*lp;
    let top=`M${-R},${-h}`;for(let i=0;i<=40;i++){const xx=-R+2*R*i/40;top+=` L${xx},${-h+Math.sin(i*1.3)*12*lp}`;}
    let bot='';for(let i=40;i>=0;i--){const xx=-R+2*R*i/40;bot+=` L${xx},${h+Math.cos(i*1.1)*12*lp}`;}
    g+=`<path d="${top}${bot}Z" fill="#C9A15B" opacity="${lp}"/><path d="${top}${bot}Z" fill="#6CC24A" opacity="${0.35*lp}"/>`;
  }
  if(d.hotcold>0){g+=`<rect x="${-R}" y="${-R}" width="${R}" height="${2*R}" fill="#FF5A2E" opacity="${0.45*d.hotcold}"/><rect x="0" y="${-R}" width="${R}" height="${2*R}" fill="#E8F6FF" opacity="${0.6*d.hotcold}"/>`;}
  // ice caps
  g+=`<ellipse cx="0" cy="${-R}" rx="${R*0.55}" ry="${R*0.14}" fill="#fff" opacity=".9"/><ellipse cx="0" cy="${R}" rx="${R*0.6}" ry="${R*0.14}" fill="#fff" opacity=".9"/>`;
  // shading
  g+=`<circle cx="${R*0.35}" cy="${R*0.3}" r="${R*1.05}" fill="none" stroke="#0a1a40" stroke-width="${R*0.35}" opacity=".18"/>`;
  if(d.night>0) g+=`<rect x="0" y="${-R}" width="${R}" height="${2*R}" fill="#0a0f2a" opacity="${0.62*d.night}"/>`;
  g+=`</g>`;
  if(d.pin>0){const th=wrapA(TR_LON-rot);if(Math.abs(th)<Math.PI/2){const px=R*Math.sin(th),py=TR_LAT*R;const k=back(clamp(d.pin));g+=`<g transform="translate(${px},${py}) scale(${k})"><path d="M0,0 C-30,-40 -34,-60 -34,-74 A34,34 0 1,1 34,-74 C34,-60 30,-40 0,0Z" fill="#E8434B" stroke="#fff" stroke-width="6"/><circle cx="0" cy="-74" r="13" fill="#fff"/></g>`;}}
  if(d.face){g+=`<g opacity=".95"><circle cx="-${R*.28}" cy="-${R*.05}" r="${R*.09}" fill="#fff"/><circle cx="${R*.28}" cy="-${R*.05}" r="${R*.09}" fill="#fff"/><circle cx="-${R*.27}" cy="-${R*.03}" r="${R*.045}" fill="#222"/><circle cx="${R*.29}" cy="-${R*.03}" r="${R*.045}" fill="#222"/>${d.face==='smile'?`<path d="M-${R*.18},${R*.18} Q0,${R*.32} ${R*.18},${R*.18}" stroke="#222" stroke-width="${R*.03}" fill="none" stroke-linecap="round"/>`:`<ellipse cx="0" cy="${R*.22}" rx="${R*.07}" ry="${R*.09}" fill="#5B2730"/>`}</g>`;}
  return g+`</g>`;
}
function space(t,seed=21){let g=`<rect width="1080" height="1920" fill="#141B3D"/>`;const r=rng(seed);for(let i=0;i<90;i++)g+=`<circle cx="${r()*1080}" cy="${r()*1920}" r="${1.5+r()*3.5}" fill="#fff" opacity="${.25+.35*Math.sin(t*2+i)}"/>`;return g;}
function speedLines(t,n,col,op,spd=2400,dir=-1,seed=3,y0=0,y1=1920){const r=rng(seed);let g='';for(let i=0;i<n;i++){const y=y0+r()*(y1-y0),L=120+r()*260,ph=r()*2000;let x=((ph+t*spd)%2400)-600;if(dir<0)x=1080-x;g+=`<rect x="${x}" y="${y}" width="${L}" height="${6+r()*6}" rx="5" fill="${col}" opacity="${op}"/>`;}return g;}
function cloud(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="0" cy="0" rx="110" ry="50" fill="#fff"/><circle cx="-40" cy="-30" r="50" fill="#fff"/><circle cx="35" cy="-40" r="60" fill="#fff"/></g>`;}
function house(x,y,s,rot=0,col='#F6D58A',roof='#E86A5A'){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-90" y="-120" width="180" height="140" fill="${col}"/><path d="M-115,-115 L0,-210 L115,-115Z" fill="${roof}"/><rect x="-25" y="-50" width="50" height="70" fill="#8A5A3C"/><rect x="-70" y="-95" width="40" height="36" fill="#7CC6F2"/><rect x="30" y="-95" width="40" height="36" fill="#7CC6F2"/></g>`;}
function car(x,y,s,rot=0,col='#E8434B'){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><path d="M-120,0 L-120,-50 Q-110,-70 -70,-72 L-40,-110 L50,-110 L85,-72 Q120,-70 125,-40 L125,0Z" fill="${col}"/><path d="M-30,-100 L40,-100 L65,-72 L-55,-72Z" fill="#BFE6FF"/><circle cx="-70" cy="0" r="28" fill="#2A2A35"/><circle cx="70" cy="0" r="28" fill="#2A2A35"/><circle cx="-70" cy="0" r="11" fill="#bbb"/><circle cx="70" cy="0" r="11" fill="#bbb"/></g>`;}
function tree(x,y,s,rot=0,bend=0){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${s})"><rect x="-14" y="-120" width="28" height="130" fill="#8A5A3C" transform="skewX(${bend*0.5})"/><g transform="translate(${bend*1.6},0)"><circle cx="0" cy="-170" r="80" fill="#4FAE4A"/><circle cx="-50" cy="-130" r="55" fill="#5DBB4A"/><circle cx="50" cy="-130" r="55" fill="#5DBB4A"/></g></g>`;}
function sunG(x,y,r,t){let g=`<g transform="translate(${x},${y})"><circle r="${r*1.5}" fill="#FFD23F" opacity=".15"/><circle r="${r*1.25}" fill="#FFD23F" opacity=".25"/>`;for(let i=0;i<12;i++)g+=`<rect x="-10" y="${-r*1.45}" width="20" height="${r*0.3}" rx="10" fill="#FFC531" transform="rotate(${i*30+t*20})"/>`;return g+`<circle r="${r}" fill="#FFD23F"/></g>`;}
function thermo(x,y,lv,col){return `<g transform="translate(${x},${y})"><rect x="-26" y="-220" width="52" height="240" rx="26" fill="#fff"/><circle cx="0" cy="30" r="44" fill="#fff"/><circle cx="0" cy="30" r="32" fill="${col}"/><rect x="-14" y="${10-200*lv}" width="28" height="${200*lv+20}" rx="14" fill="${col}"/></g>`;}
function arrowCurve(x,y,R,a0,a1,col,w=18){const p=a=>[x+Math.cos(a)*R,y+Math.sin(a)*R];const A=p(a0),B=p(a1);const big=Math.abs(a1-a0)>Math.PI?1:0;const ang=a1+Math.PI/2;const hx=B[0],hy=B[1];return `<path d="M${A[0]},${A[1]} A${R},${R} 0 ${big},1 ${B[0]},${B[1]}" stroke="${col}" stroke-width="${w}" fill="none" stroke-linecap="round"/><path d="M${hx+Math.cos(ang)*40},${hy+Math.sin(ang)*40} L${hx+Math.cos(ang+2.4)*36},${hy+Math.sin(ang+2.4)*36} L${hx+Math.cos(ang-2.4)*36},${hy+Math.sin(ang-2.4)*36}Z" fill="${col}"/>`;}
function stopSign(x,y,s){let pts=[];for(let i=0;i<8;i++){const a=(i*45+22.5)*Math.PI/180;pts.push((Math.cos(a)*120).toFixed(1)+','+(Math.sin(a)*120).toFixed(1));}return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-10" y="100" width="20" height="220" fill="#9BA3B2"/><polygon points="${pts.join(' ')}" fill="#E8434B" stroke="#fff" stroke-width="12"/><text y="22" text-anchor="middle" font-size="66" font-weight="900" fill="#fff" font-family="Inter">DUR!</text></g>`;}
function ground(sky='#8FD3FF',gr='#7DCB5A'){return `<rect width="1080" height="1920" fill="${sky}"/><rect y="1320" width="1080" height="600" fill="${gr}"/><rect y="1320" width="1080" height="24" fill="#5DAE45"/><rect y="1500" width="1080" height="130" fill="#6b6f7b"/><g fill="#fff">${[0,1,2,3,4,5].map(i=>`<rect x="${i*200+20}" y="1558" width="110" height="14" rx="7"/>`).join('')}</g>`;}

/* ---------------- SCENES ---------------- */
const SC=[
 {a:0,b:3.0,f:d1},{a:3.0,b:8.1,f:d2},{a:8.1,b:14.8,f:d3},{a:14.8,b:21.0,f:d4},{a:21.0,b:28.0,f:d5},{a:28.0,b:32.0,f:d6},
 {a:32.0,b:39.9,f:d7},{a:39.9,b:43.2,f:d8},{a:43.2,b:47.5,f:d9},{a:47.5,b:52.8,f:d10},{a:52.8,b:99,f:d11}];
function d1(t){
  let g=space(t);const z=lerp(1.1,1,eout(P(t,0,3)));
  g+=`<g transform="translate(540,1000) scale(${z}) translate(-540,-1000)">`+globe(540,1250,380,t*0.7,{})+guy({x:540,y:1250-380-150,s:.36,legs:true,mouth:'smile',armL:40,armR:40})+`</g>`;
  let h=label('DÜNYA BİR ANDA','blk',290,82,pop(t,.05),-2)+label('DÖNMEYİ DURSAYDI','blk',410,82,pop(t,.45),1)+label('NE OLURDU?','org',560,104,pop(t,1.65),-1);
  return {g,h};
}
function d2(t){
  let g=space(t,5);
  const rot=TR_LON-0.6+(t-3)*0.25;
  g+=globe(540,1000,400,rot,{pin:P(t,4.25,4.6)*3});
  const ar=P(t,3.2,3.8);
  if(ar>0)g+=`<g opacity="${ar}">`+arrowCurve(540,1000,470,Math.PI*0.62,Math.PI*0.62+1.2*ar,'#FFC531',20)+arrowCurve(540,1000,470,-Math.PI*0.38,-Math.PI*0.38+1.2*ar,'#FFC531',20)+`</g>`;
  g+=speedLines(t,10,'#fff',0.12*P(t,5.5,6),1600,1,9,700,1300);
  let h=labelAt('📍 TÜRKİYE','wht',540,1650,50,pop(t,4.3));
  h+=label('1.300 km/sa','org',360,110,pop(t,5.55),-3);
  return {g,h};
}
function d3(t){
  let g='';
  if(t<10.35){
    g+=ground()+cloud(250,420,1)+cloud(820,560,.8)+house(170,1320,.9)+house(880,1320,.8,0,'#BFE6FF','#2F7BF0')+tree(640,1320,.9);
    const lift=P(t,9.85,10.35);
    const gx=380+eio(lift)*900, gy=1000-eio(lift)*150;
    g+=guy({x:gx,y:gy,s:.78,legs:true,mouth:t>9.2?'o':'smile',lid:0,armL:lerp(12,150,lift),armR:lerp(12,60,lift),rot:lift*70,eyeDx:t>9.2?1:0});
    if(lift>0)g+=speedLines(t,14,'#fff',0.7*lift,2600,1,4,700,1400);
    const ss=pop(t,9.15);
    if(ss>0)g+=stopSign(800,520,ss*(t<10.2?1:1));
  } else {
    const s=P(t,10.35,10.7);
    g+=`<rect width="1080" height="1920" fill="#7CC6F2"/>`;
    const r=rng(8);for(let i=0;i<7;i++){const ph=r()*1600;const x=1300-((ph+t*1800)%1900);g+=cloud(x,250+r()*1300,0.6+r()*0.6);}
    g+=speedLines(t,26,'#fff',0.75,3200,-1,6);
    g+=guy({x:520+Math.sin(t*9)*6,y:950+Math.sin(t*7)*10,s:.85,legs:true,rot:80,mouth:'o',armL:170,armR:170,eyeDx:.6,eyeDy:-.3,mess:.8});
    g+=speedLines(t,8,'#fff',0.5,3600,-1,12,800,1150);
  }
  let h='';
  if(t>10.35){h+=labelAt('🔊 SES HIZINDAN HIZLI','red',540,420,54,pop(t,11.5),-2);h+=labelAt('DOĞU ➜','blk',780,1320,64,pop(t,13.1),3);}
  return {g,h};
}
function flyObj(t,t0,y,fn,spd=1100){const x=1250-(t-t0)*spd*-1;return null;}
function d4(t){
  let g=`<rect width="1080" height="1920" fill="#7CC6F2"/>`;
  const r=rng(18);for(let i=0;i<6;i++){const ph=r()*1600;const x=1300-((ph+t*1500)%1900);g+=cloud(x,250+r()*1300,0.5+r()*0.5);}
  g+=speedLines(t,22,'#fff',0.6,3200,-1,7);
  // little guy flying in distance
  g+=guy({x:lerp(300,760,P(t,14.8,21)),y:520+Math.sin(t*6)*12,s:.35,legs:true,rot:80,mouth:'o',armL:170,armR:170});
  const objs=[[16.95,'house',1000,0],[17.75,'car',1250,1],[18.35,'tree',780,2],[19.75,'house',600,3],[19.8,'car',1450,4],[19.9,'tree',1150,5],[20.0,'car',820,6],[20.05,'house',1350,7]];
  objs.forEach(([t0,k,y,i])=>{if(t<t0-0.05)return;const tt=t-t0;const x=-250+tt*(i<3?520:900);const rot=tt*(140+i*30)*(i%2?1:-1);const s=i<3?1.1:0.75;
    g+= k==='house'?house(x,y,s,rot,i%2?'#BFE6FF':'#F6D58A',i%2?'#2F7BF0':'#E86A5A'):k==='car'?car(x,y,s,rot,['#E8434B','#FFC531','#4BD37B','#2F7BF0'][i%4]):tree(x,y,s,rot);});
  let h=labelAt('🏠 BİNALAR','wht',300,1660,50,pop(t,16.95)*(1-P(t,19.7,19.8)),-3)+labelAt('🚗 ARABALAR','wht',540,1760,50,pop(t,17.8)*(1-P(t,19.7,19.8)),2)+labelAt('🌳 AĞAÇLAR','wht',790,1660,50,pop(t,18.4)*(1-P(t,19.7,19.8)),-2);
  h+=label('HEPSİ!','red',1700,110,pop(t,19.75),-4);
  return {g,h};
}
function d5(t){
  let g='';
  if(t<23.85){
    g+=space(t,33);
    g+=globe(540,1000,330,0.9,{atmo:0,face:'o'});
    // atmosphere swirling
    const r=rng(40);for(let i=0;i<14;i++){const a0=r()*Math.PI*2+t*1.8;const R=380+r()*70;g+=arrowCurve(540,1000,R,a0,a0+0.6,'#BFEFFF',8).replace(/<path/g,'<path opacity=".75"');}
    let h=labelAt('ATMOSFER 💨','blu',540,520,60,pop(t,21.15));
    return {g,h};
  }
  const k=P(t,26.35,26.9);
  g+=ground('#A9D9F5','#8CCB6A');
  g+=tree(150,1320,.9,0,20+30*k+Math.sin(t*20)*8)+tree(930,1320,.8,0,20+30*k+Math.sin(t*22)*8);
  g+=speedLines(t,18+20*k,'#fff',0.5+0.3*k,2800,1,13,300,1450);
  // panel with bars
  const pp=pop(t,23.9);
  g+=`<g transform="translate(540,820) scale(${pp}) translate(-540,-820)"><rect x="90" y="520" width="900" height="600" rx="40" fill="#fff"/>`;
  const b1=eout(P(t,24.2,24.7)), b2=eout(P(t,25.05,25.9));
  g+=`<text x="140" y="620" font-size="44" font-weight="900" font-family="Inter" fill="#14151c">🌀 En güçlü kasırga</text><rect x="140" y="650" width="${190*b1}" height="90" rx="20" fill="#FFC93C"/><text x="${150+190*b1}" y="712" font-size="40" font-weight="800" font-family="Inter" fill="#555" opacity="${b1}"> ~345 km/sa</text>`;
  g+=`<text x="140" y="850" font-size="44" font-weight="900" font-family="Inter" fill="#14151c">💨 Bu rüzgâr</text><rect x="140" y="880" width="${800*b2}" height="90" rx="20" fill="#E8434B"/><text x="${800*b2+110}" y="942" text-anchor="end" font-size="44" font-weight="900" font-family="Inter" fill="#fff" opacity="${b2}">~1.300 km/sa</text>`;
  g+=`<text x="540" y="1070" text-anchor="middle" font-size="40" font-weight="800" font-family="Inter" fill="#E8434B" opacity="${P(t,25.6,25.9)}">≈ 4 kat daha hızlı!</text></g>`;
  if(k>0)g+=car(lerp(-200,1300,P(t,26.6,27.9)),1480,.8,P(t,26.6,27.9)*500,'#2F7BF0')+house(lerp(-250,1300,P(t,26.9,28)),1250,.7,P(t,26.9,28)*-400);
  return {g,h:''};
}
function d6(t){
  let g=`<rect width="1080" height="1920" fill="#5E7FB0"/>`;
  g+=`<rect y="1400" width="1080" height="520" fill="#4b5563"/>`;
  // skyline
  const bl=[[40,180,520],[200,150,700],[330,170,600],[480,140,820],[600,180,560],[760,150,740],[890,170,640]];
  bl.forEach(([x,w,h],i)=>{g+=`<rect x="${x}" y="${1400-h}" width="${w}" height="${h}" fill="${['#8C9BB8','#A6B4CC','#7B89A8'][i%3]}"/>`;for(let yy=1400-h+40;yy<1380;yy+=70)for(let xx=x+25;xx<x+w-30;xx+=50)g+=`<rect x="${xx}" y="${yy}" width="26" height="36" fill="#FFE59A" opacity=".8"/>`;});
  const f=lerp(-150,1450,P(t,28.2,31.8));
  const H=1050;
  let wave=`M-100,2000 L-100,${1900-H} `;
  for(let x=-100;x<=f;x+=30){const yy=1900-H+60*Math.sin(x/90+t*6)+(x>f-300? (x-(f-300))*1.2:0);wave+=`L${x},${Math.min(1900,yy)} `;}
  wave+=`Q${f+120},${1900-H+40} ${f+60},${1900-H+260} Q${f+40},${1100} ${f+160},1900 L${f+160},2000Z`;
  g+=`<path d="${wave}" fill="#1E88E5"/><path d="${wave}" fill="none" stroke="#E3F6FF" stroke-width="26" stroke-linejoin="round" opacity=".9"/>`;
  const r=rng(2);for(let i=0;i<30;i++){const x=f-r()*500,y=1900-H+r()*300;g+=`<circle cx="${x}" cy="${y}" r="${8+r()*16}" fill="#fff" opacity=".8"/>`;}
  let h=labelAt('TSUNAMİ 🌊','red',540,330,80,pop(t,29.3),-3);
  return {g,h};
}
function d7(t){
  let g=space(t,44);
  g+=sunG(-40,1000,230,t);
  for(let i=0;i<5;i++)g+=`<rect x="200" y="${860+i*70}" width="${180}" height="8" rx="4" fill="#FFE59A" opacity=".5"/>`;
  g+=globe(650,1000,320,0.4,{night:1,atmo:1});
  const q=pop(t,32.15)*(1-P(t,33.9,34.1));
  if(q>0.01)g+=`<text x="650" y="620" text-anchor="middle" font-size="${220*q}" font-weight="900" font-family="Inter" fill="#FFC531">?</text>`;
  let h=label('1 GÜN = 1 YIL 📅','org',440,86,pop(t,34.0),-2);
  h+=labelAt('☀️ 6 AY GÜNDÜZ','wht',300,1385,46,pop(t,36.5),-3)+labelAt('🌙 6 AY GECE','blk',800,1385,46,pop(t,38.1),3);
  return {g,h};
}
function d8(t){
  let g=`<rect width="540" height="1920" fill="#FF8A3D"/><rect x="540" width="540" height="1920" fill="#BFE6FF"/>`;
  g+=sunG(120,330,110,t);
  // heat waves
  for(let i=0;i<4;i++){let p=`M${60+i*120},1300`;for(let y=1300;y>700;y-=40)p+=` Q${60+i*120+20*Math.sin(y/30+t*8)},${y-20} ${60+i*120},${y-40}`;g+=`<path d="${p}" stroke="#FFD08A" stroke-width="8" fill="none" opacity=".6"/>`;}
  // snowflakes
  const r=rng(14);for(let i=0;i<30;i++){const x=560+r()*510,y=((r()*1920+t*160)%1920);g+=`<circle cx="${x}" cy="${y}" r="${5+r()*7}" fill="#fff"/>`;}
  g+=`<rect y="1380" width="540" height="540" fill="#C9653A"/>`+[100,280,430].map(x=>`<path d="M${x},1380 l20,60 l-25,50 l30,70" stroke="#8A3D1F" stroke-width="8" fill="none"/>`).join('');
  g+=`<rect x="540" y="1380" width="540" height="540" fill="#fff"/>`;
  g+=guy({x:270,y:1000,s:.62,legs:true,mouth:'wavy',lid:.4,bags:.2,shirt:'#FFC531',armL:30,armR:30});
  // sweat drops
  [0,1].forEach(i=>{const p=((t*1.5+i*0.5)%1);g+=`<path d="M${200+i*150},${820+p*80} q12,20 0,30 q-12,-10 0,-30Z" fill="#7CC6F2" opacity="${1-p}"/>`;});
  g+=guy({x:810,y:1000,s:.62,legs:true,mouth:'flat',pale:.6,shirt:'#2F7BF0',armL:5,armR:5});
  g+=`<rect x="650" y="690" width="320" height="720" rx="30" fill="#DFF4FF" opacity=".55" stroke="#fff" stroke-width="10"/>`;
  g+=thermo(470,820,0.95,'#E8434B')+thermo(1010,820,0.08,'#2F7BF0');
  let h=labelAt('🔥 KAVRULUR','red',270,560,56,pop(t,40.9),-3)+labelAt('❄️ DONAR','blu',810,560,56,pop(t,42.05),3);
  return {g,h};
}
function d9(t){
  let g=space(t,51);
  const p=eio(P(t,43.4,45.2));
  g+=globe(540,980,400,2.2+t*0.15,{poles:p});
  const a=P(t,44.1,44.6);
  if(a>0){[-1,1].forEach(s=>{[-200,0,200].forEach(dx=>{const y0=980+s*60,y1=980+s*(330);const yy=lerp(y0,y1,a);g+=`<line x1="${540+dx}" y1="${y0}" x2="${540+dx}" y2="${yy}" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".9"/><path d="M${540+dx-26},${yy-s*10} L${540+dx},${yy+s*30} L${540+dx+26},${yy-s*10}Z" fill="#fff" opacity="${a}"/>`;});});}
  let h=labelAt('🌊 KUTUPLARA','blu',540,420,56,pop(t,44.1))+labelAt('DEV KITA 🏜️','org',540,1660,64,pop(t,45.85),-2);
  return {g,h};
}
function d10(t){
  let g=space(t,61);
  g+=globe(540,1180,400,t*0.5,{face:'smile'});
  g+=guy({x:540,y:1180-400-150,s:.36,legs:true,mouth:'smile',armL:150,armR:150});
  const sn=P(t,50.9,51.3);if(sn>0)g+=snail(lerp(1250,850,eout(sn))-Math.max(0,t-51.3)*15,780,.7);
  let h=label('İYİ HABER ✅','org',330,90,pop(t,47.7),-2);
  h+=labelAt('100 yılda ≈ 2 milisaniye','wht',540,480,52,pop(t,49.5),2);
  return {g,h};
}
function d11(t){
  const lampOn=1-P(t,53.5,53.9);
  let g=bedroom({sky:0,t})+bedBack();
  g+=guy({x:470,y:990,s:.95,lid:1,mouth:'sleep',armL:12,armR:12,headRot:-10});
  g+=bedFront()+nightstand()+lamp(990,1040,lampOn);
  g+=`<rect width="1080" height="1920" fill="#06081a" opacity="${0.25+0.35*(1-lampOn)}"/>`;
  g+=zzz(560,620,t,3,'#fff',70);
  // small globe toy on nightstand
  let h=label('SIRADAKİ KONU NE OLSUN?','wht',330,58,pop(t,55.7),-2)+label('YORUMLARA YAZ 👇','org',440,80,pop(t,56.1),2);
  return {g,h};
}

/* ---------------- CAPTIONS ---------------- */
let WORDS=[];const HL=new Set(['1.300','doğuya','kat kat','tsunamiler','yıl','kavrulur','donar','kıta','milisaniye','uyuyabilirsin','Hepsi']);
function setWords(w){const out=[];for(let i=0;i<w.length;i++){let a=w[i][0];if(a==='kat'&&w[i+1]&&w[i+1][0]==='kat'){out.push(['kat kat',w[i][1],w[i+1][2]]);i++;continue;}if(a==='1300')a='1.300';out.push([a,w[i][1],w[i][2]]);}WORDS=out;}
function caption(t){
  let cur=null;
  for(let i=0;i<WORDS.length;i++){const nx=WORDS[i+1]?WORDS[i+1][1]:WORDS[i][2]+0.6;const end=Math.min(nx,WORDS[i][2]+0.6);if(t>=WORDS[i][1]-0.03&&t<end){cur=WORDS[i];break;}}
  if(!cur)return '';
  const sc=0.75+0.25*back(clamp((t-cur[1]+0.03)/0.16));
  const hl=HL.has(cur[0]);
  return `<div class="cap" style="transform:translate(-50%,-50%) scale(${sc});background:${hl?'#FF8A1F':'#fff'};color:${hl?'#fff':'#14151c'}">${cur[0]}</div>`;
}
const TR=0.32;
function render(t){
  uid=0;DEFS='';
  let i=SC.findIndex(s=>t>=s.a&&t<s.b);if(i<0)i=SC.length-1;
  const cur=SC[i].f(t);let body;
  if(i>0&&t-SC[i].a<TR){
    const prev=SC[i-1].f(t);const p=eio((t-SC[i].a)/TR);const cid=id('wipe');
    DEFS+=`<clipPath id="${cid}"><circle cx="540" cy="900" r="${p*1250}"/></clipPath>`;
    body=`<g>${prev.g}</g><g clip-path="url(#${cid})">${cur.g}</g><circle cx="540" cy="900" r="${p*1250}" fill="none" stroke="#fff" stroke-width="${30*(1-p)}"/>`;
  } else body=cur.g;
  document.getElementById('s').innerHTML=`<defs>${DEFS}</defs>`+body;
  document.getElementById('ov').innerHTML=cur.h+caption(t);
}
window.render=render;window.setWords=setWords;
