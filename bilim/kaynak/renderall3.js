const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/anim.html');
await p.evaluate(w=>setWords(w),JSON.parse(fs.readFileSync('words.json')));
const KN=JSON.parse(fs.readFileSync('warp3.json'));const warp=t=>{for(let k=1;k<KN.length;k++){if(t<=KN[k][0]){const [a0,b0]=KN[k-1],[a1,b1]=KN[k];return b0+(b1-b0)*(t-a0)/(a1-a0);}}return KN[KN.length-1][1];};const FPS=30,DUR=KN[KN.length-1][0],N=Math.round(FPS*DUR);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','video3.mp4'],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),warp(i/FPS));const buf=await p.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log(i);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
