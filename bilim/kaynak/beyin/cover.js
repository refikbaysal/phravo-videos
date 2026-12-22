function cover(){
  uid=0;DEFS='';NOW=0.4;
  let g=bgRect('#8B6CFF','#4A2FC9')+rays(540,1050,0.4,'#ffffff',0.13);
  g+=brain(540,1130,1.65,{lit:[.9,.9,.9,.9,.9],face:1,mouth:'o',seed:1});
  g+=`<g transform="translate(540,820)"><text text-anchor="middle" font-size="300" font-weight="900" font-family="Inter" fill="#fff" stroke="#2A1A80" stroke-width="18" paint-order="stroke">%10</text></g>`;
  g+=stamp(600,1500,.8,'EFSANE!','#FF3B4A',-10,1);
  document.getElementById('s').innerHTML=`<defs>${STATIC}${DEFS}</defs>`+g+`<rect width="1080" height="1920" fill="url(#vigG)"/>`;
  document.getElementById('ov').innerHTML=label('BEYNİMİZİN','blk',230,110,1,-3)+label('SADECE %10’U?','org',395,120,1,2)+labelAt('🧠 BİLDİĞİN YANLIŞ','red',540,1700,64,1,-2);
}
window.cover=cover;
