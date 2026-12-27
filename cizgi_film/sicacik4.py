"""SICACIK 4 - DEV: serinin 4. bolumu (28 sn). Kullanim: python3 sicacik4.py CIKTI KARELER [genislik] [ornek]"""
import sicacik3
globals().update({k: v for k, v in vars(sicacik3).items() if not k.startswith('__')})
rng = np.random.default_rng(94); sahne.rng = rng; OLD4 = set(col.objects)

# ================================================================ ZEMIN: iz artik yuzu kameraya donuk
def gh4(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); d = iz2(x, -y); w = 1-sst(-1.0, .25, d); return gh(x, np.clip(y, -20, 48))*(1-w)+(Z3+.02*np.sin(x*2.7+y)*np.cos(y*3.1))*w+.38*np.exp(-((d-.55)/.55)**2)
xs = np.unique(np.r_[np.linspace(-90, 40, 170), np.linspace(X0-7, X0+7, 200)]); ys = np.unique(np.r_[np.linspace(-100, 48, 220), np.linspace(-13, 11, 320)]); gx4, gy4 = np.meshgrid(xs, ys, indexing='ij'); n1_, n2_ = len(xs), len(ys)
GR4 = mesh('zemk4', np.stack([gx4, gy4, gh4(gx4, gy4)], -1).reshape(-1, 3), [(i*n2_+j, (i+1)*n2_+j, (i+1)*n2_+j+1, i*n2_+j+1) for i in range(n1_-1) for j in range(n2_-1)], m_snow)
gh5 = lambda x, y: (lambda q: gh4(x, y)*(1-q)+(Z3+.02*np.sin(x*2.7+y)*np.cos(y*3.1))*q)(sst(-4.2, -6.2, y)*sst(6.2, 4.4, np.abs(x-X0))*sst(-17, -13.5, y))   # kameranin onu acik
GR5 = mesh('zemk5', np.stack([gx4, gy4, gh5(gx4, gy4)], -1).reshape(-1, 3), [(i*n2_+j, (i+1)*n2_+j, (i+1)*n2_+j+1, i*n2_+j+1) for i in range(n1_-1) for j in range(n2_-1)], m_snow)
YAK = [k for k, (x, y, s_) in enumerate(PP) if abs(x-X0) < 17 and -14 < y < 42]
IZP4 = [k for k, (x, y, s_) in enumerate(PP) if float(iz2(x, -y)) < 1.2]; DVP = [k for k, (x, y, s_) in enumerate(PP) if abs(x-X0) < 14 and 6 < y < 40]

# ================================================================ DEV (1 birim = 1/10 dunya)
m_ten, n, o = newmat('ten'); sgk = n('ShaderNodeValue'); mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, sgk.outputs[0]); n.set(mx, 6, lin('#f2b6a6')); n.set(mx, 7, lin('#8fa6ea')); nz = n('ShaderNodeTexNoise', Vector=n('ShaderNodeTexCoord').outputs[3], Scale=14., Detail=3.)
b = n('ShaderNodeBsdfPrincipled', Roughness=.55, i0=mx.outputs[2]); n.set(b, 'Sheen Weight', .3); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.12, Distance=.02, Height=nz.outputs[0]).outputs[0]); n.set(o, 0, b.outputs[0])
m_yuz = pbr('yuz', '#f0b9a8', .6, Sheen_Weight=.3); m_pad = pbr('pad', '#ff8f9f', .6); m_byd = pbr('byd', '#6f86d8', .95); DK = [rgb('#7088dc'), rgb('#c3d2ff')]
dkol = lambda P: mixc(np.tile(DK[0], (len(P), 1)), DK[1], sst(-.35, .75, pn(P*3.1))*.8+.2*sst(-1, 1, pn(P*9)))
# ayaklar
TYF = [((a, -b/10), (ra/10, rb/10)) for (a, b), (ra, rb) in [((x/10, y), r) for (x, y), r in AYAKP[2:]]]
def tabanf(P): d = smin(ell(P, (0, .50, .26), (.33, .42, .27)), ell(P, (0, -.24, .19), (.46, .49, .20)), .10); d = smin(d, ell(P, (0, .16, .38), (.33, .55, .36)), .14); d = smin(d, cone(P, (0, .45, .4), (0, .45, 1.0), .33, .36), .15); k = .05; return -smin(-d, P[..., 2], k)
ayk = empty('ayk'); AYT = [sdf('aykt', tabanf, (-.6, -.85, -.1), (.6, 1.0, 1.1), .028, m_ten, ayk)]; PRM = []
for i, ((x, y), (ra, rb)) in enumerate(TYF): e = empty('prme', ayk); e.location = (x, y+.10, .12); PRM.append(e); AYT.append(sphere('prm', 1, m_ten, e, (0, -.10, .03), 40, (ra*1.02, rb*1.05, .155+.02*(i in (0, 4))))); AYT.append(sphere('trn', 1, pbr('trn', '#ffe3dc', .3, Coat_Weight=.5), e, (0, -.10-rb*.80, .10), 24, (ra*.55, .03, .06))); AYT.append(sphere('ppd', 1, m_pad, e, (0, -.10, -.10), 24, (ra*.70, rb*.68, .035)))
for c, r in (((0, -.26, .012), (.33, .30, .035)), ((0, .52, .012), (.22, .27, .035))): AYT.append(sphere('ppd', 1, m_pad, ayk, c, 32, r))
def bacak(e, z0=.80): o_ = sdf('bck', lambda P: np.maximum(cone(P, (0, .45, 1.0), (0, .45, 2.5), .40, .52), -(P[..., 2]-z0)), (-.75, -.25, z0-.2), (.75, 1.2, 3.1), .05, m_byd, e); return [o_, fur(o_, 26000, .26, .0085, dkol, None, (0, 0, -1.), mat=m_fur), fur(o_, 5000, .24, .0085, dkol, lambda P, N_: P[:, 2] < z0+.2, (0, 0, -1.6), mat=m_fur)]
AYT += bacak(ayk)
crp = empty('crp'); m_dck, n, o = newmat('dck'); tc = n('ShaderNodeTexCoord'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3]); h_ = n.math('SUBTRACT', s.outputs[2], n.math('MULTIPLY', s.outputs[1], .85)); st_ = n('ShaderNodeMapRange', i0=n.math('SINE', n.math('MULTIPLY', h_, 21.)), i1=-.10, i2=.10)
mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, st_.outputs[0]); n.set(mx, 6, lin('#e5303f')); n.set(mx, 7, lin('#fff1dc')); uc = n('ShaderNodeMapRange', i0=s.outputs[1], i1=-.56, i2=-.58); m2 = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(m2, 0, uc.outputs[0]); n.set(m2, 6, mx.outputs[2]); n.set(m2, 7, lin('#ffc935'))
tp_ = n('ShaderNodeMapRange', i0=n.math('SUBTRACT', s.outputs[1], n.math('MULTIPLY', s.outputs[2], .8)), i1=.38, i2=.40); m3 = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(m3, 0, tp_.outputs[0]); n.set(m3, 6, m2.outputs[2]); n.set(m3, 7, lin('#ffc935'))
wv = n('ShaderNodeTexWave', dict(wave_type='BANDS', bands_direction='X'), Vector=tc.outputs[3], Scale=16., Distortion=1.2); wv2 = n('ShaderNodeTexWave', dict(wave_type='BANDS', bands_direction='Z'), Vector=tc.outputs[3], Scale=13., Distortion=.8); b = n('ShaderNodeBsdfPrincipled', Roughness=.9, i0=m3.outputs[2]); n.set(b, 'Sheen Weight', .5); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.7, Distance=.02, Height=n.math('MULTIPLY', wv.outputs[0], wv2.outputs[0])).outputs[0]); n.set(o, 0, b.outputs[0])
def corapf(P): d = smin(ell(P, (0, .50, .28), (.36, .45, .30)), ell(P, (0, -.30, .24), (.50, .70, .26)), .12); d = smin(d, ell(P, (0, .14, .42), (.38, .62, .40)), .15); d = smin(d, cone(P, (0, .45, .4), (0, .47, 1.55), .37, .47), .16); q = np.hypot(np.hypot(P[..., 0], P[..., 1]-.47)-.45, P[..., 2]-1.60)-.075; return -smin(-smin(d, q, .05), P[..., 2], .05)
CRP = [sdf('crpg', corapf, (-.7, -1.1, -.1), (.7, 1.15, 2.1), .03, m_dck, crp)]+bacak(crp, 1.55)
# govde
gvd = empty('gvd')
def gvdf(P):
    Q = np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1); d = ell(P, (0, .45, 3.35), (1.45, 1.20, 1.65)); d = smin(d, cone(Q, (.75, .45, 1.6), (.62, .45, 2.6), .50, .62), .35); d = smin(d, cone(Q, (1.30, .45, 4.1), (1.95, .25, 2.4), .46, .40), .25); return smin(d, ell(Q, (2.0, .15, 2.05), (.40, .40, .46)), .15)
