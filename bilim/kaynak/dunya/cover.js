function cover(){
  uid=0;DEFS='';const t=2;
  let g=space(t,77);
  g+=speedLines(1.3,30,'#fff',0.35,3000,-1,5,700,1500);
  g+=globe(470,1180,360,TR_LON+0.5,{face:'o',pin:1});
  g+=`<g transform="rotate(-10 540 1180)">`+arrowCurve(470,1180,430,Math.PI*0.75,Math.PI*1.2,'#FFC531',22)+`</g>`;
  g+=stopSign(200,760,.7);
  g+=guy({x:800,y:880,s:.6,legs:true,rot:70,mouth:'o',armL:170,armR:170,eyeDx:.6,mess:.8});
  g+=speedLines(1.7,8,'#fff',0.8,3200,-1,12,820,1000);
  document.getElementById('s').innerHTML=`<defs>${DEFS}</defs>`+g;
  document.getElementById('ov').innerHTML=label('DÜNYA DÖNMEYİ','blk',360,92,1,-3)+label('DURSAYDI','blk',490,92,1,2)+label('NE OLURDU?','org',640,118,1,-2)+labelAt('1.300 km/sa ➜','red',540,1640,64,1,-2);
}
window.cover=cover;
