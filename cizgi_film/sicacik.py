"""SICACIK - 28 saniyelik 3B cizgi film. Kullanim: python3 sicacik.py CIKTI KARELER [genislik] [ornek]"""
import corap
globals().update({k: v for k, v in vars(corap).items() if not k.startswith('__')})
show([o for o in col.objects if o.type not in ('EMPTY', 'CAMERA', 'LIGHT')], False); OLD = set(col.objects)
rng = np.random.default_rng(33); sahne.rng = rng

# ================================================================ DUNYA
def gh(x, y): x, y = np.asarray(x, float), np.asarray(y, float); flat = np.exp(-((x/5.)**2+(y/5.)**2)**2)+np.exp(-(((x+26)/4.)**2+(y/4.)**2)**2); h = .55*np.sin(x*.23+1)*np.cos(y*.21)+.22*np.sin(x*.61+y*.43)+.05*np.sin(x*1.9)*np.cos(y*1.7); return h*(1-np.clip(flat, 0, 1))+.020*np.sin(x*2.7+y)*np.cos(y*3.1)+2.6*sst(11, 26, y)
m_snow, n, o = newmat('snow'); g = n('ShaderNodeNewGeometry'); n1 = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=38., Detail=4.); n2 = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=3.2, Detail=3.); h = n.math('ADD', n.math('MULTIPLY', n1.outputs[0], .22), n2.outputs[0])
b = n('ShaderNodeBsdfPrincipled', Roughness=.75); n.set(b, 'Base Color', lin('#eaf2ff')); n.set(b, 'Sheen Weight', .25); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.40, Distance=.07, Height=h).outputs[0]); n.set(o, 0, b.outputs[0])
gx_, gy_ = np.meshgrid(np.linspace(-46, 22, 400), np.linspace(-20, 48, 300), indexing='ij'); GR = mesh('zemk', np.stack([gx_, gy_, gh(gx_, gy_)], -1).reshape(-1, 3), [(i*300+j, (i+1)*300+j, (i+1)*300+j+1, i*300+j+1) for i in range(399) for j in range(299)], m_snow)
# gokyuzu: gece (yildiz + kuzey isigi), safak
m_gece, n, o = newmat('gece'); g = n('ShaderNodeNewGeometry'); nv = n('ShaderNodeVectorMath', dict(operation='NORMALIZE'), i0=g.outputs[0]); s = n('ShaderNodeSeparateXYZ', i0=nv.outputs[0]); base = n.ramp(s.outputs[2], [(0, '#2b4a86'), (.18, '#182c66'), (.6, '#0a1236')])
vo = n('ShaderNodeTexVoronoi', Vector=nv.outputs[0], Scale=34.); st = n('ShaderNodeMapRange', i0=vo.outputs[0], i1=.075, i2=.03); sb = n('ShaderNodeSeparateXYZ', i0=vo.outputs[1])
tv = n('ShaderNodeValue'); tv.name = 'T'; wn = n('ShaderNodeTexNoise', Vector=nv.outputs[0], Scale=2.2, Detail=3.); wx = n.math('ADD', n.math('MULTIPLY', s.outputs[0], 3.), n.math('ADD', n.math('MULTIPLY', wn.outputs[0], 2.4), tv.outputs[0]))
bc = n.math('ADD', .30, n.math('MULTIPLY', n.math('SINE', wx), .09)); dz = n.math('SUBTRACT', s.outputs[2], bc); up = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=dz, i1=.34, i2=.0); lo = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=dz, i1=-.035, i2=.015)
ray = n.math('ADD', .62, n.math('MULTIPLY', n.math('SINE', n.math('MULTIPLY', wx, 17.)), .30)); au = n.math('MULTIPLY', n.math('MULTIPLY', up.outputs[0], lo.outputs[0]), ray); ac = n.ramp(n('ShaderNodeMapRange', i0=dz, i1=0., i2=.30).outputs[0], [(0, '#38ffb0'), (.45, '#2fb8e8'), (1, '#8a4dff')])
e1 = n('ShaderNodeEmission', Color=base, Strength=.75); e2 = n('ShaderNodeEmission', Color=ac, Strength=n.math('MULTIPLY', au, .85)); e3 = n('ShaderNodeEmission', Strength=n.math('MULTIPLY', n.math('MULTIPLY', st.outputs[0], sb.outputs[0]), 2.2)); n.set(o, 0, n('ShaderNodeAddShader', i0=n('ShaderNodeAddShader', i0=e1.outputs[0], i1=e2.outputs[0]).outputs[0], i1=e3.outputs[0]).outputs[0])
def dome2(name, mat): o = sphere(name, 140, mat, None, (-10, 0, 0), 96); o.visible_diffuse = False; o.visible_shadow = False; return o
NGT = dome2('ngt', m_gece); DWN = dome2('dwn', skymat('dawnm', [(0, '#ffd9a0'), (.14, '#ffb3a0'), (.38, '#b9a6e0'), (1, '#6f9fe6')], -4, 90, '#ffe9dc', .03, .80, .55, .70))
aym = sphere('aym', 5., glow('aym', '#fff2cf', 1.5), None, (-44, 100, 58), 64); aym.visible_diffuse = False
# camlar
m_pine, n, o = newmat('pine'); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[1]); nz = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=3.5, Detail=3.); f_ = n('ShaderNodeMapRange', i0=n.math('ADD', s.outputs[2], n.math('MULTIPLY', nz.outputs[0], .5)), i1=.66, i2=.78); mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, f_.outputs[0]); n.set(mx, 6, lin('#1f5a4c')); n.set(mx, 7, lin('#eef5ff')); n.set(o, 0, n('ShaderNodeBsdfPrincipled', Roughness=.85, i0=mx.outputs[2]).outputs[0])
def pinef(P):
    r = np.hypot(P[..., 0], P[..., 1]); a = np.arctan2(P[..., 1], P[..., 0]); d = np.maximum(r-.16, np.abs(P[..., 2]-.4)-.5)
    for k in range(5): z0 = .55+.72*k; R = 1.25-.21*k; u = (P[..., 2]-z0)/1.15; rr = R*np.clip(1-u, 0, 1)**.85*(1+.07*np.sin(a*9+k*2)); d = smin(d, np.maximum((r-rr)*.75, np.abs(P[..., 2]-z0-.57)-.57), .07)
    return d
