import numpy as np, wave, json, sys
KN=json.load(open(sys.argv[1])) if len(sys.argv)>1 else None
def inv(t):
    if not KN: return t
    for k in range(1,len(KN)):
        if t<=KN[k][1]:
            a0,b0=KN[k-1];a1,b1=KN[k];return a0+(a1-a0)*(t-b0)/(b1-b0)
    return KN[-1][0]
SR=44100; DUR=(KN[-1][0] if KN else 61.0)+0.5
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
bpm=116 if KN else 104; beat=60/bpm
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
F=lambda a:inv(a)
for a in [2.15,7.3,14.0,21.3,26.0,32.4,42.9,49.9,56.0]: add(fx,whoosh(),F(a)-0.05)
for a in [0.05,0.95,2.3,7.35,11.2,12.5,17.4,19.0,21.4,24.1,24.2,30.9,32.45,33.6,38.45,39.3,41.2,42.95,47.0,48.0,52.5,54.8,55.1,57.9,58.3]: add(fx,pop(),F(a))
for k in range(60):
    a=2.3+k*0.083
    if a<7.2: add(fx,tick(),F(a))
add(fx,ding(),F(32.5)); add(fx,ding(),F(54.8))
for a in [17.95,19.05,20.15]: add(fx,boing(),F(a))
add(fx,spooky(F(31.9)-F(26.4)+0.5),F(26.4))
add(fx,water(F(49.4)-F(47.9)+0.2),F(47.9))
for k in range(9): add(fx,tick(),F(38.5+k*0.09))
out=mus*0.55+fx
out=out/max(1e-9,np.abs(out).max())*0.5
w=wave.open(sys.argv[2] if len(sys.argv)>2 else 'bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
