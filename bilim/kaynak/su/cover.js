function cover(){
  uid=0;DEFS='';const t=0.4;
  DEFS+=`<radialGradient id="bgW" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="#7FD4FF"/><stop offset="1" stop-color="#1F6FC2"/></radialGradient>`;
  let g=`<rect width="1080" height="1920" fill="url(#bgW)"/>`+rays(540,1100,0.4,'#ffffff',0.08);
  const r=rng(8);for(let i=0;i<26;i++){const x=r()*1080,y=r()*1920,s=0.5+r();g+=`<path d="M${x},${y-28*s} C${x+20*s},${y} ${x+20*s},${y+18*s} ${x},${y+18*s} C${x-20*s},${y+18*s} ${x-20*s},${y} ${x},${y-28*s}Z" fill="#fff" opacity=".18"/>`;}
  g+=guy({x:540,y:1110,s:1.25,mouth:'wavy',lid:.35,bags:.75,pale:.3,armL:-35,armR:-35,eyeDx:.5,eyeDy:.4});
  [0,1,2].forEach(i=>{const a=i*2.1;g+=star5(540+Math.cos(a)*190,760+Math.sin(a)*40,24,'#FFC531');});
  g+=`<rect x="40" y="1430" width="1000" height="70" rx="24" fill="#8A5A3C"/>`+plate(330,1420,1.25)+glass(770,1290,1.35,.75);
  g+=`<text x="330" y="1350" text-anchor="middle" font-size="90" font-weight="900" font-family="Inter" fill="#14151c" opacity=".35">?</text>`;
  g+=`<rect y="1500" width="1080" height="420" fill="#C7864A"/>`;
  document.getElementById('s').innerHTML=`<defs>${DEFS}</defs>`+g;
  document.getElementById('ov').innerHTML=label('SADECE SU İÇEREK','blk',290,88,1,-3)+label('YAŞASAYDIN','blk',418,88,1,2)+label('NE OLURDU?','org',565,112,1,-2)+labelAt('💧 30 GÜN SADECE SU?','red',540,1680,62,1,-2);
}
window.cover=cover;
