import numpy as np, wave, json, sys
KN=None
def inv(t):
    if not KN: return t
    for k in range(1,len(KN)):
        if t<=KN[k][1]:
            a0,b0=KN[k-1];a1,b1=KN[k];return a0+(a1-a0)*(t-b0)/(b1-b0)
    return KN[-1][0]
SR=44100; DUR=64.7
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
bpm=104; beat=60/bpm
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

def pad(f,d,amp=0.05):
    t=np.arange(int(SR*d))/SR
    s=sum(np.sin(2*np.pi*f*k*t+k)*a for k,a in [(1,1),(2,.3),(1.005,.6)])
    return amp*s*np.clip(t/1.2,0,1)*np.clip((d-t)/1.2,0,1)
def rip(d=0.5):
    n=int(SR*d);x=np.random.randn(n);t=np.arange(n)/SR
    y=x*(np.random.rand(n)>0.5)*np.exp(-t*4)
    return y*0.35
def click():
    t=np.arange(int(SR*0.02))/SR;return 0.22*np.random.randn(len(t))*np.exp(-t*250)+0.12*np.sin(2*np.pi*1800*t)*np.exp(-t*200)
def buzz(d=0.5):
    t=np.arange(int(SR*d))/SR;return 0.18*np.sign(np.sin(2*np.pi*140*t))*np.sin(2*np.pi*40*t)**2*np.clip((d-t)/0.1,0,1)
def bowl(d=3.5):
    t=np.arange(int(SR*d))/SR
    return 0.22*(np.sin(2*np.pi*392*t)+0.5*np.sin(2*np.pi*392*2.76*t)*np.exp(-t*2))*np.exp(-t*1.1)*(1-np.exp(-t*80))
def heart(): 
    t=np.arange(int(SR*0.18))/SR;return 0.3*np.sin(2*np.pi*55*t)*np.exp(-t*18)
def sparkle():
    return note(2093,0.6,0.12)+note(2637,0.6,0.1)+note(3136,0.6,0.08)
for a in [0,16,32,48]:
    add(mus,pad(mid(48),16,0.05),a); add(mus,pad(mid(55),16,0.03),a)


def drip():
    t=np.arange(int(SR*0.25))/SR;f=1400-900*t/0.25*3
    return 0.3*np.sin(2*np.pi*np.cumsum(np.maximum(f,300))/SR)*np.exp(-t*18)
def splash():
    n=int(SR*0.5);x=np.random.randn(n);t=np.arange(n)/SR
    return np.convolve(x,np.ones(20)/20,'same')*np.exp(-t*8)*0.6
def sizzle(d=2.5):
    n=int(SR*d);x=np.random.randn(n);t=np.arange(n)/SR
    return (x-np.convolve(x,np.ones(5)/5,'same'))*0.18*np.clip(t/0.4,0,1)*np.clip((d-t)/0.5,0,1)
def rain(d=2.0):
    n=int(SR*d);x=np.random.randn(n);t=np.arange(n)/SR
    y=np.convolve(x,np.ones(8)/8,'same')*(np.random.rand(n)>0.6)
    return y*0.7*np.clip(t/0.3,0,1)*np.clip((d-t)/0.4,0,1)
def rumble(d=3):
    n=int(SR*d);x=np.random.randn(n);t=np.arange(n)/SR
    return np.convolve(x,np.ones(200)/200,'same')*3*np.clip(t/0.5,0,1)*np.clip((d-t)/0.6,0,1)*0.5
def glug(d=2.0):
    t=np.arange(int(SR*d))/SR;f=300+200*np.sin(2*np.pi*(2+3*t/d)*t)
    return 0.2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.clip(t/0.2,0,1)*np.clip((d-t)/0.3,0,1)
def sparkle():
    return note(2093,0.6,0.12)+note(2637,0.6,0.1)+note(3136,0.6,0.08)
for a in [5.7,11.9,19.0,24.3,30.3,37.5,43.6,51.8,57.4]: add(fx,whoosh(0.5),a-0.18)
for a in [0.3,2.3,2.9,3.1,4.2,6.0,7.0,9.8,13.0,15.9,17.1,19.1,19.3,20.3,21.4,22.4,24.6,26.6,28.2,31.0,31.4,33.0,34.6,37.9,40.1,40.8,41.6,43.9,47.7,48.65,49.9,52.0,52.6,53.8,54.9,55.2,58.3,61.7,62.6]: add(fx,pop(),a)
add(fx,boing(),2.3); add(fx,buzz(0.6),7.1); add(fx,buzz(0.5),10.4); add(fx,ding(),17.2); add(fx,sparkle(),41.8); add(fx,bowl(),52.0); add(fx,sparkle(),61.9)
for a in np.arange(19.6,24.0,0.43): add(fx,heart(),a); add(fx,heart(),a+0.15)
for a in np.arange(25.2,27.0,0.9): add(fx,heart(),a)
for a in np.arange(33.0,35.8,0.15): add(fx,tick(),a)
out=mus*0.55+fx






out=out/max(1e-9,np.abs(out).max())*0.5
w=wave.open(sys.argv[2] if len(sys.argv)>2 else 'bed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