GVD = [sdf('gvdg', gvdf, (-2.7, -1.2, .9), (2.7, 1.9, 5.3), .07, m_byd, gvd)]; GVD.append(fur(GVD[0], 60000, .34, .0095, dkol, None, (0, 0, -1.), mat=m_fur))
# bas
bas_ = empty('dbas'); hdf = lambda P: smin(ell(P, (0, 0, 0), (1.22, 1.02, 1.12)), ell(P, (0, .15, -.55), (1.30, .95, .75)), .3); DH = [sdf('dbsg', hdf, (-1.5, -1.3, -1.5), (1.5, 1.3, 1.4), .05, m_byd, bas_)]
yuzf = lambda P: ell(P, (0, -.52, -.10), (.86, .62, .70)); DH.append(sdf('dyz', yuzf, (-1, -1.3, -1), (1, .3, .8), .035, m_yuz, bas_)); dy_ = lambda P: yuzf(P[None] if P.ndim == 1 else P)
DH.append(fur(DH[0], 52000, .30, .0080, dkol, lambda P, N_: yuzf(P) > .015, (0, .5, -.8), mat=m_fur)); DH.append(fur(DH[0], 9000, .50, .0085, dkol, lambda P, N_: (yuzf(P) > .02) & (P[:, 2] > .62) & (np.abs(P[:, 0]) < .55), (0, -.55, .9), mat=m_fur)); DH.append(fur(DH[0], 9000, .42, .0085, dkol, lambda P, N_: (yuzf(P) > .02) & (P[:, 2] < -.55) & (P[:, 1] < 0), (0, -.2, -1.6), mat=m_fur))
DE = {k: (k*.33, -1.055, .10) for k in (-1, 1)}; dgz = {}; dga = {}; dks = {}; dyk = {}
for k, e in DE.items():
    dgz[k] = [sphere('dgz', .155, m_eyeb, bas_, e, 40), sphere('dgh', .050, m_hl, bas_, (e[0]-.045, e[1]-.128, e[2]+.062), 16, (1, .5, 1)), sphere('dgh', .022, m_hl, bas_, (e[0]+.055, e[1]-.130, e[2]-.05), 12, (1, .5, 1))]; dga[k] = tube('dga', [(0, 0, 0)]*9, .024, m_coal, bas_); dks[k] = tube('dks', [(0, 0, 0)]*5, .05, pbr('dks', '#5068b8', .95), bas_); dyk[k] = sphere('dyk', 1, pbr('dyk', '#ff8f98', .9), bas_, (k*.60, -.955, -.20), 28, (.13, .04, .09)); DH += [*dgz[k], dga[k], dks[k], dyk[k]]
    DH.append(sphere('dhr', 1, pbr('dhr', '#f6e3bf', .4, Coat_Weight=.4), bas_, (k*.72, 0, .86), 32, noise=lambda v, k=k: np.c_[k*(.20+.16*(v[:, 2]*.5+.5)**2)+v[:, 0]*.17*(1.05-.9*(v[:, 2]*.5+.5)), v[:, 1]*.17*(1.05-.9*(v[:, 2]*.5+.5)), .05+.42*(v[:, 2]*.5+.5)]))
