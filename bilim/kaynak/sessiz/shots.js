const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
await p.goto('file://'+__dirname+'/sessiz.html');
const HL=['16','bin','refleksle','otomatik','onlarca','Hayır','iki','yeni','yanlış','Vipassana','on','tehlikeli','dinlersin','yorumlara'];
await p.evaluate(([w,h])=>setWords(w,h),[JSON.parse(fs.readFileSync('words.json')),HL]);
const ts=process.argv.slice(2).map(Number);fs.mkdirSync('shots',{recursive:true});
for(const t of ts){await p.evaluate(t=>render(t),t);await p.screenshot({path:`shots/t${t}.jpg`,type:'jpeg',quality:85});}
await b.close();})();
