function cover(){
  uid=0;DEFS='';NOW=0.4;
  let g=bgRect('#FFE27A','#FF7A3D')+rays(540,1050,0.4,'#ffffff',0.16);
  g+=siren(170,860,1.1,0.4,true)+siren(910,860,1.1,0.9,true);
  g+=heart(540,1160,3.3,.3,'o',{seed:1});
  g+=bolt(150,1250,1.6,-14)+bolt(930,1270,1.6,14)+bolt(200,1500,1.1,-10)+bolt(880,1520,1.1,10);
  document.getElementById('s').innerHTML=`<defs>${STATIC}${DEFS}</defs>`+g+`<rect width="1080" height="1920" fill="url(#vigG)"/>`;
  document.getElementById('ov').innerHTML=label('STRES','blk',250,190,1,-3)+label('VÜCUDUNDA NASIL İŞLER?','org',470,70,1,2)+labelAt('🚨 ALARM SİSTEMİ','red',540,1700,64,1,-2);
}
window.cover=cover;
