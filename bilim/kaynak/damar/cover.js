function cover(){
  uid=0;DEFS='';const t=0.15;
  DEFS+=`<radialGradient id="bgC" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="#4A2C9A"/><stop offset="1" stop-color="#140E33"/></radialGradient>`;
  let g=`<rect width="1080" height="1920" fill="url(#bgC)"/>`+rays(540,1150,0.3,'#ffffff',0.05);
  const r=rng(5);for(let i=0;i<60;i++)g+=`<circle cx="${r()*1080}" cy="${r()*1920}" r="${1.5+r()*3.5}" fill="#fff" opacity="${.2+.4*r()}"/>`;
  // globe + vessel ring
  const gx=870,gy=1440,R=160;
  const ring=(front)=>{let s='';[-20,15].forEach(tl=>{let pts=[];for(let k=0;k<=120;k++){const a=k/120*Math.PI*2;const yy=Math.sin(a);if((yy>=0)!==front)continue;const px=Math.cos(a)*(R+30),py=yy*R*0.32;const ca=Math.cos(tl*Math.PI/180),sa=Math.sin(tl*Math.PI/180);pts.push([gx+px*ca-py*sa,gy+px*sa+py*ca]);}
    s+=`<path d="M${pts.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' L')}" stroke="#E8434B" stroke-width="${front?14:9}" fill="none" stroke-linecap="round" opacity="${front?1:.55}"/>`;});return s;};
  g+=ring(false)+globe(gx,gy,R,1.2,{})+ring(true);
  // vessel from hand to globe
  g+=`<path d="M${390+235*1.05},${1180+80*1.05} C760,1300 640,1150 ${gx-R-20},${gy-20}" stroke="#E8434B" stroke-width="14" fill="none" stroke-linecap="round"/>`;
  g+=xbody(390,1180,1.05,1,t);
  document.getElementById('s').innerHTML=`<defs>${DEFS}</defs>`+g;
  document.getElementById('ov').innerHTML=label('TÜM DAMARLARINI','blk',300,88,1,-3)+label('UÇ UCA EKLESEK','blk',428,88,1,2)+label('NE KADAR UZUN?','org',575,108,1,-2)+labelAt('🌍 DÜNYA’YI SARAR MI?','red',540,1720,58,1,-2);
}
window.cover=cover;
