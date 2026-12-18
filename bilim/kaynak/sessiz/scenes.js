/* =========================== PROPS =========================== */
function sprite(x,y,sc=1,rot=0,op=1,col='#fff',dots=true){return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${sc})" opacity="${op}">${shadowE(6,70,76,13,.6)}<path d="M-64,-40 Q-64,-60 -44,-60 L44,-60 Q64,-60 64,-40 L64,24 Q64,44 44,44 L-20,44 L-52,72 L-44,44 Q-64,44 -64,24Z" fill="${lg(lighten(col,.0),darken(col,.08))}"/>${dots?`<circle cx="-26" cy="-8" r="8" fill="#9AA3B8"/><circle cx="0" cy="-8" r="8" fill="#9AA3B8"/><circle cx="26" cy="-8" r="8" fill="#9AA3B8"/>`:''}</g>`;}
function tbubble(x,y,w,h,str,col,tc,sc,rot=0,op=1,fs=48){const hw=w/2,hh=h/2;return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${sc})" opacity="${op}">${shadowE(0,hh+20,hw*.8,16,.6)}<path d="M${-hw+30},${-hh} L${hw-30},${-hh} Q${hw},${-hh} ${hw},${-hh+30} L${hw},${hh-30} Q${hw},${hh} ${hw-30},${hh} L${-hw+92},${hh} L${-hw+40},${hh+46} L${-hw+48},${hh} L${-hw+30},${hh} Q${-hw},${hh} ${-hw},${hh-30} L${-hw},${-hh+30} Q${-hw},${-hh} ${-hw+30},${-hh}Z" fill="${lg(lighten(col,.22),col)}"/><rect x="${-hw+14}" y="${-hh+8}" width="${w-28}" height="10" rx="5" fill="#fff" opacity=".3"/>${txt(0,fs*.34,str,fs,tc)}</g>`;}
function gear(x,y,r,rot,col='#FFC531'){const n=10;let p='';for(let i=0;i<n;i++){const a=i*2*Math.PI/n;[[-.17,.78],[-.1,1],[.1,1],[.17,.78]].forEach(([da,k],j)=>{p+=(i+j?'L':'M')+(Math.cos(a+da)*r*k).toFixed(1)+','+(Math.sin(a+da)*r*k).toFixed(1);});}
  return `<g transform="translate(${x},${y}) rotate(${rot})"><path d="${p}Z" fill="${lg(lighten(col,.25),darken(col,.15))}" stroke="${darken(col,.3)}" stroke-width="5"/><circle r="${r*.55}" fill="${darken(col,.12)}"/><circle r="${r*.36}" fill="${lighten(col,.4)}" opacity=".5"/><circle r="${r*.22}" fill="#14151c" opacity=".35"/></g>`;}
function openBook(x,y,s,t,flipOn=1){let g=`<g transform="translate(${x},${y}) scale(${s})">`+shadowE(0,160,290,34,.8)+
  `<path d="M-286,-120 L-286,140 Q-140,92 0,146 Q140,92 286,140 L286,-120Z" fill="#8A4E2E"/>`+
  `<path d="M-262,-110 Q-130,-150 0,-102 L0,128 Q-130,84 -262,124Z" fill="${lg('#fff','#E9EDF5',0,0,1,0)}"/><path d="M262,-110 Q130,-150 0,-102 L0,128 Q130,84 262,124Z" fill="${lg('#E9EDF5','#fff',0,0,1,0)}"/>`;
  for(let i=0;i<6;i++){g+=`<path d="M${-230+i*0},${-70+i*28} Q${-120},${-96+i*28} -30,${-62+i*28}" stroke="#C5CBDA" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M30,${-62+i*28} Q120,${-96+i*28} 230,${-70+i*28}" stroke="#C5CBDA" stroke-width="7" fill="none" stroke-linecap="round"/>`;}
  if(flipOn){const p=((t*1.15)%1);const a=Math.cos(Math.PI*p);g+=`<g transform="scale(${a},1)"><path d="M262,-110 Q130,-150 0,-102 L0,128 Q130,84 262,124Z" fill="${a>0?'#fff':'#F2F4FA'}" stroke="#D5DAE6" stroke-width="3"/>${[0,1,2,3].map(i=>`<path d="M30,${-62+i*28} Q120,${-96+i*28} 230,${-70+i*28}" stroke="#C5CBDA" stroke-width="7" fill="none"/>`).join('')}</g>`;}
  return g+`<rect x="-4" y="-104" width="8" height="240" fill="#00000022"/></g>`;}