p0 = sdf('pine', pinef, (-1.6, -1.6, -.3), (1.6, 1.6, 4.9), .055, m_pine); PINE = [p0]
PP = [(-4.4, 4.6, 1.15), (-2.3, 7.8, 1.3), (4.9, 6.0, 1.25), (1.6, 9.2, 1.45), (7.6, 9.5, 1.5), (-7.2, 8.4, 1.5), (-5.6, 1.2, .8), (6.4, 1.6, .9), (-9.5, 5, 1.2), (10.5, 5.5, 1.3), (-12.5, 9, 1.5), (-15.5, 6, 1.2), (-18, 10.5, 1.5), (-20.8, 5.6, 1.1), (-23.6, 8.8, 1.45), (-28.2, 7.8, 1.35), (-31.2, 4.8, 1.2), (-26.0, 12., 1.6), (-33.5, 9.5, 1.5), (-13, 14, 1.7), (-4, 14, 1.8), (5, 15, 1.9), (12, 13, 1.8), (-14.5, -5.5, 1.), (-9., -5., .9), (-19, -5.5, 1.05), (-22, 14, 1.7), (-30, 14, 1.8), (-37, 13, 1.7), (17, 9, 1.6)]
for k, (x, y, sc) in enumerate(PP): q = p0 if k == 0 else p0.copy(); (None if k == 0 else col.objects.link(q)); PINE += [] if k == 0 else [q]; q.location = (x, y, gh(x, y)-.12); q.scale = (sc, sc, sc*(1+.12*sn(k*2))); q.rotation_euler = (0, 0, k*1.3)
# cadir
tnt = empty('tnt'); m_tn = pbr('tnm', '#ff8f3a', .8, Emission_Color='#ff9a40', Emission_Strength=.45); V = [(-1.35, -1.3, 0), (1.35, -1.3, 0), (0, -1.3, 1.9), (-1.35, 1.6, 0), (1.35, 1.6, 0), (0, 1.6, 1.7)]; mesh('tn1', V, [(0, 2, 5, 3), (1, 4, 5, 2), (3, 5, 4)], m_tn, tnt, smooth=False); mesh('tn2', [(-1.3, -1.28, 0), (-.14, -1.24, 0), (0, -1.28, 1.86)], [(0, 1, 2)], pbr('tn2', '#ffb65c', .8, Emission_Color='#ffb65c', Emission_Strength=.5), tnt, smooth=False); mesh('tn3', [(1.3, -1.28, 0), (.14, -1.24, 0), (0, -1.28, 1.86)], [(0, 1, 2)], pbr('tn3', '#ffb65c', .8, Emission_Color='#ffb65c', Emission_Strength=.5), tnt, smooth=False); tnt.location = (3.1, 4.0, .02); tnt.rotation_euler = (0, 0, -.35); TNT = [q for q in tree(tnt) if q.type != 'EMPTY']
# ates
m_log = pbr('log', '#6d4429', .85); m_lge = pbr('lge', '#e0b078', .7); m_st = pbr('st', '#7f8798', .8); FR = []
for k in range(5): a = k*TAU/5+.3; FR.append(tube('lg', [(.62*cs(a), .62*sn(a), .06), (-.12*cs(a), -.12*sn(a), .40)], .095, m_log)); FR.append(sphere('lge', .088, m_lge, None, (.625*cs(a), .625*sn(a), .06), 20, (.5, .5, .95)))
for k in range(11): a = k*TAU/11; FR.append(sphere('st', .17, m_st, None, (.88*cs(a), .88*sn(a), .03), 20, (1.1, 1, .8), lambda v: v*(1+.12*pn(v*14, 1.))[:, None]))
def flmat(name, c0, c1, st): m, n, o = newmat(name); tc = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[0]); f_ = n('ShaderNodeMapRange', i0=s.outputs[2], i1=.1, i2=1.35); n.set(o, 0, n('ShaderNodeEmission', Color=n.ramp(f_.outputs[0], [(0, c1), (1, c0)]), Strength=st).outputs[0]); return m
FL = []; UF, AF = np.linspace(0, 1, 22), np.linspace(0, TAU, 20, False)
for k, (R, H, m) in enumerate(((.40, 1.35, flmat('f0', '#ff3b12', '#ff8a1c', 1.5)), (.27, 1.02, flmat('f1', '#ff9a1c', '#ffcf3f', 2.2)), (.15, .66, flmat('f2', '#ffe27a', '#fff6cf', 3.)))):
    for j in range(3 if k < 2 else 2): fo = mesh('flm', np.zeros((440, 3)), [(i*20+q, i*20+(q+1) % 20, (i+1)*20+(q+1) % 20, (i+1)*20+q) for i in range(21) for q in range(20)], m); fo.visible_shadow = False; FL.append((fo, R*(1-.22*j), H*(1-.24*j), j*2.1+k*.7, .20*j*cs(j*2.4+k), .20*j*sn(j*2.4+k)-.05*k))
spk = [(sphere('spk', .018, glow('spk', '#ffb040', 5), None, seg=8), rng.uniform(0, 1), rng.uniform(-.4, .4), rng.uniform(1.4, 2.6)) for _ in range(16)]; FIRE = FR+[q[0] for q in FL]+[q[0] for q in spk]
def ates(f, g=1.):
    show(FIRE, True)
    for o, R, H, ph, x, y in FL:
        u = UF[:, None]; r = R*np.sin(pi*u**.62)*(1-.42*u)*(.75+.25*g); hh = H*g*(1+.13*sn(f*.55+ph)+.08*sn(f*1.13+ph*2)); w = .16*u**1.6*np.sin(f*.42+ph+u*4.2); w2 = .10*u**1.6*np.cos(f*.36+ph*1.7+u*3.4)
        o.data.vertices.foreach_set('co', np.stack([x+w+r*np.cos(AF), y+w2+r*np.sin(AF), .12+hh*u*np.ones(20)], -1).astype(np.float32).ravel()); o.data.update()
    for o, ph, x, h_ in spk: u = (f/34+ph) % 1; o.location = (x*(.4+u)+.10*sn(u*9+ph*20), .2*sn(ph*40)*(1+u), .4+h_*u); o.scale = (1-u*.8,)*3
    return 1+.10*sn(f*.9)+.07*sn(f*1.7+1)
# yagan kar
ICO = np.array([(sn(a)*cs(b_), sn(a)*sn(b_), cs(a)) for a, b_ in [(0, 0)]+[(1.107, k*TAU/5) for k in range(5)]+[(pi-1.107, (k+.5)*TAU/5) for k in range(5)]+[(pi, 0)]]); IF_ = [(0, 1+k, 1+(k+1) % 5) for k in range(5)]+[(1+k, 6+k, 1+(k+1) % 5) for k in range(5)]+[(6+k, 6+(k+1) % 5, 1+(k+1) % 5) for k in range(5)]+[(11, 6+(k+1) % 5, 6+k) for k in range(5)]
def bolme(V, F):
    V = [np.array(v) for v in V]; M_ = {}; G = []
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k not in M_: m = V[a]+V[b]; V.append(m/np.linalg.norm(m)); M_[k] = len(V)-1
        return M_[k]
    for a, b, c in F: x, y, z = mid(a, b), mid(b, c), mid(c, a); G += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
    return np.array(V), G
KV, KF = bolme(ICO, IF_); NK = 520; kr = rng.uniform(0, 1, (NK, 3)); kp = rng.uniform(0, TAU, NK); ksz = rng.uniform(.012, .034, NK); m_kar = pbr('kar', '#ffffff', .6, Emission_Color='#dfeaff', Emission_Strength=.22); KAR = mesh('kar', np.tile(KV, (NK, 1)), [tuple(k*len(KV)+q for q in t) for k in range(NK) for t in KF], m_kar); KAR.visible_shadow = False
KAR.data.shade_smooth(); KARG = {}
def kar(*a, **k): KARG['a'] = (a, k)
def karyap(f, c, wind=.01, fall=.035, frac=1., box=(9, 9, 8), sc=1.):
    KAR.hide_render = False; B_ = np.array(box, float); P = (kr*B_+np.stack([wind*f+.25*np.sin(f*.05+kp), .15*np.cos(f*.04+kp), -fall*f*(.7+.6*kr[:, 0])], 1)) % B_-B_/2+np.array(c); s = ksz*sc*(np.arange(NK) < frac*NK)*np.clip((np.linalg.norm(P-np.array(scn.camera.location), axis=1)-2.2)/.8, 0, 1); KAR.data.vertices.foreach_set('co', (P[:, None]+KV[None]*s[:, None, None]).astype(np.float32).ravel()); KAR.data.update()

# ================================================================ KARDAN ADAM
sm_ = empty('sm'); hd_ = empty('hd_', sm_); hd_.rotation_mode = 'QUATERNION'; m_body, n, o = newmat('kbody'); tc = n('ShaderNodeTexCoord'); n1 = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=30., Detail=4.); n2 = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=5., Detail=2.); wv = n('ShaderNodeValue'); wv.name = 'W'
b = n('ShaderNodeBsdfPrincipled', Roughness=n.math('SUBTRACT', .72, n.math('MULTIPLY', wv.outputs[0], .55))); n.set(b, 'Base Color', lin('#f3f7ff')); n.set(b, 'Coat Weight', wv.outputs[0]); n.set(b, 'Subsurface Weight', .18); n.set(b, 'Subsurface Radius', (.25, .32, .45)); n.set(b, 'Normal', n('ShaderNodeBump', Strength=n.math('SUBTRACT', .42, n.math('MULTIPLY', wv.outputs[0], .30)), Distance=.05, Height=n.math('ADD', n.math('MULTIPLY', n1.outputs[0], .35), n2.outputs[0])).outputs[0]); n.set(o, 0, b.outputs[0])
sbody = mesh('sbody', ICO, IF_, m_body, sm_); AX = [np.arange(l, h, .036) for l, h in ((-1.35, 1.35), (-1.35, 1.35), (-.08, 2.75))]; GP = np.stack(np.meshgrid(*AX, indexing='ij'), -1).astype(np.float32)
def govde2(S, k, seed=0.):
    d = None
    for c, r in S:
        q = (GP-np.array(c, np.float32))/np.array(r, np.float32); l_ = np.sqrt((q*q).sum(-1)); e = (l_-1)*min(r)*(1 if max(r) < 1.6*min(r) else 1.4); d = e if d is None else smin(d, e, k)
    d = d+.010*np.sin(GP[..., 0]*9+seed)*np.cos(GP[..., 1]*8)*np.sin(GP[..., 2]*7+seed); v, F, _, _ = marching_cubes(np.maximum(d, -GP[..., 2]-.05).astype(np.float32), 0, spacing=(.036,)*3); me = sbody.data; me.clear_geometry(); me.vertices.add(len(v)); me.vertices.foreach_set('co', (v+np.array([-1.35, -1.35, -.08])).astype(np.float32).ravel())
    me.loops.add(len(F)*3); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, len(F)*3, 3, dtype=np.int32)); me.update(calc_edges=True); me.shade_smooth()