dbr = sphere('dbr', .15, pbr('dbr', '#f2545f', .45, Coat_Weight=.4), bas_, (0, -1.17, -.10), 36, (1.25, .95, .95)); dag = tube('dag', [(0, 0, 0)]*11, .024, m_coal, bas_); dai = sphere('dai', 1, pbr('dai', '#5a1a26', .8), bas_, (0, -1.06, -.45), 36); DDS = [sphere('dds', 1, pbr('dds', '#fffdf4', .25, Coat_Weight=.5), bas_, (k*.11, -1.10, -.42), 20, noise=lambda v: (v/((np.abs(v)**5).sum(1, keepdims=True)**(1/5)))*np.array([.045, .025, .055])) for k in (-1, 1)]; DH += [dbr, dag, dai, *DDS]
def devbas(loc, sc=10., rot=(0, 0, 0), goz=1., hap=False, mut=0., ag=0., agw=1., kas=0., gx=0., gz=0., yan=0., brn=1., dis=True, sis=0.):
    show(DH, True); bas_.location = loc; bas_.rotation_euler = rot; bas_.scale = (sc,)*3; acik = goz > .2; dbr.scale = (1.25*brn, .95*brn, .95*brn)
    for k in (-1, 1):
        show(dgz[k], acik); dga[k].hide_render = acik; x, y, z = DE[k]; t = np.linspace(-1, 1, 9)
        for q, d in zip(dgz[k], ((0, 0, 0), (-.045, -.128, .062), (.055, -.130, -.05))): q.location = (x+d[0]*1.+.035*gx, y+d[1], z+d[2]*max(.25, goz)+.03*gz); q.scale = (1, .5 if d[0] else 1, max(.15, min(1.15, goz))*(1.08 if not d[0] else 1))
        settube(dga[k], np.c_[x+t*.15, y-.08+.05*t*t, z+(1 if hap else -1)*(.085*(1-t*t)-.04)], .026); t = np.linspace(-1, 1, 5); settube(dks[k], np.c_[x+t*.19, y-.03+.07*t*t, z+.27+.03*(1-t*t)-k*t*.10*kas+.05*max(0, goz-1)*4], [.03, .055, .062, .055, .03]); dyk[k].scale = (.13*yan+.001, .04, .09*yan+.001)
    t = np.linspace(-1, 1, 11); dag.hide_render = ag > .12; settube(dag, np.c_[t*.26*agw, -1.115+.10*t*t, -.42+.13*mut*(t*t-.5)], .025); dai.hide_render = ag <= .12; dai.scale = (.24*agw*(1-.25*max(0, ag-.8)), .10, .24*ag+.001); dai.location = (0, -1.05, -.43-.05*ag); show(DDS, dis); 
    for q, k in zip(DDS, (-1, 1)): q.location = (k*.11, -1.115 if ag <= .12 else -1.10, (-.39+.13*mut*(.18-.5)) if ag <= .12 else -.43-.05*ag-.17*ag)
def ayak(e, V, loc, sc=10., rot=(0, 0, 0)): show(V, True); e.location = loc; e.scale = (sc,)*3; e.rotation_euler = rot
def parmak(f, w=0., k=1.): [setattr(e, 'rotation_euler', (w*.30*sn(f*k+i*1.3), 0, 0)) for i, e in enumerate(PRM)]
def dev(loc, sc=10., yaw=0., sol=(0, 0, 0), sag=(0, 0, 0), **k):    # ayakta, butun
    M = Matrix.Translation(loc) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Scale(sc, 4); show(GVD, True); gvd.location = loc; gvd.rotation_euler = (0, 0, yaw); gvd.scale = (sc,)*3; ayak(ayk, AYT, M @ (Vector((-.78, 0, 0))+Vector(sol)), sc, (0, 0, yaw)); ayak(crp, CRP, M @ (Vector((.78, 0, 0))+Vector(sag)), sc, (0, 0, yaw)); r = k.pop('rot', (0, 0, 0)); devbas(M @ Vector((0, .30, 5.45)), sc, (r[0], r[1], r[2]+yaw), **k)
# avuc
avc = empty('avc'); AVC = [sdf('avcg', lambda P: smin(smin(ell(P, (0, 0, -.20), (.85, .72, .26)), -ell(P, (0, -.05, .16), (.70, .60, .26))*0+9, .01), cone(P, (0, .3, -.35), (0, 1.3, -.9), .36, .34), .2), (-1.1, -1, -1.4), (1.1, 1.8, .4), .04, m_yuz, avc)]
for k in range(4): x = -.60+.40*k; AVC.append(tube('avp', bez([(x*.95, -.55, -.22), (x*1.10, -.95, -.22), (x*1.15, -1.08, -.02), (x*1.10, -1.02, .20)], 14), np.linspace(.19, .165, 14), m_yuz, avc)); AVC.append(sphere('avu', .165, m_yuz, avc, (x*1.10, -1.02, .20), 24))
AVC.append(tube('avb', bez([(.78, .1, -.2), (1.10, .0, -.12), (1.18, -.1, .08), (1.12, -.16, .28)], 14), np.linspace(.21, .17, 14), m_yuz, avc)); AVC.append(sphere('avu', .17, m_yuz, avc, (1.12, -.16, .28), 24)); g_ = sdf('avk', lambda P: cone(P, (0, .75, -.62), (0, 1.9, -1.25), .46, .62), (-.9, .1, -2), (.9, 2.6, 0), .05, m_byd, avc); AVC += [g_, fur(g_, 16000, .24, .0085, dkol, None, (0, -1, .5), mat=m_fur)]
# ay (Son Isik'in ayi) ve bulutlar
m_ayy, n, o = newmat('ayy'); tc = n('ShaderNodeTexCoord'); vo = n('ShaderNodeTexVoronoi', dict(feature='SMOOTH_F1'), Vector=tc.outputs[3], Scale=2.6); nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=5., Detail=5.); q = n.math('ADD', n.math('MULTIPLY', vo.outputs[0], .8), n.math('MULTIPLY', nz.outputs[0], .5)); ayE = n('ShaderNodeEmission', Color=n.ramp(q, [(.25, '#c9a860'), (.42, '#f0d999'), (.62, '#fff6d8')]), Strength=1.); n.set(o, 0, ayE.outputs[0]); AY2 = sphere('ay2', 1, m_ayy, None, seg=72); AY2.visible_diffuse = False
rr_ = np.random.default_rng(5); BUL = [puffs('bul', np.c_[rr_.uniform(-2.2, 2.2, 9), rr_.uniform(-.8, .8, 9), rr_.uniform(-.2, .5, 9)], rr_.uniform(.6, 1.1, 9), .10, m_bl)]
for k in range(9): q = BUL[0].copy(); col.objects.link(q); BUL.append(q)
m_bhr = pbr('bhr', '#c9d2ee', .95, Sheen_Weight=.3); kbk = [sphere('kbk', .5, m_bhr, None, seg=48, noise=lambda v: v*(1+.10*pn(v*4, 4.))[:, None]) for _ in range(26)]
for q in kbk: q.visible_shadow = False
NEW9 = [o for o in col.objects if o not in OLD4 and o.type not in ('EMPTY', 'CAMERA', 'LIGHT')]
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass

# ================================================================ TAKIM
def cevir(P, R, objs):      # rijit donusum
    M = Matrix.Translation(P) @ R.to_4x4() @ Matrix.Translation(-Vector(P))
    for o in objs: Q = M @ o.matrix_basis; o.rotation_mode = 'QUATERNION'; o.location = Q.to_translation(); o.rotation_quaternion = Q.to_quaternion()
