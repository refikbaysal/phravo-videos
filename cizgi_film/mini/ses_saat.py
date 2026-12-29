KARE = 204; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
def zirr(d, bogu=False):
    x = np.zeros(int((d+.5)*SR)); n = int(d/.05)
    for k in range(n): t = tt(.35); f = (2150, 2620)[k % 2]; y = (np.sin(TAU*f*t)+.6*np.sin(TAU*f*1.52*t)+.35*np.sin(TAU*f*2.4*t))*np.exp(-t*16)*np.minimum(t/.001, 1); i = int(k*.05*SR); x[i:i+len(y)] += y[:len(x)-i]
    if bogu: t = np.arange(len(x))/SR; x = alcak(x, 2300)*.55+.9*np.sin(TAU*170*t)*(.5+.5*np.sign(np.sin(TAU*20*t)))*np.minimum(1, np.maximum(0, (d-t)/.05)); x = alcak(x, 2300)
    return x/np.abs(x).max()
def horla(t0, g=.3): add(alcak(rng.normal(0, 1, int(.45*SR)), 700)*np.hanning(int(.45*SR))*(.6+.4*np.sin(TAU*26*tt(.45)[:int(.45*SR)])), t0, g*2.2, -.1, .1); add(vizz(520, 300, .4, 7, .03), t0+.5, g*.35, -.1, .3)
B = .30
ritim(T(1), B, ('C', 'F', 'C', 'G'), 9, .45); ritim(T(87), B, ('C', 'Am', 'F', 'G'), 13, .40)
horla(T(1), .30); [add(tik(), T(k), .25, .4) for k in (1, 7, 13)]
add(zirr((67-17)/24), T(17), .36, .4, .2)
konus(T(23), 'mm-mı', 230, .25); add(boing(260, .3), T(37), .20); konus(T(43), 'hö-mm-o', 200, .34, 0, .16)
add(vus(.35), T(59), .5); add(hece('a', 240, 420, .30), T(61), .34); add(vus(.25, 500, 3000), T(66), .5, .3)
add(pop(300, .14), T(72), .6); add(hece('u', 330, 120, .22), T(75), .45); add(sweep(420, 90, .20), T(77), .35); add(gum(.6), T(80), .35)
konus(T(84), 'mmu-aa', 260, .24, 0, .15); horla(T(94), .26)
for a, b, h in ((109, 127, 1.), (143, 159, 1.08), (171, 185, 1.18)):
    add(zirr((b-a)/24, True), T(a), .50); add(boing(170*h, .5), T(a), .34); ciglik(T(a+1), .42, 430*h, .32); add(gum(.8), T(a+10), .35); add(pop(700*h), T(a), .35)
konus(T(130), 'u-uu', 260, .24, 0, .15); konus(T(162), 'o-uf', 240, .25, 0, .15)
[add(pop(900, .06), T(k), .22, .2) for k in (189, 193, 197)]; add(zirr(.16, True), T(195), .38); konus(T(197), 'i!', 460, .22)
bitir()
