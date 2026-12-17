import numpy as np, wave, json, sys
KN=None
def inv(t):
    if not KN: return t
    for k in range(1,len(KN)):
        if t<=KN[k][1]:
            a0,b0=KN[k-1];a1,b1=KN[k];return a0+(a1-a0)*(t-b0)/(b1-b0)
    return KN[-1][0]
SR=44100; DUR=60.1
N=int(SR*DUR); mus=np.zeros(N); fx=np.zeros(N)
np.random.seed(1)
def note(f,d=0.6,amp=0.3):
    t=np.arange(int(SR*d))/SR
    env=np.exp(-t*7)*(1-np.exp(-t*400))
    return amp*env*(np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*f*4*t)*np.exp(-t*20)+0.2*np.sin(2*np.pi*f*2*t))
def add(buf,sig,at):
    i=int(at*SR)
    if i<0 or i>=len(buf): return
    j=min(len(buf),i+len(sig)); buf[i:j]+=sig[:j-i]
mid=lambda m:440*2**((m-69)/12)
bpm=112; beat=60/bpm
chords=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]
pattern=[0,1,2,1,0,2,1,2]
b=0;t=0
while t<DUR-1:
    ch=chords[(b//8)%4]; m=ch[pattern[b%8]]+12
    add(mus,note(mid(m),0.5,0.16),t)
    if b%8==0: add(mus,note(mid(ch[0]-12),1.6,0.22),t)
    if b%4==2: add(mus,note(mid(ch[0]-12),0.8,0.12),t)
    sh=np.random.randn(int(SR*0.05))*np.exp(-np.arange(int(SR*0.05))/SR*80)*0.03
    add(mus,sh,t+beat/2)
    b+=1;t+=beat/2
tt=np.arange(N)/SR; mus*=np.clip((DUR-tt)/2.0,0,1)
def whoosh(d=0.45):
    n=int(SR*d); x=np.random.randn(n); t=np.arange(n)/SR
    y=np.convolve(x,np.ones(30)/30,'same')-np.convolve(x,np.ones(6)/6,'same')*0.2
    return y*np.sin(np.pi*t/d)**2*0.5
def pop():
    t=np.arange(int(SR*0.12))/SR; f=600+1400*np.exp(-t*40)
    return 0.35*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)
def ding(): return note(1568,1.2,0.25)+note(2093,1.2,0.15)
def tick():
    t=np.arange(int(SR*0.03))/SR; return 0.25*np.sin(2*np.pi*3000*t)*np.exp(-t*200)
def boing():
    t=np.arange(int(SR*0.5))/SR; f=200+120*np.sin(2*np.pi*12*t)*np.exp(-t*4)
    return 0.3*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5)
def spooky(d=5.5):
    t=np.arange(int(SR*d))/SR; f=330+40*np.sin(2*np.pi*0.7*t)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)+0.6*np.sin(2*np.pi*np.cumsum(f*1.5+8*np.sin(2*np.pi*0.3*t))/SR)
    return 0.12*s*np.clip(t/1.0,0,1)*np.clip((d-t)/1.0,0,1)
def water(d=1.6):
    n=int(SR*d);x=np.random.randn(n);y=np.convolve(x,np.ones(60)/60,'same');t=np.arange(n)/SR
    bub=sum(np.sin(2*np.pi*(500+k*130)*t)*np.exp(-((t-k*0.11)%0.2)*40)*0.05 for k in range(8))
    return (y*1.5+bub)*np.sin(np.pi*t/d)*0.6
F=lambda a:a
def wind(d):
    n=int(SR*d);x=np.random.randn(n);y=np.convolve(x,np.ones(80)/80,'same');t=np.arange(n)/SR
    return y*3*(0.6+0.4*np.sin(2*np.pi*0.8*t))*np.clip(t/0.5,0,1)*np.clip((d-t)/0.5,0,1)*0.5
def screech():
    t=np.arange(int(SR*0.7))/SR;f=1800+300*np.sin(2*np.pi*30*t)
    return 0.12*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3)
for a in [3.1,12.0,22.1,25.9,33.3,38.9,48.9,54.6]: add(fx,whoosh(),a-0.05)
for a in [0.05,0.65,1.75,3.15,4.9,5.55,10.3,13.9,14.4,16.6,18.35,19.9,23.98,27.0,27.5,29.25,31.0,33.4,35.5,40.45,42.9,43.9,45.0,46.9,49.95,51.9,55.25,56.8,57.3]: add(fx,pop(),a)
def growl(d=1.4):
    t=np.arange(int(SR*d))/SR; f=70+25*np.sin(2*np.pi*3*t)+np.random.randn(len(t))*4
    return 0.35*np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)*(0.6+0.4*np.sin(2*np.pi*11*t))
add(fx,growl(),7.7)
add(fx,wind(2.5),14.3)
for k in range(16): add(fx,tick(),45.25+k*0.055)
add(fx,ding(),38.95); add(fx,boing(),29.25); add(fx,boing(),53.06)
def beep(at):
    t=np.arange(int(SR*0.12))/SR; add(fx,0.18*np.sin(2*np.pi*1000*t),at)
for k in range(4): beep(55.2+k*0.35)
out=mus*0.55+fx
out=out/max(1e-9,np.abs(out).max())*0.5
w=wave.open(sys.argv[2] if len(sys.argv)>2 else 'bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