def adamk(f, pos, s=1., yaw=0., kk={}, **k):      # kus burunlu adam
    adam(f, pos, s=s, yaw=yaw, burun=False, **k); Q = yer(0., 1.); d = Q.to_quaternion() @ Vector((0, -.055, -.155)); d = Vector((d.x, d.y, -.155*s)); kd = dict(sc=.56*s, scarf=True, tilt=-.12); kd.update(kk); y2 = yaw+k.get('hr', (0, 0, 0))[2]; kuspose(Q.to_translation()+Vector((d.x*s, d.y*s, d.z)), yaw=y2+kd.pop('yaw', 0.), **kd)
YP = [(-1.35, -.75), (-.75, -1.35), (.62, -1.40), (-1.75, .15), (1.75, -.75), (-1.2, .85)]
def takim(f, O, tit=0., goz=0., bak=0., yaw=0., n=6, ana=(1.22, -.55), hop_=0., lid=0., kork=0.):
    for i in range(n): x, y = YP[i]; z, sq = hop(f+i*3, 0, 10, .26) if hop_ else (0, 0); yavru(i, (O.x+x+tit*sn(f*2.7+i*2), O.y+y, O.z+.02+z*hop_), yaw=yaw+.25*sn(i*2.3), sc=.56, baseg=bak, kork=kork, sq=sq*hop_, lid=max(lid, max(0, 1-abs((f+i*17) % 60-30)/2)))
    z, sq = hop(f, 0, 12, .22) if hop_ else (0, 0); tavsan((O.x+ana[0]+tit*sn(f*2.5), O.y+ana[1], O.z+.02+z*hop_), yaw=yaw-.1, sc=1., baseg=bak, kork=kork, lid=lid, sq=sq*hop_)
def ayii(f, P, yaw=0., iglolu=True, sc=(1, 1, 1), roll=0., pitch=0., pb={}, **k):
    W_ = Matrix.Translation(P) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Rotation(roll, 4, 'Y') @ Matrix.Rotation(pitch, 4, 'X'); ayipoz(P, yaw=yaw, roll=roll, pitch=pitch, sc=sc, **k)
    if iglolu: kazak(W_ @ Vector((0, 0, KZ*sc[2])), W_.to_euler(), .9); IGL.scale = (1.08*sc[0], 1.08*sc[1], 1.08*sc[2]); pencere(f, W_, yaw, **{**dict(lid=0, beak=lambda i: .8*(sn(f*.9+i) > 0)), **pb})
    return W_
def toz(f, f0, P, n=20, dur=16, sp=6., sc=4., up=3.):
    for i, q in enumerate(kbk[:n]): u = (f-f0-i*.15)/dur; q.hide_render = not 0 < u < 1; u = min(1, max(0, u)); a = i*2.4; q.location = Vector(P)+Vector((sp*cs(a)*(.4+1.2*u), sp*.6*sn(a)*(.4+1.2*u), up*u*(.5+.5*abs(sn(i*3.))))); s_ = sc*(.4+.9*u)*min(1, u*6)*min(1, (1-u)*2.5); q.scale = (s_+.001, s_+.001, s_*.8+.001)
bnd4 = band('bnd4', np.c_[np.cos(RNG_), np.sin(RNG_), 0*RNG_], .34); [bnd4.data.materials.append(m) for m in scb.data.materials] if not len(bnd4.data.materials) else None; NEW9.append(bnd4)

CUT9 = (62, 112, 176, 236, 292, 392, 440, 512, 584); END4 = 672
def pose(f):
    KARG.clear(); poz4(f)
    if KARG: karyap(*KARG['a'][0], **KARG['a'][1])