m_coal = pbr('coal', '#16151c', .32, Coat_Weight=.6); m_eyeb = pbr('eyeb', '#0b0a10', .05, Coat_Weight=1.); m_car = pbr('car', '#ff7a1f', .45, Coat_Weight=.3); m_twg = pbr('twg', '#5b3a24', .85)
def sdir(az, el, r=.38): return np.array([r*sn(az)*cs(el), -r*cs(az)*cs(el), r*sn(el)])
seye = {k: empty('seye', hd_) for k in (-1, 1)}; sball, sarc, sbrow = {}, {}, {}
for k in (-1, 1):
    sball[k] = [sphere('sb', .072, m_eyeb, seye[k], (0, 0, 0), 32, (1, .7, 1.12)), sphere('sbh', .021, m_hl, seye[k], (-.022, -.047, .030), 14, (1, .5, 1.1)), sphere('sbh', .010, m_hl, seye[k], (.024, -.048, -.026), 10, (1, .5, 1))]; sarc[k] = tube('sarc', [(0, 0, 0)]*11, .013, m_coal, seye[k]); sbrow[k] = tube('sbrow', [(0, 0, 0)]*7, .014, m_twg, hd_)
scoal = [sphere('sc', .026, m_coal, hd_, seg=12, noise=lambda v: v*(1+.12*pn(v*90, k_*1.))[:, None]) for k_ in range(8)]; smth = sphere('smth', 1, pbr('smth', '#39424f', .8), hd_, seg=28)
car = empty('car', hd_); V = []; cr_ = np.linspace(0, 1, 26)
for i, u in enumerate(cr_): r = .068*(1-u)**.8*(1+.06*(i % 4 == 0))+.004; V += [(r*cs(a), -.42*u, r*sn(a)+.015*u) for a in np.linspace(0, TAU, 20, False)]
mesh('crg', V, [(i*20+j, (i+1)*20+j, (i+1)*20+(j+1) % 20, i*20+(j+1) % 20) for i in range(25) for j in range(20)], m_car, car); CAR = [q for q in tree(car) if q.type != 'EMPTY']
sht = empty('sht'); m_ht = pbr('shtm', '#23252f', .7, Sheen_Weight=.6)
def lathe(name, prof, mat, parent, k=56): V = [(r*cs(a), r*sn(a), z) for r, z in prof for a in np.linspace(0, TAU, k, False)]; return mesh(name, V, [(i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j) for i in range(len(prof)-1) for j in range(k)], mat, parent)
lathe('sh1', [(0, .02), (.24, .02), (.43, .035), (.45, .05), (.43, .065), (.27, .06), (.255, .09), (.26, .25), (.285, .42), (.28, .455), (.25, .47), (0, .475)], m_ht, sht); lathe('sh2', [(.258, .075), (.272, .08), (.274, .16), (.262, .165)], pbr('shb', '#e23b46', .6), sht); [sphere('shl', .035, pbr('hol', c, .4, Coat_Weight=.6), sht, p, 16, s_) for c, p, s_ in (('#d8242f', (.10, -.275, .13), (1, .8, 1)), ('#2f8f4e', (.17, -.255, .15), (1.7, .5, .9)), ('#2f8f4e', (.05, -.285, .17), (1.5, .5, .9)))]; SHT = [q for q in tree(sht) if q.type != 'EMPTY']
sarm = {k: tube('sarm', [(0, 0, 0)]*12, .026, m_twg, sm_) for k in (-1, 1)}; sfin = {k: [tube('sfin', [(0, 0, 0)]*4, .016, m_twg, sm_) for _ in range(3)] for k in (-1, 1)}
SCI = desen('#1fa36b', '#1fa36b', '#1fa36b', f_str('#fff3dc', 5)); SCI[:] = srgb('#1fa36b'); SCI[(np.arange(61)//4) % 2 == 1] = srgb('#fff3dc'); m_scf = knitmat('scf', SCI)
def band(name, P, r, parent=None, cyc=True, flat=.6):
    """P: (N,3) hat, orgu bant"""
    k = 16; o = mesh(name, np.zeros((len(P)*k, 3)), [(i*k+j, i*k+(j+1) % k, ((i+1) % len(P))*k+(j+1) % k, ((i+1) % len(P))*k+j) for i in range(len(P)-(0 if cyc else 1)) for j in range(k)], m_scf, parent); nN = len(P); u = o.data.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.array([[(j/k*.4, i/nN), ((j+1)/k*.4, i/nN), ((j+1)/k*.4, (i+1)/nN), (j/k*.4, (i+1)/nN)] for i in range(nN-(0 if cyc else 1)) for j in range(k)], np.float32).ravel()); setband(o, P, r, cyc, flat); return o
def setband(o, P, r, cyc=True, flat=.6):
    P = np.asarray(P, float); T = np.roll(P, -1, 0)-np.roll(P, 1, 0) if cyc else np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)+1e-9; ref = np.array([0, 0, 1.]) if cyc else np.array([1., 0, 0]); X = np.cross(T, ref); X /= np.linalg.norm(X, axis=1, keepdims=True)+1e-9; Y = np.cross(X, T); a = np.linspace(0, TAU, 16, False); r = np.broadcast_to(r, len(P))[:, None, None]
    o.data.vertices.foreach_set('co', (P[:, None]+r*(np.cos(a)[None, :, None]*X[:, None]*flat+np.sin(a)[None, :, None]*Y[:, None])).astype(np.float32).ravel()); o.data.update()
