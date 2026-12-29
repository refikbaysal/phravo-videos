KARE = 204; exec(open('/home/user/phravo-videos/cizgi_film/ses_kit.py').read())
P1, P2, P3, UC, KUK = 31, 69, 101, 12, 141
ritim(T(1), .30, ('C', 'F', 'C', 'G'), 17, .50)
def tikir(a, b, h, g): [add(tik(h*(1+.12*(-1)**k), .04), T(f), g*(.5+.5*(f-a)/(b-a)), .2*(-1)**k, .1) for k, f in enumerate(range(a, b, 2))]
def cat(f, h):                    # catlak + acilma + kabuk dusmesi
    add(tik(1500*h, .06), T(f), .5); add(firca(), T(f), .9); add(pop(330*h, .14), T(f), .55); add(boing(200*h, .45), T(f+1), .26); add(vus(.3), T(f+1), .5)
    add(pat(260*h), T(f+UC), .5); add(tik(900*h, .08), T(f+17), .35, -.4); add(tik(1100*h, .07), T(f+21), .2, -.4)
tikir(1, 30, 1500, .22); add(tik(2600, .05), T(13), .5); add(firca(), T(13), .6); add(tik(2300, .05), T(19), .5); add(firca(), T(19), .7); konus(T(5), 'uu?', 230, .34)
cat(P1, 1.); konus(T(P1+UC+2), 'oo?', 330, .34); tikir(55, 68, 1900, .22); add(tik(2900, .05), T(57), .5); add(firca(), T(57), .6); add(firca(), T(63), .7)
cat(P2, 1.3); konus(T(P2+UC+1), 'ee?', 460, .32); tikir(87, 100, 2400, .22); add(tik(3200, .05), T(89), .5); add(firca(), T(89), .6); add(firca(), T(95), .7)
cat(P3, 1.65); civ(T(116), .30, 1.25)
n = tt(.62); add(hisirt(.62, 3)*(n/.62)**1.5, T(126), .55, 0, .1); add(sweep(300, 760, .6)*(n[:int(.6*SR)]/.6)**2, T(126), .07)      # derin nefes
d = 1.42; n = tt(d); z = np.minimum(1, n/.04)*np.minimum(1, (d-n)/.35); tit = .62+.38*np.sin(TAU*27*n+2*np.sin(TAU*3*n))
k = (hece('a', 175, 88, d, .03, .25)+.8*hece('o', 118, 62, d, .05, .2))*tit; h = alcak(rng.normal(0, 1, len(n)), 1300); h /= np.abs(h).max(); x = np.tanh(2.4*(k+.7*h*tit))*z
add(x, T(KUK), .85, 0, .35); add(ugul(d, 120)*z, T(KUK), .7); add(gum(1.), T(KUK), .6)
[add(tik(700+170*j, .05), T(147+4*j), .16, .5*(-1)**j) for j in range(6)]
civ(T(187), .75, 1.35); add(box(84, .5), T(189), .10); add(box(88, .5), T(192), .08)
bitir(-15.)