def poz4(f):
    sh = sum(f > c for c in CUT9)+1; k_ = lambda *k: float(K(f, *k)); bl = lambda c, w=3.: max(0, 1-abs(f-c)/w); fl = lambda p, w=3.: ex(-max(0, f-p)/w)*(f >= p)
    show(NEW6+NEW7+NEW8+NEW9+hrt, False); GR.hide_render = True; GR3.hide_render = True; gc = sh in (8, 9, 10); GR4.hide_render = gc or sh < 6; GR5.hide_render = sh > 5; show(PINE, not gc); show([PINE[k] for k in set(IZP4+(DVP if sh >= 3 else [])+(YAK if sh == 6 else []))], False); NGT.hide_render = not gc; DWN.hide_render = gc; aym.hide_render = True; m_gece.node_tree.nodes['T'].outputs[0].default_value = f*.012+20.; pl.shadow_soft_size = .35; m_bf2.node_tree.nodes['F'].outputs[0].default_value = 0.; sm_.scale = (1,)*3; bhE.inputs[1].default_value = .95; kasla(1. if sh != 7 else .6); sgk.outputs[0].default_value = 1. if 3 <= sh <= 5 else .45 if sh < 3 else 0.; parmak(f)
    def gun(lr, e=1., kf_=1., sd=(6, -7, 6.2), be=.38): env(2.1*e, (1, .78, .58), sd, .05, '#b9b4ea', be, 300*kf_, (.92, .86, 1), 300*kf_, (1, .72, .55), lr)
    def gece(lr, fire=0., fp=(0, 0, .85), kfe=150, amb=.24, se=1.0): env(se, (.70, .80, 1), (-5, -7, 7), .06, '#4c6cc4', amb, kfe, (.62, .74, 1), 330, (.45, .95, .95), lr, p=fire, pc=(1, .55, .22), pp=fp)
    O = Vector((X0, 0, Z3)); tit = .02
    if sh == 1:       # ayak iner... iner... ve tam ustlerinde durur
        L = 50; h = 3.02 if f >= L else 3.02+15.*(1-(f-1)/(L-1))**1.55; h += .10*fl(L, 4)*sn((f-L)*.9); bas = k_((44, 0), (50, 1)); gun(O, 1.-.35*k_((1, 0), (45, 1)), 1.-.45*k_((1, 0), (45, 1)), be=.42); ayak(ayk, AYT, (X0+.1, .6, Z3+h)); parmak(f, .5*(f < 44), .5)
        adamk(f, O+Vector((-.25, .1, 0)), yaw=.03, sq=-.16*0-.10*bas, hr=(-.62*(1-bas)-.05, .03*sn(f*2.6)*bas, .0), gz=.9, gx=0, mc=-1.3, mo=1.*(1-.3*bas), brow=1.8, bh=1.2, L=(-.95, -.45, 1.9+.10*sn(f*2.1)), R=(1.0, -.35, 2.1-.10*sn(f*2.3)), kk=dict(tilt=-.45, beak=.9*(sn(f*.8) > 0), flap=.5*abs(sn(f*1.3))), lid=1.*(f > 49)*(f < 58), hap=False)
        takim(f, O, tit, bak=-.65*(1-bas), kork=.9); ayii(f, O+Vector((1.55, 2.6, -.03)), yaw=-.15, goz=1.25*(1-bas)+.05, mut=-1.1, kas=2.2, ag=.8*(1-.5*bas), sc=(1, 1, 1-.29*bas), pitch=-.22*(1-bas)); kar(f, O+Vector((0, -3, 1.5)), .012, .034, box=(9, 8, 7), frac=.6)
        if f >= L-2: toz(f, L-2, O+Vector((0, 1, .1)), 16, 14, 3.9, .62, .5)
        u = k_((1, 0), (48, 1)); sk = .10*fl(L, 4); camera((X0-.3+.2*u+sk*sn(f*2.7), -8.6+.4*u, Z3+.75+sk*cs(f*3.1)), (X0+.05, .4, Z3+3.6-1.45*u), 54-6*u, 8.2, 5.)
    elif sh == 2:     # yavru gidiklar
        yk = k_((78, 0), (84, 1)); gd = 1.*(84 <= f < 101); kal = max(0, f-98); h = 3.02+.16*gd*sn(f*1.9)+(.030*kal*kal if kal else 0); gun(O, .72+.28*min(1, kal/8), .6+.4*min(1, kal/8), be=.44); ayak(ayk, AYT, (X0+.1+.05*gd*sn(f*2.3), .6, Z3+h), rot=(-.03*kal*.4, 0, 0)); parmak(f, 1.4*gd+.15, 1.1); sgk.outputs[0].default_value = .45
        up = Vector((X0-.42, -.10, Z3)); adamk(f, O+Vector((-.25, .1, 0)), yaw=.10, sq=-.10*(1-min(1, kal/6)), hr=(-.05-.35*min(1, kal/8), .02*sn(f*2.6), .10), gz=.6, gx=.3*k_((70, 0), (76, 1)), mc=k_((63, -1.2), (90, -1.0), (104, .6)), mo=.6*(f < 72)+.8*bl(100, 5), brow=1.6, bh=1., lid=max(bl(66, 2), bl(75, 2), bl(92, 2)), L=(-.95, -.45, 1.0), R=(1.0, -.35, 1.2), kk=dict(beak=.8*(sn(f*.9) > 0)*(f < 75), lid=bl(82, 2)))
        z, sq = hop(f, 63, 7, .30) if f < 77 else (0, 0); w = k_((63, 0), (77, 1)); g_ = sst(77, 83, f); p0 = Vector((X0+2.3-1.05*w, -1.25, Z3+.02+z)); p1 = Vector((X0+1.08, -.52, Z3+1.72)); p = p0 if f < 77 else p0.lerp(p1, g_)+Vector((0, 0, .7*4*g_*(1-g_)*.4)); yavru(6, p+Vector((0, 0, .05*gd*sn(f*2.2))), yaw=-.5+.25*yk, sc=.66, baseg=-.75*yk, kork=.15, sq=sq+.05*gd*sn(f*2.2), lid=.9*gd*(sn(f*.5) > -.3), pati=(.07, -.20, .52+.10*sn(f*2.4)) if yk > .5 else None)
        yavru(5, (X0+1.12+.03*sn(f*.4), -.50, Z3+1.00-.10*yk*.5), yaw=-.35, sc=.85, baseg=-.3*yk, lid=max(bl(70, 2), bl(94, 2)), sq=-.05*yk); yavru(7, (X0+1.10, -.50, Z3+.02), yaw=-.2, sc=1.1, baseg=-.4*yk, lid=bl(88, 2), sq=-.10*yk); takim(f, O+Vector((0, .2, 0)), tit*(1-gd), bak=-.35, kork=.8*(1-gd), n=1, ana=(2.3, 1.4))
        kar(f, O+Vector((0, -2, 1.5)), .012, .034, box=(8, 6, 6), frac=.4); u = k_((63, 0), (112, 1)); sk = .05*gd; camera((X0+.45-.1*u+sk*sn(f*2.7), -7.0-.4*u, Z3+1.6+.1*u+sk*cs(f*3.1)), (X0+.32, .2, Z3+1.65+.35*u*(f > 98)), 42, 5.3, 3.5)
    elif sh == 3:     # dev: tek corapli
        c_ = sst(120, 164, f); gun(O, 1., 1.-c_, be=.40); D_ = Vector((X0+1.0, 23., .2)); ks = .06*sn(f*.12); dev(D_, 10., 0., sol=(0, -.05, .18*k_((113, 1), (124, 0))), goz=1.05*(1-.85*max(bl(150, 2.5), bl(171, 2.5)))+.0, mut=-.8, kas=1.2, rot=(.42*k_((140, .4), (165, 1)), .05*sn(f*.1), 0), gz=-.8, sis=0); parmak(f, .4, .35)
        adamk(f, O+Vector((-.25, .1, 0)), yaw=pi-.2, hr=(-.3, 0, 0), mc=-1, L=(-.95, -.35, 1.3), R=(1.0, -.35, 1.5), kk=dict(tilt=-.5)); takim(f, O, tit, bak=-.6, yaw=pi, kork=.6); ayii(f, O+Vector((2.0, 1.9, -.03)), yaw=pi-.3, pitch=-.15)
        if f < 134: toz(f, 122, D_+Vector((-8, -3, 0)), 20, 18, 9, 5, 3)
        sk = .25*fl(124, 5)*(1-c_*.5); P0 = Vector((X0+.6, -10.5, Z3+2.2)); P1 = Vector((X0+9, -72, 13)); T0 = Vector((X0+.3, 2, Z3+2.2)); T1 = Vector((X0+1.2, 20, 31)); C_ = P0.lerp(P1, c_)+Vector((sk*sn(f*2.8), 0, sk*cs(f*3.3))); T_ = T0.lerp(T1, sst(116, 160, f)); kar(f, C_.lerp(T_, .12 if c_ > .3 else .6), .012, .034, box=(9, 9, 8), frac=.5); camera(C_, T_, 46, max(8, (C_-T_).length), 7.)
    elif sh == 4:     # kocaman yuz egilir
        inis = back((f-180)/22) if f > 180 else 0.; gun(O, 1., .6, sd=(5, -8, 6.2), be=.42); H_ = Vector((X0+.2, 17.5, 26-18.2*inis+.18*sn(f*.12))); uz = k_((206, 0), (214, 1)); nef = 1.*(214 < f < 226); devbas(H_, 5.6, rot=(.16, .04*sn(f*.09), .02*sn(f*.07)), goz=(1.1-.10*uz)*(1-.9*max(bl(203, 2.5), bl(228, 2.5))), mut=-.5-.7*uz, kas=1.+1.*uz, gz=-.9, ag=.45*k_((212, 0), (216, 1), (222, 1), (227, 0)), agw=.55)
        rz = .22*nef*sn(f*1.7); adamk(f, O+Vector((-.55, -.5, 0)), yaw=pi+.35, hr=(-.25, .02*sn(f*2.4), 0), lean=(.10*nef*sn(f*1.3), -.12*nef), mc=-1.2, L=(-.95, -.35, 1.2+.05*sn(f*2)), R=(1.0, -.35, 1.6+.05*sn(f*2.2)), kk=dict(tilt=-.4, flap=.4*nef*abs(sn(f*1.5)))); takim(f, O+Vector((-.15, -.5, 0)), tit*(1-uz*.7), bak=-.6, yaw=pi, kork=.8-.5*uz+.6*nef, ana=(1.05, -.55)); ayii(f, O+Vector((3.1, 2.4, -.03)), yaw=pi-.5, pitch=-.15)
        if nef: [setattr(q, 'hide_render', not 0 < ((f-214-i*.5)/10) < 1) or setattr(q, 'location', Vector((X0+.2, 11.4, H_.z-2.8)).lerp(Vector((X0+(i % 5-2)*1.1, -6, Z3+1.2+(i % 3)*.8)), min(1, max(0, (f-214-i*.5)/10)))) or setattr(q, 'scale', (.05+1.1*sn(pi*min(1, max(0, (f-214-i*.5)/10))),)*3) for i, q in enumerate(kbk[:16])]
        sk = .12*fl(200, 5); u = k_((177, 0), (236, 1)); kar(f, O+Vector((0, -2, 2.5)), .012, .034, box=(9, 8, 8), frac=.6); camera((X0-.2+.3*u+sk*sn(f*2.7), -10.2+.7*u, Z3+1.55+sk*cs(f*3.)), (X0+.1, 3, Z3+k_((177, 4.4), (200, 4.0))), 48, 13., 5.)
    elif sh == 5:     # usuyen parmaklar; herkes anlar; fikir
        gun(O, 1., .5, sd=(5, -8, 6.2), be=.42); us = 1.; ayak(ayk, AYT, (X0-3.6+.10*sn(f*2.6), 23, .0), 7.); ayak(crp, CRP, (X0+5.0, 23.6, .0), 7.); parmak(f, 1.1*(sn(f*.25) > -.5), 2.4); fk = k_((264, 0), (270, 1)); don = k_((262, 0), (268, 1))
        adamk(f, O+Vector((-.60, -1.2, 0)), yaw=(pi+.25)*(1-don)+.10*don, sq=.09*fl(271, 4)*cs(f*.9), hr=(-.10*(1-don), 0, 0), gz=.3*don, mc=-1+2.5*fk, mo=.7*bl(272, 4), brow=1.4*(1-fk), bh=.6+.8*fk, hap=True, lid=max(bl(265, 2), bl(284, 2)), L=(-.95, -.35, 1.0), R=(1.0, -.35, 1.3+1.0*fk), kk=dict(beak=.8*(f > 272)*(sn(f*.9) > 0), flap=.7*fk*abs(sn(f*1.2))*(f < 284), lid=bl(280, 2)))
        for i in range(4): b_ = k_((268+i*2, 0), (273+i*2, 1)); x, y = [(-1.75, -2.0), (.72, -2.3), (1.45, -1.2), (.55, -.2)][i]; z, sq = hop(f+i*3, 273, 8, .2) if f > 276 else (0, 0); yavru(i, (X0+x, y, Z3+.02+z), yaw=(pi-.2)*(1-b_)+(.3 if x < 0 else -.4)*b_, sc=.60, baseg=-.35*(1-b_), sq=sq, lid=bl(277+i*3, 2))
        kar(f, O+Vector((0, -2, 2.5)), .012, .034, box=(9, 8, 8), frac=.6); u = k_((237, 0), (292, 1)); fo = k_((258, 0), (266, 1)); camera((X0-.15+.2*u, -10.6+.5*u, Z3+1.35), (X0+.1, 3, Z3+3.0-.2*u), 44, 30-20.8*fo, 4.)
    elif sh == 6:     # her parmaga bir baslik
        gun((X0, 9., 0), 1., .55, sd=(4, -9, 6.4), be=.42); FO = Vector((X0, 18., 0)); ayak(ayk, AYT, FO); ayak(crp, CRP, FO+Vector((16, .5, 0))); ZT = [308, 326, 343, 358, 373]; xx = [q[0][0]*10 for q in TYF][::-1]; yy = [q[0][1]*10 for q in TYF][::-1]; H = [k_((h, 0), (h+6, 1)) for h in ZT]; is_ = sum(H)/5; sgk.outputs[0].default_value = 1-.95*is_
        for i, e in enumerate(PRM): j = 4-i; e.rotation_euler = (.12*sn(f*2.4+i)*(1-H[j])+.28*fl(ZT[j]+4, 5)*sn((f-ZT[j])*.9), 0, 0)
        q = lambda j: back((f-ZT[j])/7) if f >= ZT[j] else 0.; dus = lambda j, h=5.: h*(1-min(1, max(0, (f-ZT[j]+7)/8)))**1.6; var = lambda j: f >= ZT[j]-7; sqz = lambda j: .16*fl(ZT[j]+1, 3)*cs((f-ZT[j])*.9); T_ = lambda j, z: Vector((FO.x+xx[j], FO.y+yy[j]-.35, z))
        if var(0): iglo(T_(0, 1.72+dus(0))+Vector((0, .22, 0)), .80, isik=1.35, ark=False, ic=False, sec=None); show([w[0] for w in DOR], True); IGL.scale = (.80*(1+sqz(0)),)*2+(.80*(1-sqz(0)),)
        if var(2): bnd4.hide_render = False; r_ = 1.20+.5*dus(2, 1.6); c = T_(2, 1.5); setband(bnd4, np.c_[c.x+r_*np.cos(RNG_), c.y+.25+r_*1.12*np.sin(RNG_), c.z+.12*np.sin(RNG_*2+1)], .55)
        for i in range(5):
            if var(3): x, y, z = [(-.50, -1.22, 1.45), (.50, -1.22, 1.45), (0, -1.45, .40), (-.40, .25, 2.95), (.40, .25, 2.95)][i]; yavru(i, T_(3, z+dus(3, 4+.6*i))+Vector((x, y, 0)), yaw=.25*sn(i*2), sc=.95, lid=1.*(f > ZT[3]+8+i), sq=.05*sn(f*.3+i)+sqz(3), pati=(.14, -.10, .30))
        if var(4): z = dus(4, 6.); ayii(f, T_(4, 0)+Vector((.55, -1.55, z)), yaw=.45, iglolu=False, goz=1.*(f < ZT[4]+4), mut=1.4, kas=1.4, sc=(.92*(1+sqz(4)), .92*(1+sqz(4)), .92*(1-sqz(4))), roll=.05*sn(f*.2))
        px = float(K(f, (293, xx[0]-.2), (314, xx[0]+.1), (328, xx[1]), (344, xx[2]), (359, xx[3]), (374, xx[4]-.6), (380, xx[4]-.6), (391, 0.))); gen = k_((378, 0), (390, 1)); az = Vector((FO.x+px-.1, 4.6, .06)); fz = float(gh4(az.x, az.y)); z, sq = hop(f, 0, 7, .22)
        adamk(f, Vector((az.x-(1.25 if px < 1 else 1.55), 5.6, float(gh4(az.x-1.4, 5.6))+z*(gen < .5))), s=.9, yaw=.25, sq=sq*(gen < .5), hr=(-.25, .05*sn(f*.3), .5*sn(f*.12)), gz=.5, mc=1.4, brow=0, bh=1., hap=True, lid=max(*(bl(h+2, 2.5) for h in ZT), 0), L=(-.95, -.35, 1.3+.4*sn(f*.45)), R=(1.0, -.35, 1.9-.4*sn(f*.45)), kk=dict(beak=.8*(sn(f*.7) > 0), tilt=-.3))
        if var(1): show(SHT, True); sht.rotation_mode = 'QUATERNION'; sht.location = T_(1, 2.72+dus(1))+Vector((-.05, .35, 0)); sht.rotation_quaternion = Matrix.Rotation(-.10, 3, 'Y').to_quaternion(); sht.scale = (2.15*(1+sqz(1)), 2.15*(1+sqz(1)), 2.15*(1-sqz(1)))
        sk = .06*sum(fl(h, 3) for h in ZT); kar(f, (FO.x+px, 3, 2.2), .012, .034, box=(9, 8, 7), frac=.5); camera((FO.x+px+.1+sk*sn(f*2.8), -3.4-9.*gen, 2.1+2.2*gen+sk*cs(f*3.2)), (FO.x+px, 9, 2.05+1.6*gen), 42+4*gen, 12.4+9*gen, 5.)
    elif sh == 7:     # ohh, sicacik
        gun(O, 1., .6, sd=(5, -8, 6.2), be=.42); sv = k_((404, 0), (412, 1)); devbas((X0, 0, 8.+.10*sn(f*.15)), 5.2, rot=(.10-.06*sv, .07*sn(f*.16)*sv, .03*sn(f*.1)), goz=k_((393, 1.1), (398, 1.15), (403, .1)), hap=True, mut=-1+2.3*sv, kas=1.2*(1-sv), yan=sv, gz=-.8, ag=.34*bl(400, 5)); hearts(f, 408, (X0, -7.2, 9.0), 7, 4, 2.9, 4.2, 3.0); kar(f, (X0, -10, 8), .012, .034, box=(9, 9, 8), frac=.7); u = k_((393, 0), (440, 1)); camera((X0+.8-.6*u, -19.5+1.2*u, 8.2), (X0, 0, 7.9), 40, 13.6, 4.)
    elif sh in (8, 9): # avucunda, bulutlarin ustunde
        A_ = Vector((X0+.4, 0, 60.)); gece(A_, 60, A_+Vector((-1.5, -5, 3.5)), kfe=210, se=1.15, amb=.30)
        for i, q in enumerate(BUL): q.hide_render = False; q.location = (X0+(-14, 12, -4, 7, -11, 17, 1, -20, 22, 9)[i], (9, 12, 24, 30, 34, 36, 42, 26, 24, 5)[i], 55.2-(i % 3)*1.4+.12*sn(f*.04+i)); s_ = (1.9, 1.7, 2.4, 2.2, 2.6, 2.4, 3., 2.6, 2.4, 1.4)[i]; q.scale = (s_*1.3, s_, s_*.9); q.rotation_euler = (0, 0, i*1.1)
        if sh == 8:
            u = k_((441, 0), (512, 1)); yk = 3.2*(1-k_((441, 0), (466, 1)))**2; P = A_+Vector((0, 0, -yk+.08*sn(f*.1))); show(AVC, True); avc.location = P; avc.scale = (5.0,)*3; avc.rotation_euler = (0, 0, pi); g_ = P+Vector((0, 0, .30)); devbas(A_+Vector((-3.6, 17., 4.2+.15*sn(f*.1))), 5.6, rot=(.05, .06*sn(f*.1), .22), goz=.1 if f < 486 else 1.*(1-.9*bl(500, 2.5)), hap=True, mut=1.3, yan=1., gx=.6*k_((486, 0), (492, 1)), gz=.0)
            adamk(f, g_+Vector((-.9, -1.1, 0)), yaw=.15, sq=.03*sn(f*.3), hr=(-.10, .06*sn(f*.12), .25), gz=.6, mc=1.4, brow=0, bh=.9, hap=True, lid=max(bl(455, 2), bl(490, 2)), L=(-.95, -.35, 1.4+.2*sn(f*.3)), R=(1.0, -.35, 2.1+.15*sn(f*.4)), kk=dict(lid=bl(470, 2), beak=.7*(sn(f*.6) > .3)))
            for i, (x, y) in enumerate(((.25, -2.0), (.95, -2.1), (-1.95, -1.5), (1.75, -1.6), (-.4, .3))): yavru(i, g_+Vector((x, y, .03*abs(sn(f*.3+i)))), yaw=.3*sn(i*2+f*.05), sc=.60, baseg=-.35, lid=max(0, 1-abs((f+i*13) % 50-25)/2))
            tavsan(g_+Vector((.62, -.55, 0)), yaw=-.15, sc=1.05, baseg=-.2, lid=bl(476, 2)); ayii(f, g_+Vector((2.15, 1.0, -.1)), yaw=-.25, iglolu=False, goz=1.-.9*bl(480, 2), mut=1.3, kas=1.4, sc=(.82,)*3)
            kar(f, A_+Vector((0, -4, 3)), .012, .022, box=(12, 10, 10), frac=.7); camera((A_.x-.5+.5*u, -14.5+.9*u, A_.z+3.4), (A_.x-.35, 3, A_.z+3.0), 46, 13.2, 5.)
        else:
            hk = 571; al = k_((524, 0), (534, .45), (538, .38), (546, .75), (550, .66), (564, 1)); at_ = f >= hk; t_ = f-hk; ti = k_((516, 0), (522, 1), (569, 1), (571, 0)); w = max(0, 1-t_/14) if at_ else 0; vur = back(t_/4) if at_ else 0.; H_ = A_+Vector((0, 6-1.8*vur+.9*al*(not at_), 4.+.5*al*(not at_)))
            devbas(H_, 5.2, rot=(-.30*al*(not at_)+.34*vur*(1-min(1, max(0, t_-6)/10)*.6), .02*sn(f*1.7)*ti, 0), goz=k_((513, 1.), (522, 1.1), (534, .55), (546, .4), (560, .1)) if not at_ else .1, hap=at_, mut=.9*(1-ti), kas=1.5*al, ag=max(.0, .62*al)*(not at_)+(1.1-.6*min(1, t_/10))*at_, agw=.8-.35*at_, yan=1., brn=1+.12*ti*sn(f*1.5)+.22*al*(not at_), gz=-.9*(1-al), gx=0)
            ks = TOP[0]; u = min(1, max(0, (f-513)/9)); ks.hide_render = f > 570; nz = H_+(bas_.matrix_basis.to_quaternion() @ Vector((.02, -1.32, -.02)))*5.2; ks.location = Vector((nz.x+.9*(1-u), nz.y-.2, nz.z+4.5*(1-u)+.10)); ks.scale = (.20,)*3
            if at_: [setattr(q, 'hide_render', not 0 < ((t_-i*.25)/13) < 1) or setattr(q, 'location', (H_+Vector((0, -6.2, -2.7))).lerp(Vector((A_.x+4.2*sn(i*2.4)*(1+(i % 3)*.4), -11.5, A_.z+3.4+4.4*cs(i*2.4)*(1+(i % 2)*.6))), min(1, max(0, (t_-i*.25)/13)))) or setattr(q, 'scale', (.5+1.5*min(1, max(0, (t_-i*.25)/13)),)*3) for i, q in enumerate(kbk)]
            sk = .22*fl(hk, 5)+.012*al*(not at_); kar(f, A_+Vector((0, -5, 3)), .012, .022, box=(12, 10, 10), frac=.5); u = k_((513, 0), (568, 1)); camera((A_.x+.6-.5*u+sk*sn(f*2.8), -14.8+1.6*u, A_.z+4.3+sk*cs(f*3.2)), (A_.x, 6, A_.z+3.9), 42, 14.6, 5.)
    else:             # hapsuu! ... ay'a dogru
        C_ = Vector((X0, 0, 60.)); MN = C_+Vector((3.5, 88., 26.)); gece(C_+Vector((0, 8, 0)), 0, kfe=200, se=1.3, amb=.36); vr = 634; sn2 = f >= 650; g_ = 1. if f < 645 else (.25+.75*(sn(f*2.9) > .0)) if not sn2 else 0.; ayE.inputs[1].default_value = 1.05*g_+.004; AY2.hide_render = False; AY2.location = MN+Vector((0, 0, .5*fl(vr, 4)*sn((f-vr)*1.1))); AY2.scale = (13.5,)*3; AY2.rotation_euler = (.3, .2, 1.1)
        t_ = (f-585)/(vr-585); pt = lambda d, x, z: (lambda u: (C_+Vector((x*(1-u)*(1.+.3*sn(u*4)), 3.6, z*(1-u)-3.4*(1-min(1, u*5))))).lerp(MN+Vector((x*.4, -13., z*.4-1.)), u**1.9))(min(1, max(0, t_*1.08-d)))
        go = f < vr+1; e_ = lambda P: P
        if go:
            P = pt(.0, -.9, .6); s_ = 1.; adamk(f, P, s=.80, yaw=0, hr=(0, 0, 0), gz=0, mc=-1.2, mo=1., brow=1.7, bh=1.2, L=(-1.05, -.35, 2.0+.3*sn(f*1.1)), R=(1.1, -.35, 2.0-.3*sn(f*1.1)), kk=dict(flap=abs(sn(f*1.6)), beak=.9)); cevir(P+Vector((0, 0, 1.0)), (Matrix.Rotation(.13*(f-585), 3, 'Y') @ Matrix.Rotation(.05*(f-585), 3, 'Z')), [sm_, sht, kus])
            for i, (d, x, z) in enumerate(((.05, .9, 1.9), (.10, -1.6, -.9), (.02, 1.7, -.2), (.13, .1, 2.6), (.08, -1.9, 2.0))): yavru(i, pt(d, x, z), yaw=.17*(f-585)+i, roll=.15*(f-585)*(-1)**i+i, sc=.60, kork=1.1, pati=(.16, -.14, .32))
            tavsan(pt(.07, 1.0, -1.5), yaw=-.12*(f-585), sc=1., kork=1., pitch=.12*(f-585)); ayii(f, pt(.12, .5, .0), yaw=.06*(f-585), roll=-.09*(f-585), iglolu=False, goz=1.3, mut=-1.2, kas=2.2, ag=1., sc=(.62,)*3)
        toz(f, vr, MN+Vector((0, -13.5, -1.)), 14, 16, 1.7, 1.6, 1.5)
        for i, q in enumerate(BUL[:6]): q.hide_render = False; q.location = C_+Vector(((-13, 14, -5, 9, 20, -22)[i], (26, 32, 40, 48, 40, 44)[i], -16.5-(f-585)*.06*(i % 3+1))); q.scale = (2.6, 2., 1.7); q.rotation_euler = (0, 0, i*1.3)
        kar(f, C_+Vector((0, 7, 2)), .012, -.10*(1-min(1, t_))-.01, box=(9, 9, 10), frac=.5); u = k_((585, 0), (640, 1)); camera(C_+Vector((0, -4.6, -.6)), C_+Vector((3.5*.6*u, 30, 7.+1.7*u)), 44-6*u, 9+60*u, 6., .10*sn((f-585)*.09)*(1-u))
if __name__ == '__main__': cam.clip_end = 700; calistir(pose)