RNG_ = np.linspace(0, TAU, 60, False); scf = band('scf', np.c_[np.cos(RNG_), np.sin(RNG_), 0*RNG_], .1, sm_); sct = band('sct', np.c_[0*np.arange(20.), 0*np.arange(20.), -np.arange(20.)], .1, sm_, False, .35); SCF = [scf, sct]
wtr = sphere('wtr', 1, None or pbr('wtr', '#4f8fd0', .04, Coat_Weight=1.), None, seg=72, noise=lambda v: np.c_[v[:, 0]*(1+.10*np.sin(3*np.arctan2(v[:, 1], v[:, 0])+1)+.05*np.sin(7*np.arctan2(v[:, 1], v[:, 0]))), v[:, 1]*(1+.10*np.sin(3*np.arctan2(v[:, 1], v[:, 0])+1)+.05*np.sin(7*np.arctan2(v[:, 1], v[:, 0]))), v[:, 2]])
drp = [(sphere('drp', .026, wtr.data.materials[0], None, seg=12, scale=(1, 1, 1.5)), rng.uniform(0, 1), rng.uniform(-pi, 0), rng.uniform(.35, 1.)) for _ in range(12)]; DRP = [q[0] for q in drp]
NORM = [((0, 0, .50), (.62, .62, .55)), ((0, 0, 1.18), (.46, .46, .43)), ((0, 0, 1.80), (.38, .38, .37))]; MELT = [((0, 0, .02), (1.02, .98, .13)), ((0, 0, .07), (.62, .60, .16)), ((0, -.05, .24), (.30, .30, .24))]
SNW = [sbody, *scoal, smth, *[q for k in (-1, 1) for q in sball[k]], *sarc.values(), *sbrow.values(), *CAR, *SHT, *sarm.values(), *sfin[-1], *sfin[1]]
def snowman(f, pos=(0, 0, 0), yaw=0., melt=0., sq=0., lean=(0, 0), hr=(0, 0, 0), lid=0., hap=False, gx=0., gz=0., mw=1., mc=1., mo=0., brow=0., bh=0., L=(-.95, -.15, 1.35), R=(.95, -.15, 1.35), hat=None, scarf=True, wrong=False, S=None, tw=0.):
    show(SNW, True); u = melt; w = 1-.5*sq; lx, ly = lean; S = S or [tuple(np.array(a)*(1-u)+np.array(b)*u for a, b in zip(p, q)) for p, q in zip(NORM, MELT)]; S = [((c[0]+lx*(c[2]/1.8)**1.3, c[1]+ly*(c[2]/1.8)**1.3, c[2]*(1+sq)), (r[0]*w, r[1]*w, r[2]*(1+sq*.7))) for c, r in S]
    govde2(S, .05+.16*u); m_body.node_tree.nodes['W'].outputs[0].default_value = min(1, u*2.2); sm_.location = pos; sm_.rotation_euler = (0, 0, yaw); c, r = S[2]; hd_.location = c; hd_.rotation_quaternion = (Matrix.Rotation(hr[2], 3, 'Z') @ Matrix.Rotation(hr[1], 3, 'Y') @ Matrix.Rotation(hr[0], 3, 'X')).to_quaternion(); hs = r[0]/.38; hd_.scale = (hs, hs, r[2]/.37)
    for k in (-1, 1):
        d = sdir(k*.36+gx*.10, .20+gz*.10+(.22*k if wrong else 0)); seye[k].location = d*.985; seye[k].rotation_euler = (-(.20+gz*.1)*0, 0, k*.36+gx*.10); seye[k].scale = ((1.25 if wrong and k > 0 else 1),)*3; cl = lid > .8; show(sball[k], not cl); sarc[k].hide_render = not cl
        for q in sball[k]: q.scale[2] = {0: 1.12, 1: 1.1, 2: 1.}[sball[k].index(q)]*max(.1, 1-lid)
        if cl: t = np.linspace(-1, 1, 11); settube(sarc[k], np.c_[t*.072, -.018-.02*(1-t*t), (1 if hap else -1)*.045*(1-t*t)-(.02 if hap else -.02)], .013)
        t = np.linspace(-1, 1, 7); P = [sdir(k*.36+q*.17, .20+.27+.07*bh+(.22*k if wrong else 0)-k*q*.09*brow+.02*(1-q*q), .392) for q in t]; settube(sbrow[k], P, .0135)
    for i, q in enumerate(scoal):
        a = (i-3.5)/3.5; p1 = (a*.36*mw, -.34-.13*mc*(1-a*a)+.05*mc); b_ = i*TAU/8; p2 = (.15*mw*cs(b_), -.40+.17*max(mo, .3)*sn(b_)); s_ = min(1, mo*2.2); az, el = p1[0]*(1-s_)+p2[0]*s_, p1[1]*(1-s_)+p2[1]*s_
        if wrong: az, el = .25+(el+.4)*1.3-.0, -.28+az*.75
        q.location = sdir(az, el+.26*u*u, .388*(1+.16*u*u))
    smth.hide_render = bool(mo < .1 or wrong); smth.location = sdir(0, -.40, .362); smth.rotation_euler = (.40, 0, 0); smth.scale = (.050*mw, .03, .060*mo+.001)
    car.location = sdir(.0, -.05, .35) if not wrong else sdir(-.75, .62, .35); car.rotation_euler = (.04, tw, 0) if not wrong else (-.75, 0, -.75); car.scale = (1,)*3
    if hat is None: M_ = sm_.matrix_basis @ Matrix.LocRotScale(hd_.location, hd_.rotation_quaternion, Vector((hs, hs, hs))) @ Matrix.LocRotScale(Vector((.02, .03, .285)), Matrix.Rotation(.12, 3, 'Y').to_quaternion(), None); hat = (M_.to_translation(), M_.to_quaternion(), hs)
    sht.rotation_mode = 'QUATERNION'; sht.location, sht.rotation_quaternion = hat[0], hat[1]; sht.scale = (hat[2],)*3
    c1, r1 = S[1]
    for k, H in ((-1, L), (1, R)):
        H = np.array(H, float); a = np.array([c1[0]+k*r1[0]*.85, c1[1], c1[2]+.08*(1-u)]) if not (wrong and k > 0) else np.array([c[0]+r[0]*.8, c[1], c[2]+.1]); md = (a+H)/2+np.array([k*.05, .02, -.10]); P = bez([a, md, md, H], 12); settube(sarm[k], P, np.linspace(.032, .020, 12)*(1+.12*np.sin(np.arange(12)*2.2))); d = P[-1]-P[-3]; d /= np.linalg.norm(d); sd = np.cross(d, (0, 1, 0)); sd /= np.linalg.norm(sd)+1e-6
        for j, q in enumerate(sfin[k]): e = d*.17+sd*(j-1)*.13; settube(q, [H-d*.02, H+e*.45+np.array([0, 0, .008]), H+e*.8, H+e], [.018, .016, .013, .008])
    show(SCF, scarf)
    if scarf:
        z = (c1[2]+c[2])/2+.03; rr = r[0]*.80; setband(scf, np.c_[c[0]*.8+rr*np.cos(RNG_), c[1]*.8+rr*np.sin(RNG_), z+.02*np.sin(RNG_*2)], .098); t = np.linspace(0, 1, 20); setband(sct, np.c_[.17+.05*t+.04*np.sin(f*.15+t*4)*t, -rr-.07-.10*np.sin(t*2.2), z-.02-.55*t], .095*(1-.1*t), False, .35)
def yeri(p): return sm_.matrix_basis @ Vector(p)       # govde -> dunya

# ================================================================ KUS
m_bf, n, o = newmat('bf'); at = n('ShaderNodeAttribute', dict(attribute_name='col', attribute_type='GEOMETRY')); fv = n('ShaderNodeValue'); fv.name = 'F'; mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, fv.outputs[0]); n.set(mx, 6, at.outputs[0]); n.set(mx, 7, lin('#a9d3f5')); b = n('ShaderNodeBsdfPrincipled', Roughness=.6, i0=mx.outputs[2]); n.set(b, 'Sheen Weight', .3); n.set(o, 0, b.outputs[0])
m_bb = pbr('bb', '#8a5a3a', .9); m_bk = pbr('bk', '#ffb02e', .35, Coat_Weight=.5); m_lgb = pbr('lgb', '#e0762a', .5); kus = empty('kus'); kb = sdf('kb', lambda P: smin(ell(P, (0, .02, .26), (.255, .27, .235)), ell(P, (0, -.03, .50), (.20, .195, .185)), .09), (-.32, -.34, -.03), (.32, .34, .76), .014, m_bb, kus)
KE = [(k*.092, -.198, .535) for k in (-1, 1)]
def kcol(P): c = mixc(np.tile(rgb('#8c5b3c'), (len(P), 1)), rgb('#b98458'), sst(-.3, .6, pn(P*7))); d = np.linalg.norm((P-np.array([0, -.24, .33]))/np.array([.215, .22, .235]), axis=1); c = mixc(c, rgb('#ff5a2c'), 1-sst(.88, 1.08, d)); d2 = np.linalg.norm((P-np.array([0, -.20, .07]))/np.array([.2, .22, .12]), axis=1); return mixc(c, rgb('#fff0dc'), 1-sst(.9, 1.15, d2))
fur(kb, 15000, .052, .0021, kcol, lambda P, Nn: np.min([np.linalg.norm(P-np.array(q), axis=1) for q in KE+[(0, -.215, .47)]], 0) > .050, (0, .45, -.4), mat=m_bf); fur(kb, 5000, .12, .0022, kcol, lambda P, Nn: (P[:, 2] > .655) & (np.abs(P[:, 0]) < .045), (0, .5, .8), mat=m_bf)
kye, kar_ = {}, {}
for k, e in zip((-1, 1), KE): kye[k] = [sphere('ky', .050, m_eyeb, kus, e, 28), sphere('kyh', .016, m_hl, kus, (e[0]-.015, e[1]-.042, e[2]+.020), 12, (1, .5, 1)), sphere('kyh', .007, m_hl, kus, (e[0]+.018, e[1]-.044, e[2]-.016), 8, (1, .5, 1))]; kar_[k] = tube('kya', [(0, 0, 0)]*9, .009, m_coal, kus)
bU = sdf('bU', lambda P: np.maximum(cone(P, (0, 0, 0), (0, -.095, -.006), .044, .006), -P[..., 2]-.004), (-.07, -.13, -.03), (.07, .06, .07), .005, m_bk, kus); bU.location = (0, -.212, .480); bL = sdf('bL', lambda P: np.maximum(cone(P, (0, 0, 0), (0, -.070, .004), .036, .006), P[..., 2]-.004), (-.07, -.12, -.07), (.07, .06, .03), .005, m_bk, kus); bL.location = (0, -.210, .476)
kw = {}
for k in (-1, 1):
    kw[k] = empty('kw', kus); kw[k].location = (k*.225, .02, .36); g_ = sphere('kwg', 1, m_bb, kw[k], (0, 0, 0), 24, noise=lambda v: v*np.array([.040, .115, .145])+np.array([k*.02, .06, -.11])); fur(g_, 2200, .05, .0021, lambda P: mixc(np.tile(rgb('#6e452c'), (len(P), 1)), rgb('#9a6a45'), sst(-.2, .0, P[:, 2])), None, (0, .4, -.8), mat=m_bf)
    tube('kl_', [(k*.08, 0, .06), (k*.085, -.01, .0)], .013, m_lgb, kus); [tube('kl_', [(k*.085, -.01, .008), (k*.085+dx, dy, .006)], .011, m_lgb, kus) for dx, dy in ((-.045, -.09), (0, -.105), (.045, -.09), (0, .06))]
