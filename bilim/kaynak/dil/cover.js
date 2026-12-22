function cover(){
  uid=0;DEFS='';NOW=0.4;
  let g=bgRect('#FF8FB3','#FF4F7E')+rays(540,1050,0.4,'#ffffff',0.13);
  g+=`<rect x="130" y="640" width="820" height="1010" rx="46" fill="url(#whiteG)" stroke="#F3C6D2" stroke-width="8" transform="rotate(-2 540 1145)"/>`;
  g+=tongue(540,1150,1.12,{map:1,face:0,labels:1});
  g+=stamp(640,740,.85,'EFSANE!','#E53E4A',10,1);
  g+=`<text x="170" y="800" font-size="150" font-family="Noto Color Emoji" transform="rotate(-14 170 800)">🍬</text><text x="930" y="1560" font-size="140" font-family="Noto Color Emoji" transform="rotate(12 930 1560)">🍋</text>`;
  document.getElementById('s').innerHTML=`<defs>${STATIC}${DEFS}</defs>`+g+`<rect width="1080" height="1920" fill="url(#vigG)"/>`;
  document.getElementById('ov').innerHTML=label('DİLİN TAT','blk',230,110,1,-3)+label('BÖLGELERİ','blk',390,110,1,2)+label('GERÇEK Mİ? 👅','org',545,100,1,-2);
}
window.cover=cover;
