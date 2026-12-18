function cover(){
  uid=0;DEFS=STATIC||'';NOW=0.4;
  let g=bgRect('#FFB27A','#E8584A')+rays(540,1000,0.4,'#ffffff',0.1);
  const r=rng(5);
  g+=guy2({x:540,y:1180,s:1.35,mouth:'flat',tape:1,worry:.5,eyeDx:.3,shh:0,armL:15,armR:15,seed:1});
  [[160,1000,-14],[900,980,12],[210,1400,10],[880,1380,-10]].forEach(([x,y,rt],i)=>{g+=sprite(x,y,1.1,rt,.9,'#fff',true);});
  document.getElementById('s').innerHTML=`<defs>${DEFS}</defs>`+g;
  document.getElementById('ov').innerHTML=label('BİR GÜN HİÇ','blk',250,96,1,-3)+label('KONUŞMASAYDIN','blk',385,96,1,2)+label('NE OLURDU?','org',545,120,1,-2)+labelAt('🤐 TEK KELİME YOK','red',540,1700,64,1,-2);
}
window.cover=cover;