g_ = sphere('ktl', 1, m_bb, kus, (0, .27, .24), 20, noise=lambda v: v*np.array([.07, .15, .030])); g_.rotation_euler = (.45, 0, 0); fur(g_, 1800, .07, .0021, lambda P: np.tile(rgb('#6e452c'), (len(P), 1)), None, (0, .9, 0), mat=m_bf)
icc = tube('icc', [(0, -.30, .468), (0, -.305, .36)], [.016, .002], pbr('ice', '#d8f0ff', .05, Coat_Weight=1.), kus); scb = band('scb', np.c_[.225*np.cos(RNG_), .225*np.sin(RNG_)-.01, .375+.015*np.sin(RNG_*2)], .068, kus); scb2 = band('scb2', np.c_[.10+.05*np.linspace(0, 1, 20), -.24-.05*np.sin(np.linspace(0, 2.4, 20)), .36-.26*np.linspace(0, 1, 20)], .060, kus, False, .35)
KUSV = [q for q in tree(kus) if q.type != 'EMPTY' and q not in (icc, scb, scb2)]; ktear = sphere('ktear', .030, tear.data.materials[0], None, seg=16, scale=(1, 1, 1.3))
def kuspose(pos=(0, 0, 0), yaw=0., tilt=0., roll=0., sc=.62, sq=0., beak=0., flap=0., lid=0., hap=False, frost=0., scarf=False, ice=False, root=None, mp=None):
    r_ = root or kus; G_ = (lambda o: mp[o]) if mp else (lambda o: o); r_.location = pos; r_.rotation_mode = 'QUATERNION'; r_.rotation_quaternion = (Matrix.Rotation(yaw, 3, 'Z') @ Matrix.Rotation(roll, 3, 'Y') @ Matrix.Rotation(tilt, 3, 'X')).to_quaternion(); r_.scale = (sc*(1-.5*sq), sc*(1-.5*sq), sc*(1+sq)); show([G_(q) for q in KUSV], True); G_(bU).rotation_euler = (-.35*beak, 0, 0); G_(bL).rotation_euler = (.7*beak, 0, 0)
    for k in (-1, 1):
        G_(kw[k]).rotation_euler = (0, -k*(.12+1.7*flap), 0); cl = lid > .75; show([G_(q) for q in kye[k]], not cl); G_(kar_[k]).hide_render = not cl
        for q, z in zip(kye[k], (1, 1, 1)): G_(q).scale[2] = max(.12, 1-lid)
        if not mp: t = np.linspace(-1, 1, 9); settube(kar_[k], np.c_[k*.092+t*.048, -.248-.012*(1-t*t), .535+(1 if hap else -1)*(.032*(1-t*t)-.014)], .009)
    if not mp: m_bf.node_tree.nodes['F'].outputs[0].default_value = frost; show([scb, scb2], scarf); icc.hide_render = not ice
def clone(o, parent=None, m=None):
    q = o.copy(); col.objects.link(q); q.parent = parent; m = {} if m is None else m; m[o] = q
    for c in list(o.children): clone(c, q, m)
    return q, m
t = np.linspace(-1, 1, 9); [settube(kar_[k], np.c_[k*.092+t*.048, -.248-.012*(1-t*t), .535-(.032*(1-t*t)-.014)], .009) for k in (-1, 1)]
# siradaki uşuyenler: mavi buzlu kopyalar
m_bf2 = m_bf.copy(); m_bf2.name = 'bf2'; m_bf2.node_tree.nodes['F'].outputs[0].default_value = .42; QB = []
for i in range(11):
    r_, mp = clone(kus)
    for q in mp.values():
        if q.type == 'CURVES': q.material_slots[0].link = 'OBJECT'; q.material_slots[0].material = m_bf2
    show([mp[scb], mp[scb2]], False); QB.append((r_, mp)); show([q for q in mp.values() if q.type != 'EMPTY'], False)
# dev ayi
ayi = empty('ayi'); BR = [rgb('#7a4a2a'), rgb('#a26a3e')]; m_byb = pbr('byb', '#6b4026', .9)
def ayif(P):
    x = np.abs(P[..., 0]); Q = np.stack([x, P[..., 1], P[..., 2]], -1); d = smin(ell(P, (0, 0, 1.35), (1.12, .98, 1.40)), ell(P, (0, -.12, 3.0), (.78, .72, .70)), .35); d = smin(d, np.linalg.norm(Q-np.array([.58, 0, 3.62]), axis=-1)-.24, .08); d = smin(d, ell(P, (0, -.75, 2.82), (.36, .34, .27)), .12); d = smin(d, cone(Q, (.95, -.15, 2.2), (.42, -1.02, 1.75), .34, .28), .12); return smin(d, ell(Q, (.62, -.35, .22), (.42, .62, .34)), .12)
ab = sdf('ayb', ayif, (-1.6, -1.6, -.2), (1.6, 1.4, 4.1), .05, m_byb, ayi); AE = [(k*.29, -.78, 3.13) for k in (-1, 1)]
fur(ab, 42000, .17, .0060, lambda P: mixc(np.tile(BR[0], (len(P), 1)), BR[1], np.maximum(sst(-.3, .8, pn(P*2.2)), 1-sst(.30, .42, np.linalg.norm(P-np.array([0, -.9, 2.8]), axis=1)))), lambda P, Nn: np.min([np.linalg.norm(P-np.array(q), axis=1)/s_ for q, s_ in ((AE[0], .13), (AE[1], .13), ((0, -1.10, 2.93), .16))], 0) > 1, (0, .3, -.8), mat=m_fur)
for e in AE: sphere('aye', .115, m_eyeb, ayi, e, 28); sphere('ayh', .036, m_hl, ayi, (e[0]-.035, e[1]-.095, e[2]+.045), 12, (1, .5, 1))
sphere('ayn', .15, m_coal, ayi, (0, -1.08, 2.94), 24, (1.2, .8, .8)); aym2 = tube('aymo', [(-.17, -1.03, 2.62), (-.08, -1.08, 2.67), (0, -1.09, 2.62), (.08, -1.08, 2.67), (.17, -1.03, 2.62)], .022, m_coal, ayi)
for k in (-1, 1): tube('aybr', [(k*.14, -.86, 3.40), (k*.29, -.86, 3.38), (k*.42, -.78, 3.31)], .032, m_coal, ayi)
AYI = [q for q in tree(ayi) if q.type != 'EMPTY']
# bulut (kardan adamin ruhu) ve buhar
m_bl = pbr('blm', '#ffffff', .95, Sheen_Weight=.5, Emission_Color='#ffd9cf', Emission_Strength=.22); BC = np.array([[0, 7, 0], [-1.7, 7.2, -.35], [1.7, 7.2, -.3], [-3.1, 7.6, -.7], [3.2, 7.6, -.75], [-.9, 6.9, -.9], [.9, 6.9, -.95], [-2.2, 7.1, -1.1], [2.3, 7.1, -1.1], [0, 7.3, 1.25], [-.55, 7.3, 2.25], [.55, 7.3, 2.25], [0, 7.3, 2.75], [-1.15, 7.3, 1.62], [1.15, 7.3, 1.62]], float); BR_ = np.array([1.75, 1.15, 1.15, .8, .8, 1.0, 1.0, .75, .75, 1.0, .72, .72, .70, .42, .42])
blt = empty('blt'); bo = puffs('bltg', BC-np.array([0, 7, 0]), BR_, .10, m_bl); bo.parent = blt; m_blf = pbr('blf', '#5a5f8c', .6)
for k in (-1, 1): sphere('ble', .20, m_blf, blt, (k*.62, -1.66, .25), 24, (1, .5, 1.35)); sphere('blc', .22, pbr('blc', '#ffa6a0', .9), blt, (k*1.05, -1.48, -.18), 24, (1, .35, .7)).rotation_euler = (0, 0, k*.6)
blm = tube('blmo', [(q*.42, -1.80-.04*(1-q*q), -.22-.26*(1-q*q)) for q in np.linspace(-1, 1, 15)], .062, m_blf, blt); BLT = [q for q in tree(blt) if q.type != 'EMPTY']
m_bh, n, o = newmat('bhr'); lw = n('ShaderNodeLayerWeight', Blend=.4); n.set(o, 0, n('ShaderNodeMixShader', i0=n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1., lw.outputs[1]), 1.8), .34), i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Color=lin('#fff0e6'), Strength=.95).outputs[0]).outputs[0]); bhr = [(sphere('bhr', .5, m_bh, None, seg=24), k/14) for k in range(14)]; BHR = [q[0] for q in bhr]
for q in BHR: q.visible_shadow = False
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass
NEW6 = [o for o in col.objects if o not in OLD and o.type not in ('EMPTY', 'CAMERA', 'LIGHT')]

