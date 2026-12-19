function cover(){
  uid=0;DEFS='';NOW=0.4;
  let g=bgRect('#2F8CF0','#8EDBFF')+rays(540,1000,0.4,'#ffffff',0.12);
  g+=cloud(250,1500,.8,.95)+cloud(850,1380,.6,.9);
  g+=drop(540,1100,2.0,{mouth:'grin',seed:2,shadow:.6,glow:.6,eyeDx:.3});
  g+=sun(900,640,70,0.4);
  [[170,900,.9],[930,1000,.7],[200,1250,.6]].forEach(([x,y,s])=>{g+=mini(x,y,s,.95);});
  document.getElementById('s').innerHTML=`<defs>${STATIC}${DEFS}</defs>`+g+`<rect width="1080" height="1920" fill="url(#vigG)"/>`;
  document.getElementById('ov').innerHTML=label('BİR DAMLA SUYUN','blk',260,96,1,-3)+label('YOLCULUĞU','org',420,150,1,2)+labelAt('☁️ DENİZDEN MUSLUĞA','red',540,1730,64,1,-2);
}
window.cover=cover;
