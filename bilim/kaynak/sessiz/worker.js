const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{const [a,b,out]=[+process.argv[2],+process.argv[3],process.argv[4]];const FPS=60;
const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/sessiz.html');
const HL=['16','bin','refleksle','otomatik','onlarca','Hayır','iki','yeni','yanlış','Vipassana','on','tehlikeli','dinlersin','yorumlara'];
await p.evaluate(([w,h])=>setWords(w,h),[JSON.parse(fs.readFileSync('words.json')),HL]);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
for(let i=a;i<b;i++){await p.evaluate(t=>render(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:96});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('done',out);})();