# ================================================================ ANIMASYON
CUT6 = (84, 146, 200, 236, 284, 362, 424, 488, 536, 574); END = 666
def pose(f):
    KARG.clear(); pose_(f)
    if KARG: karyap(*KARG['a'][0], **KARG['a'][1])
def pose_(f):
    sh = sum(f > c for c in CUT6)+1; k_ = lambda *k: float(K(f, *k)); bl = lambda c, w=3.: max(0, 1-abs(f-c)/w); fl = lambda p, w=3.: ex(-max(0, f-p)/w)*(f >= p)
    show(NEW6+hrt, False); GR.hide_render = False; show(PINE, True); gun = sh >= 8; NGT.hide_render = gun; DWN.hide_render = not gun; aym.hide_render = gun; m_gece.node_tree.nodes['T'].outputs[0].default_value = f*.012; show(TNT, sh not in (1, 2, 3)); show([PINE[k] for k in (23, 24, 25)], sh != 5); show([PINE[3], PINE[21]], sh != 11); X0 = -26.; shv = lambda a=.012, w=2.9: a*sn(f*w)
    def gece(lr, fire=0., fp=(0, 0, .85), kfe=150, amb=.20): env(.85, (.62, .76, 1), (-6, 7, 8), .06, '#3f62b8', amb, kfe, (.62, .74, 1), 330, (.45, .95, .95), lr, p=fire, pc=(1, .50, .18), pp=fp)
    def safak(lr, fire=0., kfe=260): env(2.1, (1, .74, .52), (7, -5, 4.2), .05, '#b9b4ea', .36, kfe, (.92, .86, 1), 300, (1, .72, .55), lr, p=fire, pc=(1, .55, .22), pp=(0, 0, .85))
    pl.shadow_soft_size = .35
    if sh == 1:       # gece, kar, dil
        gece((X0, 0, 0)); cat = k_((40, 0), (52, 1), (66, 1), (72, 0)); yum = k_((66, 0), (70, 1)); sw = sn(f*.13)*.07*(1-cat); x_ = .30*cat
        snowman(f, (X0, 0, 0), yaw=.10*sn(f*.07), lean=(sw+.10*cat, -.05*cat), hr=(-.38*cat, .10*sw+.12*cat, .15*sn(f*.06)), gx=.6*sn(f*.06)*(1-cat)+.8*cat*(f < 60), gz=1.*cat, lid=max(bl(18), bl(36), k_((66, 0), (69, 1), (80, 1), (83, .1))), hap=True, mo=.95*k_((46, 0), (54, 1), (63, 1), (66, 0)), mc=1.2, bh=.4*cat, L=(-1.0, -.10+.1*sn(f*.13), 1.45+.12*sn(f*.13)), R=(1.0, -.10, 1.45-.12*sn(f*.13)), sq=.03*sn(f*.26)*(1-cat)-.05*fl(65, 3))
        kar(f, (X0, 0, 3), .012, .034); o = spk[0][0]; P = drp[0][0]; u = max(0, min(1, (f-14)/50)); w = Vector((X0+.55+.35*sn(u*9)*(1-u)-.33*u, -.62-.25*(1-u), 4.4-2.62*u)); hrt_ = P; P.hide_render = f >= 65; P.location = w; P.scale = (1.7, 1.7, 1.15); P.data.materials[0] = m_kar
        u = k_((1, 0), (60, 1)); camera((X0+.7-.6*u, -8.6+2.5*u, 1.35+.1*u), (X0+.03, 0, 2.30-.28*u), 44-4*u, 8.4-2.5*u, 2.8)
    elif sh == 2:     # burnuna konan buzlu kus
        gece((X0, 0, 0)); ld = f >= 100; u = min(1, (f-85)/15); fr = k_((112, .30), (128, .95)); fz = f >= 130; shk = shv(.013, 2.7)*(ld and not fz)
        snowman(f, (X0, 0, 0), yaw=-.42, hr=(.05*fl(100, 4)+.03, 0, 0), gz=k_((96, .5), (101, -.3)), gx=0, lid=max(0, bl(108), bl(141)), mw=.7, mc=k_((100, 1), (112, .1), (130, -.6)), mo=.75*k_((99, 0), (101, 1), (107, .15), (131, .15), (134, 1)), brow=k_((104, 0), (114, 1), (130, 1.7)), bh=k_((98, 0), (101, 1), (108, .4), (130, 1)), sq=-.05*fl(100, 3), L=(-.95, -.2, 1.25), R=(.95, -.2, 1.25))
        for k in (-1, 1): seye[k].location.x -= k*.022*k_((100, 0), (103, 1))       # sasi bakis
        tip = yeri(hd_.location+Vector((0, -.66, .0))); p = tip+Vector((shk, 0, 0))+(Vector((1.2*(1-u), -1.1*(1-u), 1.7*(1-u)**1.4)) if not ld else Vector((0, 0, 0)))
        kuspose(p, yaw=k_((85, .6), (101, .1), (118, .55), (126, .55)), roll=.5*(1-u)+(.22*fl(130, 5)*sn(f*2) if fz else 0), sc=.50, sq=-.22*fl(100, 3)+(-.06 if ld else 0), flap=abs(sn(f*1.3))*(not ld)+.05, beak=.35*(ld and not fz)*(sn(f*2.9) > 0), lid=k_((104, .1), (116, .45), (124, .5), (129, .9)), frost=fr, ice=f > 118)
        kar(f, (X0, -1, 2.2), .02, .034, box=(6, 6, 5)); camera((X0+.75-.003*(f-85), -4.15, 2.05), (X0-.10, -.35, 1.93), 33, 3.8, 2.6)
    elif sh == 3:     # atkisini verir
        gece((X0, 0, 0)); wr = f >= 164; sw = k_((158, 0), (166, 1)); see = k_((180, 0), (186, 1)); shk = shv(.012, 2.8)
        snowman(f, (X0, 0, 0), hr=(.30*(1-see)-.02, 0, .85*see), lean=(0, -.04), gz=-.7*(1-see)+.1, gx=.4*see, lid=bl(154)+bl(178), mc=k_((166, -.9), (172, .7), (180, .4)), mo=.7*see, mw=.75, brow=1.3*(1-.4*see), bh=.4+.6*see, L=(-.17+.10*sn(f*1.1)*bl(161, 6), -.84, 1.12), R=(.17-.10*sn(f*1.1)*bl(161, 6), -.84, 1.12), scarf=not wr)
        kuspose((X0+shk, -.86, 1.12+.03*sn(f*.2)), yaw=.10, sc=.60, lid=.45 if f > 166 else .6, frost=k_((147, .85), (178, .72)), scarf=wr, ice=True, sq=.12*fl(164, 4)-.05); kar(f, (X0, -1, 2.0), .03, .036, box=(6, 6, 5)); camera((X0-.55, -4.7, 1.75), (X0+.05, -.3, 1.62), 34, 4.1, 2.4)
    elif sh == 4:     # uzakta ates
        fk = ates(f, 1.); gece((X0, 0, 0), 900*fk, kfe=60); u = max(0, f-212); st_ = min(3, int(u/8)) if u > 0 else 0; ph = (u/8) % 1 if u > 0 else 0; x = X0+1.2*(u/8)*1.0; z = .42*4*ph*(1-ph)*(u > 0)
        snowman(f, (x, -.2, gh(x, -.2)+z), yaw=pi/2-.05, hr=(0, 0, 0), sq=.10*(z > .05)-.18*k_((206, 0), (211, 1), (213, 0)), L=(-.17, -.80, 1.09), R=(.17, -.80, 1.09), scarf=False, mc=.6); kuspose(yeri((.0, -.82, 1.10)), yaw=pi/2, sc=.60, frost=.72, scarf=True, lid=.5); kar(f, (X0+3, 0, 2.5), .05, .04, box=(12, 8, 7)); por_ = k_((201, 0), (236, 1)); camera((X0-6.2+.6*por_, -1.5, 2.15), (X0+4, -.05, 1.95), 36, 6.3, 5.)
    elif sh == 5:     # tipide kosu
        g = f-237; x = -16.+.150*g; ph = (g/9.) % 1; z = .40*4*ph*(1-ph); sq = .12*sn(pi*ph)-.22*max(0, 1-min(ph, 1-ph)*7); gece((x, 0, 0)); y = -1.6
        snowman(f, (x, y, gh(x, y)+z), yaw=.85, lean=(0, -.16+.05*sn(ph*TAU)), hr=(.08, 0, 0), sq=sq, brow=-1.5, bh=-.1, lid=.22, mc=-.5, mw=.8, L=(-.17, -.82, 1.11), R=(.17, -.82, 1.11), scarf=False); kuspose(yeri((shv(), -.84, 1.12)), yaw=.75, sc=.60, frost=.78, scarf=True, lid=.6, ice=True); kar(f, (x, y-1, 2.2), -.16, .05, box=(9, 7, 6), sc=1.15); camera((x+.55, y-6.6, 1.9), (x+.20, y, 1.50+.10*z), 35, 6.4, 2.8, .02*sn(g*.35))
    elif sh in (6, 7): # ates basi
        fk = ates(f, 1.); mlt = k_((292, 0), (362, .46)) if sh == 6 else k_((363, .55), (408, .93)); thaw = k_((296, .75), (330, 0)); gece((0, 0, 0), 150*fk, (0, 0, .95), kfe=90, amb=.17); show(DRP, True)
        S0 = (-1.45, -.1, 0); dn = k_((286, 0), (294, 1)); fu = 0
        if sh == 6:
            snowman(f, S0, yaw=.62, melt=mlt, hr=(.18, 0, 0), gx=.4, gz=-.5, lid=max(bl(300), bl(334), k_((346, 0), (350, 1))), hap=True, mc=1.2, mw=.95, brow=.5, bh=.1, L=(-.75, -.45, 1.1-.8*mlt), R=(k_((286, .34), (296, .85)), -.62+.0*dn, k_((286, 1.05), (296, 1.0))-.75*mlt), scarf=False, sq=.015*sn(f*.2)); P0 = yeri((.0, -.82, 1.05)); P1 = Vector((-.62, -1.05, .02)); p = P0.lerp(P1, dn)+Vector((0, 0, .5*dn*(1-dn)*4)); sk = f > 330
            kuspose(p+Vector((shv(.011*(1-(1-thaw/.75)))*(f < 330), 0, 0)), yaw=k_((294, .45), (300, .75), (332, .75), (338, -.10)), sc=.60, frost=thaw, scarf=True, ice=f < 312, lid=max(k_((300, .6), (318, .4), (326, .02)), bl(334), k_((350, 0), (354, 1))), hap=True, beak=.8*max(0, sn(f*.8))*(334 < f < 348), flap=.6*max(0, sn(f*1.2))*(326 < f < 340), sq=.16*fl(326, 4)*sn(f*1.4)+(.03*sn(f*.25) if sk else 0))
        else:
            wk = k_((374, 0), (380, 1)); snowman(f, S0, yaw=.35, melt=mlt, hr=(-.10, .12*sn(f*.08), .15), gx=.35, gz=-.1, lid=max(.10, bl(388, 2.), k_((402, 0), (408, 1))), hap=True, mc=1.35, mw=1., brow=.9, bh=.4, L=(-.72, -.40, .32-.2*k_((400, 0), (410, 1))), R=(.72, -.42, .38+.18*max(0, sn((f-384)*.5))*(384 < f < 402)-.22*k_((402, 0), (412, 1))), scarf=False)
            tr = k_((382, 0), (388, 1)); kuspose((-.50, -1.30, .02), yaw=-.10*(1-tr)-1.35*tr, sc=.60, scarf=True, lid=max(k_((363, 1), (374, 1), (379, 0)), bl(395, 2)), hap=True, beak=.8*max(0, sn(f*.8))*(378 < f < 384)+.7*(f > 392)*(sn(f*1.5) > 0), sq=.03*sn(f*.25)*(f < 374)+.14*fl(388, 4), flap=.5*(388 < f < 396)+.9*abs(sn(f*1.1))*(f > 404))
        wtr.hide_render = False; w_ = .55+1.15*mlt; wtr.location = (S0[0], S0[1], .035); wtr.scale = (w_, w_*.92, .030); hh = (1-mlt)
        for o, ph, a, h_ in drp[1:]: o.data.materials[0] = wtr.data.materials[0]; u = (f/13+ph) % 1; o.location = (S0[0]+.62*cs(a)*(.6+.5*h_), S0[1]+.62*sn(a)*(.6+.5*h_), max(.03, 1.5*h_*hh*(1-u*u))); o.hide_render = mlt < .04; o.scale = (1, 1, 1.5)
        DRP[0].hide_render = True
        if sh == 6: hearts(f, 336, (-.75, -1.2, .62), 3, 6, .22, .7, .8); u = k_((285, 0), (362, 1)); camera((.35-.1*u, -6.1+.7*u, 1.45-.15*u), (-.62, -.3, 1.02-.12*u), 38, 5.4-.6*u, 2.6)
        else: u = k_((363, 0), (424, 1)); camera((-.15, -4.35+.25*u, .85), (-.88, -.4, .46), 33, 3.6+.2*u, 2.4)
    elif sh == 8:     # sabah: su birikintisi
        fk = ates(f, .35); safak((0, 0, 0), 40*fk); S0 = Vector((-1.45, -.1, 0)); wtr.hide_render = False; wtr.location = S0+Vector((0, 0, .035)); rp = fl(466, 5)*sn(f*1.5)*.03; wtr.scale = (1.55*(1-.25*k_((462, 0), (488, 1))), 1.40*(1-.25*k_((462, 0), (488, 1))), .030); show(SHT+CAR+scoal, True); show(sarm.values(), True)
        sm_.location = (0, 0, 0); sm_.rotation_euler = (0, 0, 0); hd_.location = (0, 0, 0); hd_.rotation_quaternion = (1, 0, 0, 0); hd_.scale = (1,)*3; sht.rotation_mode = 'QUATERNION'; sht.location = S0+Vector((-.25, .28, .05)); sht.rotation_quaternion = Matrix.Rotation(.13, 3, 'Y').to_quaternion(); sht.scale = (1,)*3; car.location = S0+Vector((.42, -.10, .10)); car.rotation_euler = (0, 0, 1.0); car.scale = (1,)*3
        for i, q in enumerate(scoal): q.location = S0+Vector((-.45+.20*(i % 5)+.06*sn(i*7), -.50+.17*(i//4)+.08*cs(i*5), .07))
        settube(sarm[-1], bez([S0+Vector((-1.15, -.25, .08)), S0+Vector((-.9, -.4, .10)), S0+Vector((-.75, -.5, .07)), S0+Vector((-.55, -.75, .09))], 12), .028); settube(sarm[1], bez([S0+Vector((.75, .35, .08)), S0+Vector((.9, .15, .1)), S0+Vector((1.0, .0, .07)), S0+Vector((1.12, -.35, .09))], 12), .028)
        sg = k_((436, 0), (446, 1)); lk = k_((470, 0), (478, 1)); kuspose((S0.x+.30, -1.05, .02), yaw=k_((425, .1), (434, -.1), (468, -.1), (474, .05)), tilt=.30*sg*(1-lk)-.35*lk, sc=.60, scarf=True, lid=max(.38*(1-lk), bl(438), bl(456, 4)), sq=-.07*sg*(1-lk)+.05*lk, beak=.4*lk)
        u = (f-456)/10; ktear.hide_render = not 0 < u < 1; ktear.location = (S0.x+.32+.03*u, -1.24-.05*u, .33-.05*u-.24*u*u); ktear.scale = (min(1, u*4),)*2+(1.3*min(1, u*4),)
        for o, ph in bhr: u = ((f-464)/44+ph) % 1; o.hide_render = bool(f < 464+ph*20); o.location = S0+Vector((.75*sn(ph*31)*(1-.3*u), .5*cs(ph*23), .10+3.4*u*u+.5*u)); s_ = (.30+.75*u)*min(1, u*6)*min(1, (1-u)*4)*min(1, max(0, (f-464)/10)); o.scale = (s_+.001,)*3
        camera((-.75, -5.1, 1.35+.55*k_((468, 0), (488, 1))), (-1.15, -.45, .36+1.44*k_((470, 0), (488, 1))), 36, 4.75, 3.)
    elif sh == 9:     # bulut
        safak((0, 0, 11)); u = k_((489, 0), (506, 1)); form = back((f-491)/14); show(BLT, True); wn_ = bl(516, 4); blt.location = (0, 7, 13.+.12*sn(f*.12)); blt.scale = (max(.05, form)*1.0,)*3
        for q in [c for c in blt.children if c.name.startswith('ble')]: q.scale = (1, .5, 1.35*max(.10, 1-wn_ if q.location.x > 0 else 1))
        for o, ph in bhr: u2 = (f-487)/22+ph*.5; o.hide_render = not 0 < u2 < 1; o.location = (2.0*sn(ph*31)*(1-u2), 6.0+cs(ph*9), 8.5+4.3*u2); o.scale = (1.6*(1-u2*.6),)*3
        kar(f, (0, 4.5, 8.3-.0), .012, .10*(f > 512), frac=k_((512, 0), (524, 1)), box=(9, 5, 8), sc=2.3); show(PINE, True); camera((0, -5.2, 9.6), (0, 7, 12.7), 40, 12.3, 5.)
    elif sh == 10:    # kus yeniden yapar
        fk = ates(f, .45); safak((0, 0, 0), 40*fk); b_ = k_((546, 0), (552, 1)); C_ = Vector((-1.45, -.2, 0)); sp_u = f-550; joy = f < 548; z, sq = hop(f, 537, 7, .16) if joy else (0, 0); a = sp_u*.95
        p = Vector((C_.x+.45, -1.25, .02+z)) if joy else C_+Vector((1.05*cs(a), 1.05*sn(a)-.1, .5+.75*(1+sn(sp_u*.33))))
        kuspose(p, yaw=.05 if joy else a+pi, tilt=-.35 if joy else .3, roll=0 if joy else .35, sc=.60, scarf=True, lid=0, beak=.8*(sn(f*.9) > 0), flap=.7*abs(sn(f*1.0)) if joy else abs(sn(f*1.7)), sq=sq); show([wtr], True); wtr.location = C_+Vector((0, .1, .035)); wtr.scale = (1.0*(1-b_)+.01, .9*(1-b_)+.01, .03)
        if f < 548:
            show(SHT+CAR+scoal, True); hd_.location = (0, 0, 0); hd_.rotation_quaternion = (1, 0, 0, 0); hd_.scale = (1,)*3; sm_.location = (0, 0, 0); sm_.rotation_euler = (0, 0, 0); sht.rotation_mode = 'QUATERNION'; sht.location = C_+Vector((-.25, .38, .05)); sht.rotation_quaternion = Matrix.Rotation(.13, 3, 'Y').to_quaternion(); sht.scale = (1,)*3; car.location = C_+Vector((.50, .0, .10)); car.rotation_euler = (0, 0, 1.0); car.scale = (1,)*3
            for i, q in enumerate(scoal): q.location = C_+Vector((-.45+.20*(i % 5)+.06*sn(i*7), -.40+.17*(i//4)+.08*cs(i*5), .07))
        if f >= 548:
            for i, (o, ph) in enumerate(bhr): an = a*1.1-i*.45; q_ = ((f-548)/24); o.hide_render = False; rr = .55+.45*sn(i*1.7); o.location = C_+Vector((rr*cs(an), rr*sn(an), .25+1.9*(i/14))); o.scale = (.95*min(1, q_*4)+.15*sn(f+i),)*3
            show(SHT+CAR, True); sm_.location = (0, 0, 0); sm_.rotation_euler = (0, 0, 0); hd_.location = (0, 0, 0); hd_.rotation_quaternion = (1, 0, 0, 0); hd_.scale = (1,)*3; sht.location = C_+Vector((.9*cs(a*.8+2), .9*sn(a*.8+2), 1.7+.4*sn(f*.7))); sht.rotation_mode = 'QUATERNION'; sht.rotation_quaternion = (Matrix.Rotation(f*.6, 3, 'Y') @ Matrix.Rotation(f*.4, 3, 'X')).to_quaternion(); sht.scale = (1,)*3; car.location = C_+Vector((1.0*cs(a*.9+4), 1.0*sn(a*.9+4), 1.1+.4*cs(f*.6))); car.rotation_euler = (f*.7, 0, f*.9); car.scale = (1,)*3
        kar(f, (-1, -1, 2.4), .012, .075, box=(7, 7, 6), sc=1.3); camera((-.55, -6.0, 1.45), (-1.15, -.4, .62+.46*k_((538, 0), (552, 1))), 37, 5.3, 3.)
    elif sh == 11:    # ters kardan adam ve KUYRUK
        fk = ates(f, .9); pb = k_((616, 0), (634, 1)); safak((0, 0, 0), 110*fk, 300); C_ = Vector((-1.45, -.2, 0)); S = [((0, 0, .30), (.36, .36, .33)), ((0, 0, .86), (.45, .45, .40)), ((.04, 0, 1.72), (.64, .64, .60))]; pop = .14*fl(575, 4)*cs((f-575)*.9); look = k_((594, 0), (598, 1), (602, 1), (605, 0)); see = k_((632, 0), (637, 1)); cam_ = k_((646, 0), (650, 1)); sway = .05*sn(f*.12)
        snowman(f, C_, yaw=.22, S=S, wrong=True, scarf=False, sq=pop, lean=(sway, 0), hr=(.35*look-.02, .10*sway+.12*see*(1-cam_), .75*see*(1-cam_)-.12*cam_), gx=.3*see*(1-cam_), gz=-.8*look+.1, lid=max(k_((575, 1), (584, 1), (587, 0)), bl(591, 2), bl(609, 2), bl(653, 2)), mw=1.05, mc=k_((575, .8), (592, .8), (598, -.6), (606, -.2), (611, 1.2), (631, 1.2), (637, -1.1)), brow=k_((594, 0), (600, 1), (610, 0), (632, 0), (637, 1.6)), bh=k_((585, 0), (588, .8), (606, .2), (632, .2), (637, 1.)), L=(-.95, -.25, .78+.10*sn(f*.2)), R=(1.02, -.25, 2.05+.25*max(0, sn(f*.5))*(608 < f < 628)), hat=(C_+Vector((-.36, .05, 2.28)), (Matrix.Rotation(-.55, 3, 'Y')).to_quaternion(), .92))
        dq = max(0, f-655); q = scoal[0]
        if dq: q.location = Vector(q.location)-Vector((0, .015*dq, .020*dq*dq))
        z, sq = hop(f, 578, 9, .16) if 578 < f < 592 or 606 < f < 624 else (0, 0); trn = k_((624, 0), (630, 1))
        kuspose((-.42, -1.15, .02+z), yaw=.45*k_((590, 0), (594, 1), (604, 1), (607, .3))*-1-.0+1.5*trn, tilt=-.15, sc=.60, scarf=True, sq=sq, lid=max(bl(586, 2), k_((608, 0), (610, .95), (620, .95), (622, 0))), hap=True, flap=.75*max(0, sn(f*.9))*(z > 0)+.85*max(0, sn(f*.8))*trn*(f < 646), beak=.8*max(0, sn(f*.75))*(576 < f < 592 or 624 < f < 646))
        if f > 612:
            gir = lambda a, b: 1-min(1, max(0, (f-a)/(b-a)))**.8      # sagdan yuruyerek girerler
            for i, (r_, mp) in enumerate(QB):
                u = i/10; x = .62+1.05*sn(u*4.1)+.45*u; y = -1.45+.62*i; q0 = gir(612+.3*i, 632+.6*i); x += 3.4*q0; hz_ = .09*abs(sn(f*.8+i))*(q0 > 0); j = .014*sn(f*2.7+i*2); kuspose((x+j, y, float(gh(x, y))+.02+hz_), yaw=(-.75+.25*sn(i*3))*(1-min(1, q0*4))-1.4*min(1, q0*4), sc=.60*(1+.14*sn(i*5.3)), lid=.22+.12*sn(i*2), beak=.35*(sn(f*2.6+i) > .2), flap=.02, sq=-.05, root=r_, mp=mp); show([mp[icc]], i % 3 == 0)
            show(AYI, True); q0 = gir(612, 638); ax = 1.25+4.6*q0; w0 = min(1, q0*5); ayi.location = (ax+.022*sn(f*2.6), 6.6, float(gh(1.25, 6.6))-.05+.10*w0*abs(sn(f*.42))); ayi.rotation_euler = (0, .09*w0*sn(f*.42), -.12-.45*w0); ayi.scale = (1.0,)*3
        hearts(f, 606, (-.6, -1.3, .55), 3, 5, .22, .7, .8) if f < 624 else None; kar(f, (-.5, -1, 2.6), .012, .034, box=(9, 9, 7), frac=.55); tnt.location = (4.6, 4.8, .02)
        camera((-.75+.35*pb, -5.7-4.2*pb, 1.45+1.45*pb), (-1.08+.76*pb, -.3+.8*pb, 1.18+.22*pb), 38+2*pb, 5.1+3.7*pb, 3.+3*pb)
    if sh != 11: tnt.location = (3.1, 4.0, .02)
if __name__ == '__main__': cam.clip_end = 500; calistir(pose)
