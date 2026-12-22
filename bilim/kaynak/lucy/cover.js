function cover(){
  uid=0;DEFS='';NOW=0.4;
  let g=bgRect('#8B6CFF','#3D25B8')+rays(540,1050,0.4,'#ffffff',0.13);
  g+=glow(540,1100,520,'#FFE27A',.5)+cape(560,1090,1.8,0.4);
  g+=brain(540,1130,1.6,{lit:[.9,.9,.9,.9,.9],face:1,mouth:'grin',seed:1});
  g+=`<g transform="translate(540,800)"><text text-anchor="middle" font-size="290" font-weight="900" font-family="Inter" fill="#fff" stroke="#2A1A80" stroke-width="18" paint-order="stroke">%100</text></g>`;
  g+=stamp(600,1500,.8,'EFSANE!','#FF3B4A',-10,1);
  [[170,1000,.8],[930,1050,.7],[250,1400,.6]].forEach(([x,y,s])=>{g+=sparkle(x,y,s*1.4,'#FFE27A',.95,20);});
  document.getElementById('s').innerHTML=`<defs>${STATIC}${DEFS}</defs>`+g+`<rect width="1080" height="1920" fill="url(#vigG)"/>`;
  document.getElementById('ov').innerHTML=label('BEYNİN %100’Ü','blk',230,110,1,-3)+label('SÜPER GÜÇ MÜ? 🦸','org',395,100,1,2)+labelAt('🎬 LUCY EFSANESİ','red',540,1700,64,1,-2);
}
window.cover=cover;
