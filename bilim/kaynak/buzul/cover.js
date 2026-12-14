function cover(){
  uid=0;DEFS='';const t=1.0;
  DEFS+=`<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7CC6F2"/><stop offset="1" stop-color="#D7F1FF"/></linearGradient><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F8FE0"/><stop offset="1" stop-color="#0E4C93"/></linearGradient>`;
  let g=`<rect width="1080" height="1920" fill="url(#sky)"/>`+sunG(900,820,95,t)+cloud(180,800,.7);
  // half-sunk tower
  g+=`<g transform="translate(830,1330) rotate(6)"><rect x="-70" y="-420" width="140" height="520" fill="#D9B77A"/><circle cx="0" cy="-330" r="48" fill="#fff" stroke="#8A5A3C" stroke-width="9"/><line x1="0" y1="-330" x2="0" y2="-362" stroke="#222" stroke-width="6"/><line x1="0" y1="-330" x2="22" y2="-330" stroke="#222" stroke-width="6"/><path d="M-80,-420 L0,-510 L80,-420Z" fill="#6E8B3D"/>${[-1,1].map(s=>`<rect x="${s*30-14}" y="-250" width="28" height="50" fill="#8A5A3C"/>`).join('')}</g>`;
  // half-sunk house
  g+=house(170,1380,.85,-8,'#F6D58A','#E86A5A');
  g+=iceberg(300,1310,.75,.35)+penguin(310,1215,.55,-8,t);
  [0,1,2].forEach(i=>g+=`<path d="M${250+i*45},${1290} q10,18 0,26 q-10,-8 0,-26Z" fill="#7FD4FF"/>`);
  g+=seaPath(1300,t,18,'url(#sea)')+waterTop(1300,t);
  const r=rng(3);for(let i=0;i<16;i++)g+=`<path d="M${r()*1080},${1400+r()*500} q20,-12 40,0 q20,12 40,0" stroke="#fff" stroke-width="6" fill="none" opacity=".25"/>`;
  g+=guyFloat(560,1330,0.6,{s:.82,mouth:'o',eyeDx:-.4,eyeDy:-.3});
  document.getElementById('s').innerHTML=`<defs>${DEFS}</defs>`+g;
  document.getElementById('ov').innerHTML=label('TÜM BUZULLAR','blk',360,96,1,-3)+label('ERİRSE','blk',492,96,1,2)+label('NE OLUR?','org',645,122,1,-2)+labelAt('🌊 +70 METRE','red',540,1640,70,1,-2);
}
window.cover=cover;