function paper(x,y,w,rot){return `<g transform="translate(${x},${y}) rotate(${rot})"><rect x="${-w/2}" y="-8" width="${w}" height="16" rx="3" fill="url(#whiteG)" stroke="#D5DAE6" stroke-width="2"/></g>`;}
function cup(x,y,s,t){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-60,-70 L60,-70 L48,70 Q46,86 30,86 L-30,86 Q-46,86 -48,70Z" fill="${lg('#fff','#D9DEE9')}"/><path d="M58,-40 Q104,-40 98,0 Q92,36 50,34" stroke="#D9DEE9" stroke-width="16" fill="none"/><rect x="-54" y="-70" width="108" height="26" rx="10" fill="#6B3E26"/>${[-20,6,30].map((dx,i)=>`<path d="M${dx},-96 q-14,-24 0,-48 q14,-24 0,-48" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity="${.35+.35*Math.sin(t*3+i)}" transform="translate(0,${-Math.abs(Math.sin(t*2+i))*10})"/>`).join('')}</g>`;}
function bowl(x,y,s,t){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-100,-20 L100,-20 Q92,80 0,90 Q-92,80 -100,-20Z" fill="${lg('#fff','#D9DEE9')}"/><ellipse cx="0" cy="-20" rx="100" ry="22" fill="#E8A04C"/><ellipse cx="-20" cy="-24" rx="40" ry="8" fill="#F4C27A"/>${[-40,0,40].map((dx,i)=>`<path d="M${dx},-50 q-14,-24 0,-48 q14,-24 0,-48" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity="${.35+.35*Math.sin(t*3+i)}"/>`).join('')}</g>`;}
function banana(x,y,s){return `<g transform="translate(${x},${y}) scale(${s}) rotate(-20)"><path d="M-110,-20 Q-20,100 110,-60 Q120,-80 100,-84 Q10,30 -100,-60 Q-120,-50 -110,-20Z" fill="${lg('#FFE066','#F2B820')}" stroke="#B88512" stroke-width="5"/><rect x="96" y="-98" width="24" height="26" rx="6" fill="#6B4A1E" transform="rotate(30 108 -85)"/></g>`;}
function waterGlass(x,y,s,lv=.8){return `<g transform="translate(${x},${y}) scale(${s})"><path d="M-60,-100 L60,-100 L48,92 Q46,104 34,104 L-34,104 Q-46,104 -48,92Z" fill="#E6F6FF" opacity=".75" stroke="#fff" stroke-width="6"/><path d="M${-58+10*(1-lv)},${104-204*lv} L${58-10*(1-lv)},${104-204*lv} L47,92 Q45,102 34,102 L-34,102 Q-45,102 -47,92Z" fill="${lg('#8EDBFF','#3FA9E8')}"/><path d="M-36,-70 L-30,70" stroke="#fff" stroke-width="9" opacity=".7" stroke-linecap="round"/></g>`;}
function brainPath(rx,ry){const N=120;let pts=[];for(let i=0;i<=N;i++){const a=i/N*Math.PI*2;const r=1+0.04*Math.sin(a*11)+0.02*Math.sin(a*5+1);let x=Math.cos(a)*rx*r,y=Math.sin(a)*ry*r;if(y>0)y*=.78;pts.push(x.toFixed(1)+','+y.toFixed(1));}return 'M'+pts.join(' L')+'Z';}
function brain2(x,y,s,hip=0,cells=0,t=0){
  const bp=brainPath(300,215);let g=`<g transform="translate(${x},${y}) scale(${s})">`+shadowE(0,230,260,32,.7);
  g+=`<path d="M-40,150 Q-30,262 10,300 L70,300 Q40,240 50,150Z" fill="#E889A4"/><path d="${bp}" fill="${rg('#FFC9D8','#F08BAA',.4,.3,.8)}" stroke="#E07397" stroke-width="9"/>`;
  g+=`<g fill="none" stroke="#E07397" stroke-width="10" stroke-linecap="round" opacity=".9"><path d="M0,-210 Q-20,-120 10,-40 Q30,40 0,120"/><path d="M-220,-80 Q-160,-120 -110,-70 Q-70,-30 -120,10"/><path d="M-250,60 Q-190,30 -150,80"/><path d="M220,-90 Q160,-130 120,-80 Q90,-40 140,0"/><path d="M250,70 Q190,30 150,90"/></g>`;
  if(hip>0){const pulse=1+.08*Math.sin(t*5);g+=glow(-10,70,170*pulse,'#8A5AE0',.55*hip)+`<path d="M-130,60 C-60,-10 50,0 90,60 C120,110 70,150 30,120" stroke="#6A3FD0" stroke-width="46" fill="none" stroke-linecap="round" opacity="${hip}"/><path d="M-130,60 C-60,-10 50,0 90,60 C120,110 70,150 30,120" stroke="#B79BFF" stroke-width="16" fill="none" stroke-linecap="round" opacity="${.8*hip}"/>`;}
  if(cells>0){const r=rng(41);const n=Math.floor(34*cells);for(let i=0;i<n;i++){const a=r()*6.28,rr=40+r()*120;const cx=-10+Math.cos(a)*rr*1.1,cy=70+Math.sin(a)*rr*.7;const age=cells*34-i;const k=back(clamp(age/1.6));g+=glow(cx,cy,26*k,'#7CFFB0',.8)+`<circle cx="${cx}" cy="${cy}" r="${9*k}" fill="#4BF08A" stroke="#fff" stroke-width="3"/>`;}}
  return g+`</g>`;}
function mouse(x,y,s,t,o={}){
  const d=Object.assign({calm:1},o);const br=Math.sin(t*2.2)*3;
  let g=`<g transform="translate(${x},${y}) scale(${s})">`+shadowE(0,106,170,22,.7);
  g+=`<path d="M-150,40 Q-250,50 -270,-30 Q-280,-70 -240,-80" stroke="#F2A6B8" stroke-width="12" fill="none" stroke-linecap="round"/>`;
  g+=`<ellipse cx="-20" cy="${24+br}" rx="140" ry="${88+br*.5}" fill="${rg('#E9EAF2','#B9BCCB',.4,.3,.8)}"/><ellipse cx="-10" cy="${50+br}" rx="90" ry="46" fill="#fff" opacity=".55"/>`;
  g+=`<ellipse cx="-70" cy="104" rx="38" ry="16" fill="#F2A6B8"/><ellipse cx="50" cy="104" rx="38" ry="16" fill="#F2A6B8"/>`;
  g+=`<circle cx="76" cy="-72" r="48" fill="#C8CAD8"/><circle cx="76" cy="-72" r="30" fill="#F4A9BC"/><circle cx="148" cy="-80" r="42" fill="#C8CAD8"/><circle cx="148" cy="-80" r="26" fill="#F4A9BC"/>`;
  g+=`<ellipse cx="124" cy="-4" rx="88" ry="74" fill="${rg('#F0F1F7','#BFC2D2',.4,.3,.8)}"/><ellipse cx="200" cy="14" rx="40" ry="30" fill="#F0F1F7"/><circle cx="232" cy="8" r="14" fill="#F58BA6"/>`;
  g+=`<ellipse cx="146" cy="-16" rx="13" ry="${15*(1-.85*blinkAmt(3))}" fill="#1A1420"/><circle cx="151" cy="-22" r="5" fill="#fff"/>`;
  g+=`<g stroke="#9AA0B5" stroke-width="3" stroke-linecap="round"><path d="M214,20 L276,4"/><path d="M214,28 L280,34"/><path d="M212,36 L270,62"/></g><path d="M210,44 Q224,56 238,44" stroke="#8A8FA8" stroke-width="4" fill="none" stroke-linecap="round"/>`;
  return g+`</g>`;}
function sitter(x,y,s,col,seed,hair='#3A261C'){
  const br=Math.sin(NOW*1.6+seed)*4,aur=1+.1*Math.sin(NOW*1.6+seed);
  let g=`<g transform="translate(${x},${y}) scale(${s})">`+glow(0,-110,250*aur,'#FFE3A0',.45)+shadowE(0,70,170,26,.7);
  g+=`<ellipse cx="0" cy="48" rx="150" ry="44" fill="${lg('#4B63B0','#2E4080')}"/><ellipse cx="-78" cy="58" rx="62" ry="30" fill="#3B52A0"/><ellipse cx="78" cy="58" rx="62" ry="30" fill="#3B52A0"/>`;
  g+=`<path d="M-84,40 Q-100,-60 -62,-130 Q0,-170 62,-130 Q100,-60 84,40Z" fill="${lg(lighten(col,.2),darken(col,.15))}" transform="translate(0,${br*.4})"/>`;
  g+=`<ellipse cx="-86" cy="30" rx="26" ry="20" fill="url(#skinG)"/><ellipse cx="86" cy="30" rx="26" ry="20" fill="url(#skinG)"/>`;
  g+=`<g transform="translate(0,${-178+br})"><circle r="56" fill="url(#skinG)"/><path d="M-58,-6 C-62,-62 -10,-76 6,-72 C48,-70 64,-40 58,-6 C48,-34 26,-44 4,-40 C-18,-48 -44,-34 -58,-6Z" fill="${hair}"/><path d="M-28,2 Q-18,12 -8,2 M8,2 Q18,12 28,2" stroke="#4a2e22" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-12,26 Q0,36 12,26" stroke="#4a2e22" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="-34" cy="16" r="12" fill="url(#blushG)"/><circle cx="34" cy="16" r="12" fill="url(#blushG)"/></g>`;
  return g+`</g>`;}
function shieldCheck(x,y,s,op=1){return `<g transform="translate(${x},${y}) scale(${s})" opacity="${op}">${shadowE(0,190,120,18,.6)}<path d="M0,-170 L140,-120 Q150,60 0,170 Q-150,60 -140,-120Z" fill="${lg('#5BE08A','#2DA85A')}"/><path d="M0,-140 L112,-100 Q120,50 0,140Z" fill="#fff" opacity=".18"/><path d="M-55,0 L-15,42 L60,-45" stroke="#fff" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`;}
function confetti(t,t0,n,cx,cy,seed){const p=P(t,t0,t0+1.6);if(p<=0||p>=1)return '';const r=rng(seed);let g='';for(let i=0;i<n;i++){const a=r()*6.28,v=250+r()*500;const x=cx+Math.cos(a)*v*eout(p),y=cy+Math.sin(a)*v*eout(p)+500*p*p;g+=`<rect x="${x}" y="${y}" width="${16+r()*10}" height="${9+r()*8}" rx="2" fill="${['#FFC531','#FF5A78','#4BD37B','#4C95F5','#fff','#B07CFF'][i%6]}" opacity="${1-p}" transform="rotate(${r()*360+p*500*(r()-.5)} ${x} ${y})"/>`;}return g;}

/* =========================== SCENES =========================== */
SC=[
 {a:0,b:3.2,f:s1},{a:3.2,b:11.0,f:s2,tr:'whip'},{a:11.0,b:20.4,f:s3,tr:'iris'},{a:20.4,b:28.1,f:s4,tr:'zoom'},{a:28.1,b:34.8,f:s5,tr:'whip'},
 {a:34.8,b:44.1,f:s6,tr:'iris'},{a:44.1,b:50.9,f:s7,tr:'wipeup'},{a:50.9,b:57.7,f:s8,tr:'zoom'},{a:57.7,b:64.3,f:s9,tr:'iris'},{a:64.3,b:99,f:s10,tr:'whip'}];

function s1(t,lt){
  const R=room(t,{});const k=eio(P(t,0,3.3));
  const cam={z:lerp(1.0,1.16,k),x:0,y:lerp(0,-70,k)};
  const tp=pop(t,.85,.3);
  let fg=R.f+guy2({x:540,y:930,s:.98,legs:true,tape:tp,lift:tp>0?.5:0,worry:tp*.7,eyeDy:-.1*tp,mouth:'smile',armL:14,armR:14,sweat:tp>.5?.7:0,shirt:'#4C7BD9'});
  fg+=dust(t,26,3,{col:'#FFF3C4',a:.55,rmin:5,rmax:20,spd:14});
  if(tp>0&&t<1.4){fg+=sparkle(640,860,.8*(1-P(t,.85,1.4)),'#fff')+sparkle(440,880,.6*(1-P(t,.9,1.4)),'#FFE27A');}
  let h=label('BİR GÜN HİÇ','blk',300,80,pop(t,.05),-2)+label('KONUŞMASAYDIN','blk',420,80,pop(t,.45),1.5)+label('NE OLURDU?','org',570,108,pop(t,1.7),-1.5);
  return {bg:R.b,fg,h,cam};
}
function s2(t,lt){
  const cam={z:lerp(1,1.08,P(t,3.2,11)),x:lerp(0,30,P(t,3.2,11)),y:0};
  let bg=bgRect('#6B4BE0','#27C1B8')+rays(540,1000,t,'#ffffff',.06)+dust(t,30,9,{col:'#BFFAF0',a:.5,rmin:6,rmax:22,spd:16});
  bg+=`<ellipse cx="540" cy="1470" rx="640" ry="140" fill="${rg('#ffffff','#ffffff',.5,.5,.5,.22,0)}"/>`;
  const talking=t>3.6&&t<8.1;
  let fg=shadowE(290,1360,200,30,.7)+shadowE(800,1415,230,30,.7);
  fg+=guy2({x:290,y:930,s:.9,legs:true,talk:talking?.55+.45*Math.sin(t*15):0,mouth:'smile',lift:.2,armL:30,armR:40,shirt:'#4C7BD9'});
  // bubble stream
  const N=34;let pages=0;
  for(let i=0;i<N;i++){const t0=3.95+i*.112,u=(t-t0)/.95;if(u>=1)pages++;if(u<=0||u>=1)continue;
    const p0=[330,880],p1=[570,420],p2=[800,1130];const x=(1-u)*(1-u)*p0[0]+2*(1-u)*u*p1[0]+u*u*p2[0],y=(1-u)*(1-u)*p0[1]+2*(1-u)*u*p1[1]+u*u*p2[1];
    fg+=sprite(x,y,.55+.55*Math.sin(Math.PI*Math.pow(u,.8)),lerp(-12,26,u),1,'#fff');}
  const ps=1-eout(P(t,8.0,8.7));
  if(ps>.01){fg+=`<g transform="translate(800,1400) scale(${ps}) translate(-800,-1400)" opacity="${ps}">`;const n=Math.min(40,pages+Math.floor(2*Math.sin(t*3)*0));const r=rng(5);for(let i=0;i<n;i++){fg+=paper(800+(r()-.5)*26,1396-i*13.5,300-r()*40,(r()-.5)*5);}
    fg+=`</g>`;}
  const bk=pop(t,8.35,.5);
  if(bk>0)fg+=`<g transform="translate(700,1150) scale(${bk}) translate(-700,-1150)">${openBook(700,1150,.95,t,t>9.0?1:0)}</g>`;
  let h='';const n=Math.round(16000*eout(P(t,5.6,7.2)));
  if(t>5.5)h+=label(n.toLocaleString('tr-TR'),'blk',330,150,pop(t,5.55),-2)+label('KELİME / GÜN','org',470,62,pop(t,5.9),2);
  if(t>9.05)h+=label('UZUN BİR HİKÂYE 📖','grn',640,60,pop(t,9.1),-2);
  h+=t<5.5?label('🗣️ GÜNDE KAÇ KELİME?','wht',330,70,pop(t,3.35),-2):'';
  return {bg,fg,h,cam};
}
function s3(t,lt){
  const k=P(t,11,20.4);const cam={z:lerp(1,1.1,k),x:0,y:lerp(0,-40,k)};
  let bg=bgRect('#FFD9A8','#FF9F7A')+rays(540,900,t,'#fff5e0',.14)+dust(t,26,12,{col:'#FFF7D6',a:.6,rmin:6,rmax:22,spd:14});
  bg+=`<ellipse cx="540" cy="1480" rx="680" ry="150" fill="${rg('#ffffff','#ffffff',.5,.5,.5,.28,0)}"/>`;
  const orb=eio(P(t,18.75,19.5));
  let fg=shadowE(540,1385,220,32,.7);
  const hm=t>11.5;
  fg+=guy2({x:540,y:950,s:1.0,legs:true,shh:hm?2:0,worry:.9,lift:.6,eyeDx:Math.sin(t*2)*.6,sweat:.8,mouth:'flat',shirt:'#4C7BD9'});
  // gear
  const gp=pop(t,13.7,.5);const gx=lerp(820,540,orb),gy=lerp(560,500,orb),gs=lerp(.62,1.35,orb);
  if(gp>0)fg+=`<g opacity="${gp}">${gear(gx,gy,120*gs*gp,t*60,'#FFC531')}${gear(gx+(150*gs),gy+(70*gs),60*gs*gp,-t*120+18,'#FF8A3D')}</g>`;
  // reflex bubbles
  const B=[['Günaydın!',15.82,'#4C95F5','#fff',[260,780],-6],['Teşekkürler',16.69,'#4BD37B','#fff',[800,860],5],['Tamam',17.45,'#FF8A3D','#fff',[250,1120],-4]];
  B.forEach(([s,t0,c,tc,pos,rot],i)=>{const pp=pop(t,t0,.4);if(pp<=0)return;const shake=t<18.7?Math.sin(t*44+i)*4:0;
    const a=-1.2+i*2.1+(t-18.7)*1.3;const ox=540+Math.cos(a)*350,oy=500+Math.sin(a)*70;
    const x=lerp(pos[0]+shake,ox,orb),y=lerp(pos[1],oy,orb);
    fg+=tbubble(x,y,s.length*34+80,100,s,c,tc,pp*lerp(1,.85,orb),rot*(1-orb),1,46);});
  fg+=confetti(t,18.77,26,540,520,2);
  let h=label('🙊 TUTMAYA ÇALIŞ!','wht',330,62,pop(t,11.4),-2)*1;
  if(t>13.7)h=label('REFLEKS ⚙️','org',330,76,pop(t,13.75),-2);
  if(t>18.75)h=label('HEPSİ OTOMATİK 🤖','blu',330,76,pop(t,18.8),2);
  return {bg,fg,h,cam};
}
function s4(t,lt){
  if(t<24.95){
    const k=P(t,20.4,24.95);const cam={z:lerp(1,1.12,k),x:0,y:lerp(0,-50,k)};
    let bg=bgRect('#2B1D63','#5B2E9E')+rays(540,1000,t,'#ffffff',.06)+dust(t,26,21,{col:'#FFB6D0',a:.5,rmin:5,rmax:18,spd:14});
    const talk=.5+.5*Math.sin(t*13);
    let fg=guy2({x:540,y:1130,s:1.55,mouth:'smile',talk:t>21.1?talk*.85:0,lift:.3,armL:10,armR:10,shirt:'#4C7BD9',blush:1});
    const hp=(a)=>.55+.45*Math.sin((t-a)*7),on=(a)=>clamp((t-a)/.25);
    fg+=`<g transform="translate(540,1130) scale(1.55) translate(0,-118)">`;
    fg+=`<g opacity="${on(21.85)}">${glow(-82,34,70,'#FF5A78',.8*hp(21.85))}${glow(82,34,70,'#FF5A78',.8*hp(21.85))}<ellipse cx="-82" cy="40" rx="26" ry="44" fill="#FF5A78" opacity=".5"/><ellipse cx="82" cy="40" rx="26" ry="44" fill="#FF5A78" opacity=".5"/></g>`;
    fg+=`<g opacity="${on(22.44)}">${glow(0,92,70,'#FF9ABE',.9*hp(22.44))}</g>`;
    fg+=`<g opacity="${on(22.89)}">${glow(0,138,70,'#FFD25A',.9*hp(22.89))}<ellipse cx="0" cy="136" rx="38" ry="16" fill="#FFD25A" opacity=".55"/></g></g>`;
    const ln=(x1,y1,x2,y2,a)=>on(a)>0?`<path d="M${x1},${y1} L${x2},${y2}" stroke="#fff" stroke-width="5" stroke-dasharray="10 8" opacity="${on(a)}"/><circle cx="${x2}" cy="${y2}" r="9" fill="#fff" opacity="${on(a)}"/>`:'';
    fg+=ln(250,880,408,1010,21.85)+ln(850,880,560,1092,22.44)+ln(250,1240,516,1168,22.89);
    let h=label('KONUŞMAK = 💪','org',320,92,pop(t,20.7),-2);
    h+=labelAt('YÜZ','red',170,860,50,pop(t,21.85),-4)+labelAt('DİL','red',900,860,50,pop(t,22.44),4)+labelAt('BOĞAZ','red',170,1280,50,pop(t,22.89),-3);
    if(t>23.3)h=label('ONLARCA KAS 💥','org',320,92,pop(t,23.35),-2);
    return {bg,fg,h,cam};
  }
  const lt2=t-24.95;const cam={z:lerp(1.0,1.06,P(t,24.95,28.1)),x:0,y:0};
  const vib=t<25.45;const gap=vib?10+16*Math.abs(Math.sin(t*38)):5+1.5*Math.sin(t*2);
  let bg=bgRect('#1D1550','#3A2A8A')+dust(t,22,31,{col:'#C8B6FF',a:.5,rmin:5,rmax:18,spd:12});
  const cc=id('en');DEFS+=`<clipPath id="${cc}"><circle cx="540" cy="900" r="390"/></clipPath>`;
  let fg=glow(540,900,470,vib?'#FF6B7D':'#7C8CFF',.5)+`<circle cx="540" cy="900" r="406" fill="#fff"/><circle cx="540" cy="900" r="390" fill="${rg('#2A0A14','#B84A5E',.5,.5,.6)}"/>`;
  fg+=`<g clip-path="url(#${cc})"><g transform="translate(540,900)">`;
  for(let i=1;i<7;i++)fg+=`<circle r="${i*62}" fill="none" stroke="#fff" stroke-width="3" opacity="${.08}"/>`;
  const cord=(s)=>{const sh=vib?Math.sin(t*60+s)*4:0;return `<g transform="scale(${s},1)"><path d="M420,-120 L${gap+34+sh},-120 Q${gap+sh},-60 ${gap+sh},0 Q${gap+sh},60 ${gap+34+sh},120 L420,120Z" fill="${lg('#FFC6CF','#F08A9C',0,0,1,0)}"/><path d="M${gap+40+sh},-96 Q${gap+16+sh},-40 ${gap+16+sh},0" stroke="#fff" stroke-width="10" fill="none" opacity=".5" stroke-linecap="round"/>`+
    (vib?`<path d="M220,-30 l16,-22 M220,30 l16,22" stroke="#7A1E34" stroke-width="9" stroke-linecap="round"/><path d="M200,-26 l-20,6 M200,30 l-20,-6" stroke="#7A1E34" stroke-width="9" stroke-linecap="round"/>`:`<path d="M180,-8 Q210,12 240,-8 M180,40 Q210,60 240,40" stroke="#7A1E34" stroke-width="9" fill="none" stroke-linecap="round" opacity=".0"/><path d="M170,-4 Q205,18 240,-4" stroke="#7A1E34" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M190,40 Q205,52 220,40" stroke="#7A1E34" stroke-width="8" fill="none" stroke-linecap="round"/>`)+`</g>`;};
  fg+=`<rect x="-${gap}" y="-300" width="${2*gap}" height="600" fill="#12040A"/>`+cord(-1)+cord(1);
  fg+=`</g></g>`;
  if(!vib){for(let i=0;i<3;i++){const p=((t*.5+i/3)%1);fg+=txt(760+p*70,520-p*150,'Z',70*(.6+p*.7),'#fff','middle',`opacity="${Math.sin(p*Math.PI)}"`);}}
  if(vib)for(let i=0;i<8;i++){const a=i*.8+t*9;fg+=`<path d="M${540+Math.cos(a)*440},${900+Math.sin(a)*440} l${Math.cos(a)*40},${Math.sin(a)*40}" stroke="#FF8FA3" stroke-width="10" stroke-linecap="round"/>`;}
  let h=label('SES TELLERİN','blk',330,84,pop(t,25.1),-2)+(t>26.6?label('DİNLENİYOR 😴','blu',1370,70,pop(t,26.7),2):label('TİTREŞİM!','red',1370,70,pop(t,25.05),2));
  return {bg,fg,h,cam};
}
function s5(t,lt){
  const cam={z:lerp(1,1.08,P(t,28.1,34.8)),x:0,y:lerp(0,-30,P(t,28.1,34.8))};
  let bg=bgRect('#CFE0FF','#9DB6F5')+rays(540,800,t,'#ffffff',.2)+dust(t,24,41,{col:'#fff',a:.6,rmin:6,rmax:22,spd:14});
  const L=[['Acaba akşam ne yesem?',28.75,30.2],['Şu şarkı çok güzeldi...',31.75,33.0],['Mesaj gelmiş miydi? 🤔',33.15,34.5]];
  const bp=pop(t,28.35,.5)*(1+(t>30.36&&t<30.7?.05*Math.sin((t-30.36)*60):0));
  let fg=shadowE(540,1420,230,30,.7);
  fg+=`<g transform="translate(540,640) scale(${bp}) translate(-540,-640)"><g fill="#fff">`;
  [[300,640,170],[540,550,230],[780,640,185],[420,740,160],[680,745,160]].forEach(([cx,cy,r])=>fg+=`<circle cx="${cx}" cy="${cy}" r="${r}"/>`);
  fg+=`<rect x="300" y="620" width="480" height="250" rx="60"/></g>`;
  fg+=`<circle cx="520" cy="960" r="42" fill="#fff"/><circle cx="470" cy="1040" r="28" fill="#fff"/><circle cx="440" cy="1095" r="17" fill="#fff"/>`;
  L.forEach(([s,a,b],i)=>{const n=Math.floor(s.length*P(t,a,b));const y=520+i*105;const cur=(t>a&&t<b+.6&&Math.floor(t*4)%2==0)?'▍':'';if(t>a)fg+=txt(210,y,s.slice(0,n)+cur,48,'#2A2F55','start');});
  // equalizer
  const act=(t>28.75&&t<30.3)||(t>31.75&&t<34.5);
  for(let i=0;i<20;i++){const hgt=act?14+34*Math.abs(Math.sin(t*9+i*1.3)):6;fg+=`<rect x="${300+i*24}" y="${846-hgt}" width="14" height="${hgt}" rx="7" fill="${lg('#7C8CFF','#B07CFF')}"/>`;}
  fg+=`</g>`;
  fg+=guy2({x:540,y:1250,s:.88,legs:true,mouth:'flat',lift:.5,eyeDy:-.7,eyeDx:Math.sin(t*1.3)*.5,armL:16,armR:16,shirt:'#4C7BD9'});
  let h='';
  h+=t<30.3?label('BEYNİN SUSAR MI? 🤔','wht',300,64,pop(t,28.4),-2):label('HAYIR!','red',300,120,pop(t,30.38,.3),-3);
  if(t>31.6)h=label('İÇ SES 🔊','org',300,96,pop(t,31.7),2);
  return {bg,fg,h,cam};
}
function s6(t,lt){
  const k=P(t,34.8,44.1);const cam={z:lerp(1,1.1,k),x:0,y:lerp(0,t>40.8?60:0,eio(P(t,40.8,42))*0+1)*0};
  let bg=bgRect('#0F2B3D','#0E6B6B');const r=rng(7);for(let i=0;i<40;i++)bg+=`<circle cx="${r()*1080}" cy="${r()*1100}" r="${1.5+r()*3}" fill="#fff" opacity="${.3+.5*Math.abs(Math.sin(t*1.5+i))}"/>`;
  bg+=dust(t,20,51,{col:'#7CFFD0',a:.45,rmin:6,rmax:20,spd:12});
  let fg='';
  const mp=pop(t,37.72,.5);
  if(mp>0){fg+=`<g transform="translate(540,650) scale(${mp}) translate(-540,-650)">`+glow(540,640,330,'#7CFFD0',.25)+
    `<path d="M240,760 A300,300 0 0,1 840,760Z" fill="${lg('#CFF8FF','#7ADFF0',0,0,0,1,.35,.15)}" stroke="#E8FFFF" stroke-width="8"/><path d="M300,640 A260,260 0 0,1 440,520" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/>`+mouse(520,690,.82,t)+`<rect x="215" y="758" width="650" height="26" rx="13" fill="#5E7A8C"/></g>`;
    const mu=pop(t,38.9,.4);if(mu>0)fg+=`<g transform="translate(790,500) scale(${mu})"><circle r="60" fill="#E8434B"/><path d="M-26,-12 L-10,-12 L12,-30 L12,30 L-10,12 L-26,12Z" fill="#fff"/><path d="M-34,-34 L34,34" stroke="#fff" stroke-width="10" stroke-linecap="round"/></g>`;}
  const cp=pop(t,39.5,.5);
  if(cp>0){const pr=P(t,39.9,40.9);fg+=`<g transform="translate(250,1010) scale(${cp})"><circle r="118" fill="#fff"/><circle r="100" fill="#E7F7FF"/><path d="M0,0 L0,-100 A100,100 0 ${pr>.5?1:0},1 ${Math.sin(pr*6.28)*100},${-Math.cos(pr*6.28)*100}Z" fill="#7ADFF0"/><line x1="0" y1="0" x2="${Math.sin(pr*6.28)*84}" y2="${-Math.cos(pr*6.28)*84}" stroke="#0E6B6B" stroke-width="9" stroke-linecap="round"/><circle r="11" fill="#0E6B6B"/>${txt(0,-132,'2 SAAT',40,'#fff','middle','stroke="#0E6B6B" stroke-width="10" paint-order="stroke"')}</g>`;}
  const bp=pop(t,40.9,.5);
  if(bp>0)fg+=`<g transform="translate(640,1250) scale(${bp}) translate(-640,-1250)">${brain2(640,1250,.92,P(t,40.95,41.6),P(t,41.84,43.6),t)}</g>`;
  const up=pop(t,42.97,.4);
  if(up>0)fg+=`<g transform="translate(950,1010) scale(${up})"><path d="M0,-70 L56,-6 L22,-6 L22,60 L-22,60 L-22,-6 L-56,-6Z" fill="${lg('#7CFFB0','#2DCB6E')}" stroke="#fff" stroke-width="5"/></g>`;
  let h=label('FARE DENEYİ 🐭','wht',300,76,pop(t,37.75),-2);
  if(t>40.9)h=label('HAFIZA MERKEZİ','pur',300,70,pop(t,40.95),-2);
  if(t>41.84)h=label('YENİ HÜCRELER ✨','grn',300,76,pop(t,41.9),2);
  return {bg,fg,h,cam};
}
function s7(t,lt){
  const cam={z:lerp(1,1.08,P(t,44.1,50.9)),x:0,y:0};
  let bg=bgRect('#FFF1B8','#FFCB8A')+rays(540,900,t,'#ffffff',.18)+dust(t,22,61,{col:'#fff',a:.6,rmin:6,rmax:20,spd:14});
  bg+=`<ellipse cx="540" cy="1480" rx="680" ry="150" fill="${rg('#ffffff','#ffffff',.5,.5,.5,.3,0)}"/>`;
  const gest=t>46.6&&t<49.0;const tilt=gest?-34*Math.abs(Math.sin((t-46.6)*3.4)):0;
  const sad=t>49.3;
  let fg=shadowE(290,1400,190,28,.7)+shadowE(800,1400,190,28,.7);
  fg+=guy2({x:290,y:960,s:.86,legs:true,mime:gest?1:0,mimeTilt:tilt,mouth:sad?'wavy':'flat',worry:sad?1:.3,lift:.4,sweat:sad?.9:0,armL:sad?150:14,armR:sad?150:14,shirt:'#4C7BD9',eyeDx:.5});
  fg+=guy2({x:790,y:960,s:.86,legs:true,flip:-1,mouth:t>49.05?'o':'flat',lift:.7,worry:.6,eyeDx:.4,eyeDy:-.3,armL:14,armR:14,shirt:'#E8434B',pants:'#3B3F5A',hair:'#2B1A12',seed:2});
  // A intent bubble
  const ia=pop(t,46.8,.4);if(ia>0)fg+=`<g transform="translate(290,520) scale(${ia})"><circle cx="0" cy="0" r="150" fill="#fff"/><circle cx="60" cy="170" r="22" fill="#fff"/><circle cx="90" cy="222" r="13" fill="#fff"/>${waterGlass(0,0,.9,.85)}</g>`;
  // B guesses
  const gi=t<48.4?0:t<49.0?1:2;const gt=[47.95,48.45,48.95][gi];
  const ib=pop(t,47.95,.4);if(ib>0){const ip=pop(t,gt,.3);fg+=`<g transform="translate(790,520) scale(${ib})"><circle cx="0" cy="0" r="150" fill="#fff"/><circle cx="-60" cy="170" r="22" fill="#fff"/><circle cx="-90" cy="222" r="13" fill="#fff"/><g transform="scale(${ip})">${gi===0?cup(0,10,.9,t):gi===1?bowl(0,10,.9,t):banana(0,10,.9)}</g>${t>49.4?`<path d="M-110,-110 L110,110 M110,-110 L-110,110" stroke="#E8434B" stroke-width="22" stroke-linecap="round" opacity="${P(t,49.4,49.6)}"/>`:''}</g>`;}
  fg+=confetti(t,49.05,0,540,500,1);
  let h=label('JEST VE MİMİK 🤌','wht',300,70,pop(t,46.65),-2);
  if(t>49.05)h=label('YANLIŞ ANLAŞILDI 😅','red',300,70,pop(t,49.1),-2);
  return {bg,fg,h,cam};
}
function s8(t,lt){
  const k=P(t,50.9,57.7);const cam={z:lerp(1,1.14,k),x:lerp(0,-26,k),y:lerp(0,-40,k)};
  const sg=id('sky');DEFS+=`<linearGradient id="${sg}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4E64C8"/><stop offset=".45" stop-color="#FF9E86"/><stop offset=".72" stop-color="#FFD9A0"/><stop offset="1" stop-color="#FFE9C0"/></linearGradient>`;
  let bg=`<rect x="-400" y="-400" width="1880" height="2400" fill="url(#${sg})"/>`;
  const r=rng(8);for(let i=0;i<30;i++)bg+=`<circle cx="${r()*1080}" cy="${r()*500}" r="${1.5+r()*2.5}" fill="#fff" opacity="${.5*(1-P(t,50.9,57))*(.5+.5*Math.sin(t*2+i))}"/>`;
  const sy=lerp(1180,900,eio(P(t,50.9,57.7)));
  bg+=glow(540,sy,520,'#FFE6A8',.8)+`<circle cx="540" cy="${sy}" r="150" fill="${rg('#FFF8D0','#FFD36A',.5,.5,.6)}"/>`;
  const mt=(k2,col,base,amp,seed)=>{const rr=rng(seed);let d=`M-400,${base+400}`;let x=-400;while(x<1500){d+=` L${x},${base-rr()*amp}`;x+=110+rr()*90;}d+=` L1500,${base+400}Z`;return `<path d="${d}" transform="translate(${-CAM.x*k2*.4},0)" fill="${col}"/>`;};
  bg+=mt(.2,'#B58BC4',1000,220,3)+mt(.35,'#8C6FB8',1090,200,5)+mt(.5,'#5F55A0',1190,170,9);
  for(let i=0;i<4;i++)bg+=`<ellipse cx="${(i*320+t*18)%1500-200}" cy="${1130+i*50}" rx="360" ry="34" fill="#fff" opacity=".18"/>`;
  let fg=`<path d="M-400,1450 Q200,1330 540,1400 Q900,1470 1480,1340 L1480,2200 L-400,2200Z" fill="${lg('#3B4A8E','#1F2A5E')}"/>`;
  fg+=sitter(170,1335,.82,'#E8767A',1)+sitter(400,1385,1.0,'#4C95F5',2)+sitter(690,1385,1.0,'#4BD37B',3,'#2B1A12')+sitter(920,1335,.82,'#FFC531',4,'#1A1A22');
  fg+=dust(t,34,71,{col:'#FFE9A8',a:.7,rmin:4,rmax:14,spd:20,y0:300,y1:1700});
  const on=P(t,55.47,57.2);
  for(let i=0;i<10;i++){const lit=on*10>i;const pp=lit?pop(t,55.5+i*.17,.35):0;fg+=`<circle cx="${180+i*80}" cy="1712" r="${22}" fill="${lit?'#FFD25A':'#ffffff33'}" stroke="#fff" stroke-width="4" transform="translate(${180+i*80},1712) scale(${.7+.3*pp}) translate(${-(180+i*80)},-1712)"/>`;}
  let h=label('VİPASSANA 🧘','wht',300,84,pop(t,54.0),-2);
  if(t>55.4)h=label('10 GÜN SESSİZLİK','org',300,80,pop(t,55.45),2);
  return {bg,fg,h,cam};
}
function s9(t,lt){
  const k=P(t,57.7,64.3);const cam={z:lerp(1,1.1,k),x:0,y:lerp(0,-40,k)};
  const R=room(t,{night:.85,w1:'#4A4F9E',w2:'#2B2F72',fl1:'#7A5640',fl2:'#3E2B22',curtain:'#8B63E0',rug:'#C06A8A'});
  let bg=R.b+glow(540,700,520,'#FFB86B',.18);
  const eyes=t>61.7?1:0;
  let fg=R.f+shadowE(540,1385,220,30,.8);
  fg+=guy2({x:540,y:930,s:1.0,legs:true,closed:eyes,mouth:'smile',armR:t>61.9?-62:14,armL:14,heartGlow:P(t,62.3,62.9),shirt:'#4C7BD9',lift:-.1});
  // converging sound rings
  if(t>62.5){for(let i=0;i<4;i++){const p=((t*.55+i/4)%1);fg+=`<circle cx="500" cy="1022" r="${lerp(460,70,p)}" fill="none" stroke="#FF9FB6" stroke-width="${10*(1-p)+2}" opacity="${Math.sin(p*Math.PI)*.8}"/>`;}}
  fg+=dust(t,26,81,{col:'#FFD9A0',a:.55,rmin:5,rmax:18,spd:12});
  const sp=pop(t,60.0,.5);
  if(sp>0)fg+=shieldCheck(540,500,sp*.82);
  let h=label('SAĞLIKLI BİRİ İÇİN','wht',270,56,pop(t,57.98),-2);
  if(t>60.0)h=label('TEHLİKELİ DEĞİL ✅','grn',270,80,pop(t,60.05),-2);
  if(t>61.7)h=label('KENDİNİ DİNLE 💗','pur',270,88,pop(t,61.75),2);
  return {bg,fg,h,cam};
}
function s10(t,lt){
  const R=room(t,{});const cam={z:lerp(1.12,1.0,eio(P(t,64.3,66))),x:0,y:lerp(-60,0,eio(P(t,64.3,66)))};
  const pk=P(t,64.75,65.3);const tape=t<65.4?1:1-P(t,65.4,65.5);
  const talking=t>65.3&&t<66.5;
  let fg=R.f+guy2({x:540,y:930,s:.98,legs:true,tape:t<65.5?tape:0,peel:pk,talk:talking?.5+.5*Math.sin(t*16):0,mouth:t>66.5?'grin':'smile',lift:.5,armL:t>65.3?150:14,armR:t>65.3?150:14,shirt:'#4C7BD9'});
  fg+=dust(t,26,3,{col:'#FFF3C4',a:.55,rmin:5,rmax:20,spd:14});
  [[220,720,-12,65.35],[860,640,10,65.5],[170,1020,8,65.65],[900,1000,-8,65.8]].forEach(([x,y,r,t0])=>{const p=pop(t,t0,.4);if(p>0)fg+=sprite(x,y+Math.sin(t*3+x)*8,p*.95,r,1,'#fff');});
  fg+=confetti(t,65.3,34,540,780,3);
  let h=t<65.3?'':label('SIRADAKİ KONU NE OLSUN?','wht',300,60,pop(t,65.0),-2)+label('YORUMLARA YAZ 👇','org',420,86,pop(t,65.45),2);
  return {bg:R.b,fg,h,cam};
}
