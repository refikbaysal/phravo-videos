// Kaydırmalı gönderi slaytları (sarı tema, 1080x1350).
// Kullanım: node kaydirmali/12.js <çıktı_klasörü>   (10. slayt sabit: son_slayt.jpg)
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const css = `*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;font-family:Inter,"Noto Color Emoji";color:#0f1629;
background:radial-gradient(circle,rgba(160,120,30,.16) 2px,transparent 2.5px) 27px 27px/54px 54px,radial-gradient(ellipse 380px 520px at 700px 60px,rgba(150,135,90,.32),transparent),radial-gradient(ellipse 700px 260px at 0 590px,rgba(170,150,90,.28),transparent),linear-gradient(165deg,#fff3d6,#ffe39d 45%,#ffd77c 70%,#ffcb66)}
.p{position:absolute;top:56px;left:70px;width:941px;display:flex;gap:7px}.p i{flex:1;height:7px;border-radius:7px;background:#e6c375}.p i:first-child{background:#0f1629}
.f{position:absolute;bottom:50px;left:70px;right:70px;display:flex;justify-content:space-between;font-weight:700;font-size:34px}.f span{font-weight:500;font-size:30px;color:#5d6472}
.m{position:absolute;top:100px;bottom:120px;left:70px;right:70px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.pill{background:#0f1629;color:#ffc53d;font-weight:800;font-size:40px;padding:12px 38px;border-radius:50px;box-shadow:0 12px 30px rgba(90,70,20,.25)}.go{color:#fff;font-size:44px;padding:16px 40px}
.c{background:#fff8ea;border-radius:36px;box-shadow:0 12px 34px rgba(90,70,20,.2)}o{color:#d97a13}
.q{font-weight:700;font-size:50px}
.b{padding:30px 40px;font-size:44px;font-weight:600;line-height:1.3;text-align:left;max-width:760px}
.bl{filter:blur(15px);opacity:.75}
.o{display:flex;align-items:center;gap:30px;width:820px;padding:22px 34px;font-size:54px;font-weight:800;margin-top:22px}.o u{text-decoration:none;width:76px;height:76px;border-radius:50%;background:#0f1629;color:#ffc53d;display:flex;align-items:center;justify-content:center;font-size:42px}
.gap{display:inline-block;width:140px;border-bottom:8px solid #d97a13;color:#d97a13;text-align:center}
.p i.on{background:#0f1629!important}.p i:first-child{background:#0f1629}
.h{font-weight:800;font-size:66px;line-height:1.15;letter-spacing:-1px}.s{font-weight:600;font-size:46px;color:#6b6a62;line-height:1.35}
.k{width:940px;margin-top:22px;padding:28px 30px 28px 36px;border-left:14px solid #0f1629;border-radius:30px;text-align:left;display:flex;align-items:center;gap:28px}
.en{font-weight:700;font-size:44px;line-height:1.3}.tr{font-weight:500;font-size:36px;color:#5d6472;margin-top:14px;line-height:1.3}
.ic{flex:none;width:72px;height:72px;border-radius:50%;border:4px solid;font-weight:900;font-size:38px;display:flex;align-items:center;justify-content:center}
.hl{background:#0f1629;color:#ffc53d;border-radius:12px;padding:2px 12px;white-space:nowrap}.g{color:#128a5c}.rh{background:#d13c3c;color:#fff}.gh{background:#128a5c;color:#fff}
.t{color:#fff;font-weight:800;font-size:36px;padding:10px 30px;border-radius:40px;margin-top:36px;background:#0f1629}`;
const G='#128a5c',R='#d13c3c',A='#d6962a',N='#0f1629';
const hl=(x,c='')=>`<span class="hl ${c}">${x}</span>`;
const ic=(x,c)=>`<div class="ic" style="color:${c};background:${c}33">${x}</div>`;
const k=(en,tr,c=N,i='')=>`<div class="c k" style="border-color:${c}">${i}<div><div class="en">${en}</div>${tr?`<div class="tr">→ ${tr}</div>`:''}</div></div>`;
const t=(x,c=N)=>`<div class="t" style="background:${c}${c===N?';color:#ffc53d':''}">${x}</div>`;
const err=(a,b)=>`<div class="c k" style="border-color:${R};display:block">${[[a,'✕',R],[b,'✓',G]].map(([x,y,c],j)=>`<div style="display:flex;align-items:center;gap:28px;margin-top:${j*16}px">${ic(y,c)}<div class="en">${x}</div></div>`).join('')}</div>`;
const etiket = no => `<div class="pill">İNGİLİZCE KALIP &nbsp;•&nbsp; #${no}</div>`;
const git = x => `<div class="pill go" style="margin-top:56px">${x} &nbsp;→</div>`;
// Mesajlaşma tarzı kapak: gelen mesaj, giden mesaj, bulanık cevap
const mesaj = (no, gelen, giden, cevap) => `${etiket(no)}<div class="c b" style="margin-top:56px;align-self:flex-start;border-bottom-left-radius:8px">${gelen}</div>
<div class="c b" style="margin-top:28px;align-self:flex-end;background:#0f1629;color:#fff;border-bottom-right-radius:8px;max-width:880px">${giden}</div>
<div class="q" style="margin-top:64px">Son mesajı İngilizce nasıl yazarsın?</div>
<div class="c" style="margin-top:36px;width:900px;height:170px;border:5px solid #0f1629;display:flex;align-items:center;justify-content:center;position:relative;font-weight:800;font-size:60px"><span class="bl">${cevap}</span><b style="position:absolute;width:112px;height:112px;border-radius:50%;border:4px solid #0f1629;background:#d0cec8;display:flex;align-items:center;justify-content:center">?</b></div>${git('Cevap için kaydır')}`;

async function uret(no, S) {
  const out = process.argv[2] || "."; fs.mkdirSync(out, { recursive: true });
  const ad = n => path.join(out, `phravo_carousel_${no}_${String(n).padStart(2, "0")}.jpg`);
  const b=await chromium.launch();await Promise.all(S.map(async(h,n)=>{const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.setContent(`<html lang=tr><style>${css}</style><body><div class=p>${Array.from({length:10},(_,i)=>`<i class="${i<=n?'on':''}"></i>`).join('')}</div><div class=m>${h}</div><div class=f>@phravo<span>${n+1}/10</span><div>Kaydır →</div></div>`);await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>{const r=[];const m=document.querySelector('.m').getBoundingClientRect();for(const e of document.querySelectorAll('.m *')){const b=e.getBoundingClientRect(),c=e.closest('.c')?.getBoundingClientRect()||m;if(b.left<c.left-20||b.right>c.right+1||b.top<m.top||b.bottom>m.bottom)r.push(e.textContent.slice(0,40))}return r});if(o.length)console.log('TAŞMA',n+1,o);
await p.screenshot({path:ad(n+1),type:'jpeg',quality:93})}));await b.close();
  fs.copyFileSync(path.join(__dirname, "son_slayt.jpg"), ad(10));
}
module.exports = { G, R, A, N, hl, ic, k, t, err, etiket, git, mesaj, uret };
