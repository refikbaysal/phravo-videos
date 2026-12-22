const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CE',m.text())});
await p.goto('file://'+__dirname+'/beyin.html');
const HL=['efsane','yüzde','iki','yirmisini','her','aktif','görevi','bozulur','yanlış','sürekli','yorumlara'];
await p.evaluate(([w,h])=>setWords(w,h),[JSON.parse(fs.readFileSync('words.json')),HL]);
fs.mkdirSync('shots',{recursive:true});
for(const t of process.argv.slice(2)){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`shots/t${t}.jpg`,type:'jpeg',quality:85});}
await b.close();})();
