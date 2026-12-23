"""SON ISIK - 33 saniyelik 3B cizgi film. Kullanim: python3 sonisik.py CIKTI KARELER [genislik] [ornek]"""
import sahne
globals().update({k: v for k, v in vars(sahne).items() if not k.startswith('__')})
sn, cs, ex = math.sin, math.cos, math.exp
def show(objs, v):
    for o in objs: o.hide_render = not v
def tree(o): return [o]+[q for c in o.children for q in tree(c)]
show([o for o in col.objects if o != camo], False)          # onceki filmlerin sahnesi kapali, yalniz kedi ve balik odunc
for l in [*L_all, *L_fish]: l.hide_render = True
fishset = [o for o in tree(fish) if o.type in ('MESH', 'CURVE')]

# ================================================================ MODELLER
# ---------------------------------------------------------------- ay (gece lambasi)
MR = 3.
SOCK = np.array([.31, -.30, 1.]); SOCK /= np.linalg.norm(SOCK)
mcr = [(np.array(c, float)/np.linalg.norm(c), r) for c, r in [((-.7, -.75, .35), .30), ((.55, -.85, -.1), .34), ((-.15, -.95, -.35), .22), ((-.55, -.6, -.6), .28), ((.75, -.5, .45), .15), ((-.12, -.9, .32), .13), ((.35, -.7, -.7), .2), ((-.95, -.2, -.1), .2), ((-.35, -.35, .9), .10), ((.9, -.4, -.5), .18)]]
def mdisp(v):
    d = v/np.linalg.norm(v, axis=1, keepdims=True); h = .010*pn(d*1.4, 1.)
    for c, r in mcr:
        a = np.arccos(np.clip(d@c, -1, 1))/r; h += np.where(a < 1.5, (.045*(np.minimum(a*a, 1)-1)+.022*np.exp(-((a-1.05)/.2)**2))*r/.25, 0)
    return d*MR*(1+h)[:, None]
m_moon, n, o = newmat('moon'); tc = n('ShaderNodeTexCoord'); nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=.9, Detail=5.0)
dist = n('ShaderNodeVectorMath', dict(operation='DISTANCE'), i0=tc.outputs[3], i1=tuple(SOCK*MR)).outputs[1]
at = n('ShaderNodeAttribute', dict(attribute_name='cr', attribute_type='GEOMETRY')).outputs[2]
wv = n('ShaderNodeValue'); wv.name = 'W'; ev = n('ShaderNodeValue'); ev.name = 'E'
msk = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=dist, i1=wv.outputs[0], i2=n.math('SUBTRACT', wv.outputs[0], 1.3)).outputs[0]
f_ = n.math('SUBTRACT', nz.outputs[0], n.math('MULTIPLY', at, .22)); ec = n.ramp(f_, [(.2, '#ff9a3c'), (.42, '#ffc266'), (.62, '#fff0b8')]); bc = n.ramp(f_, [(.2, '#8f8aa8'), (.6, '#e6dfd2')])
b = n('ShaderNodeBsdfPrincipled', Roughness=.75, i0=bc); n.set(b, 'Emission Color', ec); n.set(b, 'Emission Strength', n.math('MULTIPLY', msk, ev.outputs[0])); n.set(o, 0, b.outputs[0])
moon = sphere('moon', MR, m_moon, seg=160, noise=mdisp)
V = np.empty(len(moon.data.vertices)*3); moon.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3); dV = V/np.linalg.norm(V, axis=1, keepdims=True)
cr = np.max([1-sst(.75, 1.05, np.arccos(np.clip(dV@c, -1, 1))/r) for c, r in mcr], 0); moon.data.attributes.new('cr', 'FLOAT', 'POINT').data.foreach_set('value', cr.astype(np.float32))
def surf(x, y): d = np.array([x, y, math.sqrt(max(.05, MR**2-x*x-y*y))]); return mdisp(d[None])[0]
brass = pbr('brass', '#e0a94a', .25, Metallic=1.)
sock = empty('sock'); sock.location = SOCK*MR; sock.rotation_mode = 'QUATERNION'; sock.rotation_quaternion = Vector(SOCK).to_track_quat('Z', 'Y')
a = np.linspace(0, TAU, 40, False); tube('sk', np.c_[.17*np.cos(a), .17*np.sin(a), np.full(40, .03)], .045, brass, sock, True); tube('skb', [(0, 0, -.12), (0, 0, .02)], .15, pbr('dark', '#15131f', .6), sock)
cord = tube('cord', [(0, .3, 2.9), (0, .3, 30)], .05, pbr('cord', '#c9b28a', .6)); cap_ = sphere('mcap', .32, brass, None, (0, .3, 2.95), 32, (1, 1, .35))
MOON = [moon, cord, cap_, *[c for c in sock.children]]
# ---------------------------------------------------------------- ampuller
def bulb(name, mat):
    e = empty(name); v = lambda P: smin(ell(P, (0, 0, .155), (.082, .082, .085)), cone(P, (0, 0, .03), (0, 0, .09), .036, .05), .04)
    g = sdf(name+'g', v, (-.12, -.12, -.02), (.12, .12, .28), .008, mat, e); g.visible_shadow = False
    for k in range(4): tube(name+'s', np.c_[.036*np.cos(a), .036*np.sin(a), np.full(40, -.005+.016*k)], .010, brass, e, True)
    tube(name+'t', [(0, 0, -.035), (0, 0, .045)], .033, brass, e); return e
m_heart = glow('heart', '#ffb84a', 9); m_burn = pbr('burn', '#2c2730', .15, Coat_Weight=1.)
heart = bulb('heart', m_heart); burn = bulb('burn', m_burn)
def plight(name, color, size, parent=None, loc=(0, 0, 0)):
    l = bpy.data.lights.new(name, 'POINT'); l.color = color; l.shadow_soft_size = size; o = link(bpy.data.objects.new(name, l), parent); o.location = loc; return o
hL_ = plight('hL', (1, .62, .25), .06)
# ---------------------------------------------------------------- robot
m_body = pbr('rbody', '#2fb5ad', .28, Coat_Weight=.8); m_cream = pbr('rcream', '#fff0d6', .3, Coat_Weight=.8); m_or = pbr('ror', '#ff7a3d', .3, Coat_Weight=.7); m_scr = pbr('scr', '#0a0d1c', .08, Coat_Weight=1.); m_rub = pbr('rub', '#4a4f66', .5); m_scarf = pbr('scarf', '#ff4458', .9, Sheen_Weight=.7); m_cav = pbr('cav', '#2a1c22', .6)
def rbox(P, c, h, r): return np.linalg.norm(np.maximum(np.abs(P-np.array(c))-(np.array(h)-r), 0), axis=-1)-r+np.minimum(np.max(np.abs(P-np.array(c))-(np.array(h)-r), -1), 0)
bot = empty('bot'); bot.rotation_mode = 'QUATERNION'; rb = empty('rb', bot)       # rb: kalca kokeni
CH = np.array([0, -.165, .17])
sdf('rtorso', lambda P: np.maximum(smin(rbox(P, (0, 0, .17), (.205, .165, .19), .10), ell(P, (0, 0, .02), (.19, .15, .10)), .05), -(np.linalg.norm(P-CH, axis=-1)-.108)), (-.26, -.24, -.14), (.26, .24, .42), .0095, m_body, rb)
sdf('rcav', lambda P: np.maximum(np.linalg.norm(P-CH, axis=-1)-.112, -(np.linalg.norm(P-CH-np.array([0, -.012, 0]), axis=-1)-.106)), (-.13, -.30, .03), (.13, -.03, .31), .008, m_cav, rb).visible_shadow = False
tube('rring', CH+np.c_[.108*np.cos(a), np.full(40, -.004), .108*np.sin(a)], .017, brass, rb, True)
door = empty('door', rb); door.location = CH+np.array([-.115, -.01, 0]); sphere('rdome', .108, m_glass, door, (.115, 0, 0), 40, (1, .55, 1)); tube('rdr', np.array([.115, 0, 0])+np.c_[.106*np.cos(a), np.full(40, -.014), .106*np.sin(a)], .010, brass, door, True)
for s in (-1, 1):
    sphere('rsh', .062, m_or, rb, (s*.225, 0, .25), 28)
    for z in (.04, .32): sphere('riv', .012, brass, rb, (s*.155, -.150, z), 12)
tube('rscarf', np.c_[.135*np.cos(a), .125*np.sin(a), .385+.012*np.sin(3*a)], .050, m_scarf, rb, True); scarfT = tube('scT', [(0, 0, 0)]*16, .05, m_scarf, rb)
hd = empty('rhead', rb); hd.location = (0, 0, .40)
sdf('rhd', lambda P: np.maximum(rbox(P, (0, 0, .23), (.285, .205, .205), .115), -rbox(P, (0, -.215, .225), (.225, .045, .150), .040)), (-.33, -.27, -.01), (.33, .26, .47), .0105, m_cream, hd)
sdf('rscr', lambda P: rbox(P, (0, -.150, .225), (.222, .040, .147), .038), (-.26, -.22, .04), (.26, -.08, .41), .010, m_scr, hd)
for s in (-1, 1): tube('rear', [(s*.275, 0, .23), (s*.325, 0, .23)], .085, m_or, hd); tube('rear2', [(s*.32, 0, .23), (s*.34, 0, .23)], .045, brass, hd)
tube('neck', [(0, 0, -.06), (0, 0, .05)], .07, m_rub, hd); ant = empty('ant', hd); ant.location = (0, .02, .43)
antT = tube('antT', [(0, 0, 0)]*16, .011, brass, ant); m_antb = glow('antb', '#ff6a3d', 3); antB = sphere('antB', .036, m_antb, ant, seg=24)
# LED yuz
m_led, n, o = newmat('led'); em = n('ShaderNodeEmission', Color=lin('#6ff0ff'), Strength=4.); n.set(o, 0, em.outputs[0])
YF = -.196; eyO, eyA, eyH = {}, {}, {}
def heartmesh(R):
    def fn(P):
        x, z = np.abs(P[..., 0])/R, P[..., 2]/R; d = np.minimum(np.hypot(x-.42, z-.30)-.50, np.maximum((x+(-z-.92)*.92)*.72, np.maximum(z-.30, -9*0-x-9))); return np.maximum(d*R, np.abs(P[..., 1])-.006)
    return fn
for s in (-1, 1):
    eyO[s] = sphere('eyO', 1, m_led, hd, seg=32); eyA[s] = tube('eyA', [(0, 0, 0)]*14, .013, m_led, hd); eyH[s] = sdf('eyH', heartmesh(.058), (-.075, -.02, -.075), (.075, .02, .075), .004, m_led, hd)
rmo = tube('rmo', [(0, 0, 0)]*14, .0085, m_led, hd)
armR = {s: tube('rarm', [(0, 0, 0)]*16, .036, m_rub, rb) for s in (-1, 1)}; hnd = {}
for s in (-1, 1):
    h = empty('hnd', rb); hnd[s] = h; sphere('palm', .056, m_or, h, seg=28); tube('wr', [(0, 0, 0), (0, .05, 0)], .042, brass, h)
    for dx, dz in ((-.036, .012), (.036, .012), (0, -.036)): sphere('fing', .024, m_or, h, (dx, -.052, dz), 18, (1, 1.7, 1))
legR = {s: tube('rleg', [(0, 0, 0)]*10, .040, m_rub, bot) for s in (-1, 1)}; boot = {}
for s in (-1, 1):
    boot[s] = empty('rboot', bot); sdf('rbt', lambda P: np.maximum(smin(ell(P, (0, -.045, .055), (.080, .125, .070)), cone(P, (0, .01, .06), (0, .01, .12), .062, .058), .03), -P[..., 2]), (-.11, -.20, -.02), (.11, .10, .20), .0085, m_or, boot[s]); tube('rbc', [(0, .01, .150), (0, .01, .170)], .062, m_cream, boot[s])
BOT = tree(bot)
bstar = empty('bstar'); starmesh('bst', .098, m_star, bstar, .5)      # kedinin hediyesi
for x in (-.021, .021): sphere('bse', .0085, m_line, bstar, (x, -.052, .006), 12, (1, .5, 1.5))
tube('bsm', [(-.013, -.053, -.013), (0, -.054, -.020), (.013, -.053, -.013)], .0027, m_line, bstar)
BST = list(bstar.children)
for q in BST: q.visible_shadow = False
sL_ = plight('sL', (1, .70, .28), .06)
cloth = sphere('cloth', 1, pbr('cloth', '#8fe3ff', .9, Sheen_Weight=.5), None, seg=24, noise=lambda v: v*np.array([.11, .075, .03])*(1+.18*pn(v*2.3, 3.))[:, None])
spk = [link(bpy.data.objects.new('spk', (sm if k % 2 else ssp).data)) for k in range(26)]; spd = rng.normal(0, 1, (26, 3)); spd /= np.linalg.norm(spd, axis=1, keepdims=True); spv = rng.uniform(.6, 1.4, 26)

# ---------------------------------------------------------------- oda
ROOM = []
def rm(o): ROOM.append(o); return o
m_wall, n, o = newmat('swall'); g = n('ShaderNodeNewGeometry'); s_ = n('ShaderNodeSeparateXYZ', i0=g.outputs[0]); mr = n('ShaderNodeMapRange', i0=s_.outputs[2], i1=-26., i2=20.)
nz = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=.09, Detail=4.0, Distortion=.8); c = n.ramp(n.math('ADD', mr.outputs[0], n.math('MULTIPLY', n.math('SUBTRACT', nz.outputs[0], .5), .55)), [(.05, '#5b3fa8'), (.4, '#35308f'), (.7, '#1d2168'), (1, '#11163f')])
b = n('ShaderNodeBsdfPrincipled', Roughness=.95, i0=c); n.set(b, 'Emission Color', c); n.set(b, 'Emission Strength', .16); b.name = 'B'; n.set(o, 0, b.outputs[0])
WC, WR = np.array([7.6, 25, 7.5]), 5.6
v = [WC+r_*np.array([cs(TAU*j/96), 0, sn(TAU*j/96)]) for r_ in (WR, 140.) for j in range(96)]; rm(mesh('swall', v, [(j, (j+1) % 96, 96+(j+1) % 96, 96+j) for j in range(96)], m_wall, smooth=False))
m_frame = pbr('sframe', '#f7e6c9', .4, Coat_Weight=.4); a = np.linspace(0, TAU, 96, False)
rm(tube('swf', WC+np.c_[WR*np.cos(a), np.full(96, -.2), WR*np.sin(a)], .45, m_frame, None, True)); rm(tube('swh', WC+np.array([(-WR, 0, 0), (WR, 0, 0)]), .18, m_frame)); rm(tube('swv', WC+np.array([(0, 0, -WR), (0, 0, WR)]), .18, m_frame))
m_stk = glow('stk', '#c9ffb0', 1.6); stk_ = []                          # karanlikta parlayan cikartma yildizlar
stmesh = starmesh('stkm', 1, m_stk, None, .2); stmesh.hide_render = True
for k in range(95):
    x, z = rng.uniform(-24, 24), rng.uniform(-14, 26)
    if math.hypot(x-WC[0], z-WC[2]) < WR+1.3: continue
    q = rm(link(bpy.data.objects.new('stk', stmesh.data))); q.location = (x, 24.7, z); q.rotation_euler = (0, rng.uniform(0, 1.2), 0); stk_.append((q, rng.choice([.16, .22, .30, .52], p=[.35, .35, .2, .1])))
    q.scale = (stk_[-1][1],)*3
plug = mesh('plug', [WC+7.*np.array([cs(TAU*j/48), 0, sn(TAU*j/48)])-np.array([0, .3, 0]) for j in range(48)], [tuple(range(48))], m_wall, smooth=False); BG_ = list(ROOM)   # duvar tikaci: pencere finale kadar gizli
BG0 = [o for o in BG_ if not o.name.startswith('sw') or o.name.startswith('swall')]
# yatak: yastik, baslik, kirkyama yorgan
BX = 2.5
rm(sdf('pil', lambda P: smin(ell(P, (0, 0, 0), (7.6, 2.0, 4.6)), rbox(P, (0, 0, 0), (7.4, 1.5, 4.2), 1.4), .6)-.12*np.sin(P[..., 0]*1.3)*np.cos(P[..., 2]*1.1), (-9, -3, -6), (9, 3, 6), .16, pbr('pil', '#fff3e2', .9, Sheen_Weight=.5))).location = (BX, 13, -13.8)
m_wd = pbr('bedw', '#a8623a', .4, Coat_Weight=.5)
v = [(BX-10.5, 16, -30), (BX-10.5, 16, -10)]+[(BX+10.5*cs(t), 16, -10+3.6*sn(t)) for t in np.linspace(math.pi, 0, 30)]+[(BX+10.5, 16, -30)]; q = rm(mesh('hb', v, [tuple(range(len(v)))], m_wd, smooth=False)); md = q.modifiers.new('s', 'SOLIDIFY'); md.thickness = 1.2; md = q.modifiers.new('b', 'BEVEL'); md.width = .4; md.segments = 4
for s in (-1, 1): rm(tube('hbp', [(BX+s*10.7, 15.4, -30), (BX+s*10.7, 15.4, -8.6)], .8, m_wd)); rm(sphere('hbk', 1.25, brass, None, (BX+s*10.7, 15.4, -7.8), 32))
quilt = [pbr('q', c, .95, Sheen_Weight=.6) for c in ('#ff6f7d', '#ffc857', '#48bfb3', '#6f7be0', '#fff0dc')]; QN = 150; xs = np.linspace(-13, 13, QN); ys = np.linspace(-17, 4.5, QN); X, Y = np.meshgrid(xs, ys, indexing='ij'); CE = 2.9
puf = (np.abs(np.sin(math.pi*X/CE))*np.abs(np.sin(math.pi*Y/CE)))**.45
Z = -20.6+2.0*np.exp(-(X/5.5)**2)+.55*puf-9*sst(8.5, 13, np.abs(X))+.35*np.sin(X*.8+Y*.5)*np.sin(Y*.7)+1.0*np.exp(-((Y-4.2)/.9)**2)
q = mesh('quilt', np.stack([X+BX, Y, Z], -1).reshape(-1, 3), [(i*QN+j, (i+1)*QN+j, (i+1)*QN+j+1, i*QN+j+1) for i in range(QN-1) for j in range(QN-1)], quilt[0]); rm(q); qlt = q
for m in quilt[1:]: q.data.materials.append(m)
ci = np.array([[(int((xs[i]+100*CE)//CE)*2+int((ys[j]+100*CE)//CE)*3) % 5 for j in range(QN-1)] for i in range(QN-1)]).ravel(); q.data.polygons.foreach_set('material_index', ci.astype(np.int32))
# komodin + akvaryum (onceki filmin baligi) + yildiz kavanozu
BC = np.array([-8.0, 6, -14.4]); BR = 2.9
rm(sdf('nst', lambda P: rbox(P, (0, 0, 0), (4.4, 3.6, 5.), .5), (-5, -4.2, -5.6), (5, 4.2, 5.6), .2, m_wd)).location = (-8.4, 6, -22.2)
v, F_ = [], []
for i in range(31):
    th = .62+(math.pi-.62-.5)*i/30
    for j in range(64): v.append(BC+BR*np.array([sn(th)*cs(TAU*j/64), sn(th)*sn(TAU*j/64), cs(th)]))
for i in range(30):
    for j in range(64): F_.append((i*64+j, (i+1)*64+j, (i+1)*64+(j+1) % 64, i*64+(j+1) % 64))
rm(mesh('sbowl', v, F_, m_glass)); r_ = BR*sn(.62); rm(tube('sbr', BC+np.c_[r_*np.cos(a), r_*np.sin(a), np.full(96, BR*cs(.62))], .09, m_glass, None, True))
gs = [sphere('sgs', .2, pbr('g', c, .4, Coat_Weight=.4), seg=12) for c in ('#ff7eb0', '#4fd8d0', '#ffd15a', '#9a7bff')]; show(gs, False)
for k in range(230):
    z = rng.uniform(-2.45, -1.75); R_ = math.sqrt(BR**2-z*z)-.2; u = math.sqrt(rng.uniform(0, 1))*R_; t = rng.uniform(0, TAU); q = rm(link(bpy.data.objects.new('sg', gs[k % 4].data))); q.location = BC+np.array([u*cs(t), u*sn(t), z])
# DEV KEDI: odunc kafa + gece takkesi
G = {}; m_eye2 = m_eye.copy(); GS = 16.; CAT = []
def dup(o, parent):
    q = o.copy(); q.hide_render = False
    if o == smile: q.data = o.data.copy()
    if o in eye.values(): q.data = o.data.copy(); q.data.materials[0] = m_eye2
    col.objects.link(q); q.parent = parent; q.matrix_parent_inverse = o.matrix_parent_inverse.copy(); G[o] = q; CAT.append(q)
    for c_ in list(o.children): dup(c_, q)
gcat = empty('gcat'); gcat.scale = (GS,)*3; ghead = empty('ghead', gcat); dup(head, ghead)
m_cap3 = pbr('ncap', '#4a63d8', .95, Sheen_Weight=.7); m_pom = pbr('pom', '#fff6e6', .95, Sheen_Weight=.7)
cp = bez([(0, .03, .46), (.0, .06, .74), (.17, .06, .80), (.30, .02, .56)], 40); CAT.append(tube('ncap', cp, .162*(1-np.linspace(0, 1, 40)**1.25)+.022, m_cap3, ghead))
CAT.append(tube('nband', np.c_[.158*np.cos(a), .03+.158*np.sin(a), .505-.02*np.cos(2*a)], .034, m_pom, ghead, True)); CAT.append(sphere('npom', .058, m_pom, ghead, (.305, .02, .53), 32, noise=lambda v: v*(1+.09*np.sin(v[:, 0]*190)*np.sin(v[:, 1]*170)*np.sin(v[:, 2]*180))[:, None]))
LASH = {}
for s, e in zip((-1, 1), E_):
    t = np.linspace(-.85, .85, 20); LASH[s] = tube('lash', np.c_[e[0]+ER*1.10*np.sin(t)*np.cos(.25), e[1]-ER*1.10*np.cos(t)*.97, e[2]-ER*(.28+.22*np.cos(t))], .0068*np.cos(t*.9)+.001, m_line, ghead); CAT.append(LASH[s])
gb = sdf('gbody', lambda P: smin(ell(P, (0, .06, -.36), (.33, .28, .48)), ell(P, (0, .02, .02), (.24, .21, .2)), .1), (-.5, -.4, -.95), (.5, .5, .3), .02, m_skin, gcat); CAT.append(gb)
CAT.append(fur(gb, 16000, .06, .0025, lambda P: mixc(CR, mixc(np.tile(OR, (len(P), 1)), DK, sst(.3, .7, np.sin(P[:, 2]*30))*(np.abs(P[:, 0]) > .17)), sst(.10, .2, np.abs(P[:, 0]))), lambda P, Nn: (P[:, 1] < .1) & (P[:, 2] > -.6), (0, -.1, -.8), mat=m_fur))
def paw(P):
    d = smin(ell(P, (0, 0, 0), (.115, .15, .085)), cone(P, (0, .05, .0), (0, .55, -.04), .085, .13), .04)
    for x_, y_ in ((-.055, -.10), (0, -.115), (.055, -.10)): d = smin(d, ell(P, (x_, y_, -.01), (.05, .06, .06)), .02)
    return d
PAW = {}
for s in (-1, 1):
    g_ = sdf('gpaw', paw, (-.25, -.25, -.2), (.25, .72, .2), .012, m_skin); PAW[s] = g_; g_.scale = (GS,)*3; g_.rotation_mode = 'XYZ'
    fur(g_, 15000, .032, .0016, lambda P: mixc(CR, mixc(np.tile(OR, (len(P), 1)), DK, sst(.3, .7, np.sin(P[:, 1]*34))*(P[:, 1] > .14)), sst(-.02, .08, P[:, 1])), None, (0, -.5, -.3), mat=m_fur)
# penceredeki dev goz (dost)
m_feye2 = m_feye.copy(); we = empty('we'); we.location = (WC[0], 33, WC[2]); web = sphere('web', 6.0, m_feye2, we, seg=80); wel = halfsphere('wel', 6.35, m_flid, we); welb = halfsphere('welb', 6.35, m_flid, we)
weh = sphere('weh', .9, m_hl, we, (-2.1, -5.3, 2.3), 20, (1, .4, 1.1)); WE = [web, wel, welb, weh, mesh('wskin', [(-20, 37, -20), (40, 37, -20), (40, 37, 40), (-20, 37, 40)], [(0, 1, 2, 3)], m_flid)]
# isiklar
def ar(*p): q = area(*p); return q
moonB = ar('moonB', (13, -9, 14), (0, 0, 2.5), 6, 900, (.42, .56, 1)); moonR = ar('moonR', (-9, 7, 9), (0, 0, 3), 5, 1100, (.55, .42, 1)); front = ar('front', (-5, -13, 7), (0, 0, 3), 6, 420, (1, .84, .7))
rwin = ar('rwin', (17, 2, 6), (BX, 5, -14), 9, 5200, (.45, .58, 1)); rfill = ar('rfill', (-12, -26, 2), (BX, 5, -14), 14, 5200, (1, .72, .46)); mfill = plight('mfill', (1, .72, .38), 2.4); mfill.location = (0, -2.4, -6.2)
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'AUTO' if m == m_moon else 'NONE'
    except Exception: pass
scn.world.node_tree.nodes['BG'].inputs[1].default_value = .05

# ================================================================ KUKLA KONTROLU
def Mbot(p):
    """robotun dunya matrisi: ay yuzeyinde (x,y) + bakis acisi"""
    q = surf(*p['at']); nrm = Vector(q).normalized().lerp(Vector((0, 0, 1)), p.get('upr', .35)).normalized()
    return Matrix.Translation(Vector(q)+nrm*(p.get('hop', 0.)-.02)) @ Vector((0, 0, 1)).rotation_difference(nrm).to_matrix().to_4x4() @ Matrix.Rotation(p['yaw'], 4, 'Z')
def Mrb(p): return Matrix.Translation((p.get('sx', 0), 0, p['h'])) @ Matrix.Rotation(p['lean'], 4, 'X') @ Matrix.Rotation(p['roll'], 4, 'Y')
BD = dict(at=(-.35, -.55), yaw=0., h=.24, lean=0., roll=0., hp=0., hy=0., hr=0., L=(-.33, -.10, .02), R=(.33, -.10, .02), Lw=None, Rw=None, fL=(-.10, 0, 0), fR=(.10, 0, 0), toe=0., eye='o', es=(1., 1.), gx=0., gz=0., tilt=0., mc=.5, mw=1., led=4., gold=0., ant=0., door=0., show=True, scarf=0.)
def robot(f, **k):
    p = {**BD, **k}; M = Mbot(p); Mb = Mrb(p); bot.location, bot.rotation_quaternion, _ = M.decompose(); rb.location = Mb.to_translation(); rb.rotation_euler = Mb.to_euler()
    hd.rotation_euler = (p['hp'], p['hr'], p['hy']); W = M @ Mb; Wi = W.inverted(); W_ = {}
    for s, h, hw in ((-1, p['L'], p['Lw']), (1, p['R'], p['Rw'])):
        h = np.array(Wi @ Vector(hw)) if hw is not None else np.array(h, float); sh_ = np.array([s*.235, 0, .25]); v = h-sh_; d = np.linalg.norm(v)
        if d > .50: h = sh_+v/d*.50; d = .50
        el = (sh_+h)/2+np.array([s*.6, .25, -.5])*max(0, .50-d)*.75; settube(armR[s], bez([sh_, el, el, h], 16), .034); hnd[s].location = h
        dr = Vector(h-el*.6-sh_*.4); hnd[s].rotation_mode = 'QUATERNION'; hnd[s].rotation_quaternion = (-dr).to_track_quat('Y', 'Z') if dr.length > 1e-4 else Matrix.Identity(3).to_quaternion(); W_[s] = W @ Vector(h)
    for s, ft in ((-1, p['fL']), (1, p['fR'])):
        hp_ = np.array(Mb @ Vector((s*.10, 0, -.02))); ft = np.array(ft, float); kn = (hp_+ft)/2+np.array([0, -.10, .10])*(1 if p['toe'] == 0 else .3)*max(0, 1-np.linalg.norm(hp_-ft-np.array([0, 0, .1]))/.3); an = ft+(np.array([0, .10, .02]) if p['toe'] else np.array([0, .01, .12])); settube(legR[s], bez([hp_, kn, kn, an], 10), .040); boot[s].location = ft; boot[s].rotation_euler = (-p['toe'], 0, 0)
    es, ty = p['es'], p['eye']; led = p['led']; em_ = [q for q in m_led.node_tree.nodes if q.type == 'EMISSION'][0]; em_.inputs[1].default_value = max(led, .02); c0, c1 = rgb('#6ff0ff'), rgb('#ffc94a'); em_.inputs[0].default_value = (*(c0*(1-p['gold'])+c1*p['gold']), 1)
    vis = p['show']; show([o for o in BOT if o.type != 'EMPTY'], vis)
    for s in (-1, 1):
        x, z = s*.098+p['gx']*.035, .245+p['gz']*.035
        eyO[s].hide_render = not (vis and ty == 'o' and led > .05); eyA[s].hide_render = not (vis and ty == 'a' and led > .05); eyH[s].hide_render = not (vis and ty == 'h' and led > .05)
        eyO[s].location = (x, YF, z); eyO[s].scale = (.040*es[0], .008, max(.006, .058*es[1])); eyO[s].rotation_euler = (0, s*p['tilt'], 0); eyH[s].location = (x, YF, z); eyH[s].scale = (es[0],)*3
        t = np.linspace(-1, 1, 14); settube(eyA[s], np.c_[x+t*.048, np.full(14, YF), z-.012+.040*(1-t**2)], .0125)
    t = np.linspace(-1, 1, 14); settube(rmo, np.c_[p['gx']*.03+t*.040*p['mw'], np.full(14, YF), .150+p['gz']*.02-.028*p['mc']*(1-t**2)+.012*p['mc']], .0078); rmo.hide_render = not (vis and led > .05)
    w = p['ant']; t = np.linspace(0, 1, 16); wob = .05*sn(f*.9)*(led > .05); settube(antT, np.c_[wob*t**2+w*.14*t**1.5, np.zeros(16), .16*t-.22*abs(w)*t**2.5], .010); antB.location = (wob+w*.14, 0, .16-.22*abs(w)+.02); setglow(m_antb, 2.6*min(1, led/3))
    t = np.linspace(0, 1, 16); settube(scarfT, np.c_[.10+.10*t+.03*np.sin(f*.12+t*3)*t+p['scarf']*.2*t, .10+.13*t, .37-.24*t+.03*np.sin(f*.17+t*4)*t], np.linspace(.040, .052, 16)); door.rotation_euler = (0, 0, -p['door']*2.1)
    return W, W_
def chest(W): return W @ Vector(CH+np.array([0, .02, -.085])), W.to_quaternion()
def put(o, loc, quat, sc=1.): o.rotation_mode = 'QUATERNION'; o.location = loc; o.rotation_quaternion = quat; o.scale = (sc,)*3
def moonlight(E, W=20.): q = m_moon.node_tree.nodes; q['E'].outputs[0].default_value = E; q['W'].outputs[0].default_value = W
def gcatpose(loc, rot=(0, 0, 0), hrot=(0, 0, 0), gx=0., gz=0., pup=.45, lidv=.1, mo=0., earf=0., mw=1., em=.15):
    gcat.location = loc; gcat.rotation_euler = rot; ghead.rotation_euler = hrot
    for s in (-1, 1):
        G[eye[s]].rotation_euler = (-gz*.55, 0, gx*.55); G[lid[s]].rotation_euler = (-1.12+lidv*2, s*.1*(1-lidv), 0); G[lidb[s]].rotation_euler = (math.pi+1.2-.62*lidv, 0, 0); G[ear[s]].rotation_euler = (-.12-.3*max(earf, 0), s*(.42+.75*earf), -s*.25)
    e = m_eye2.node_tree.nodes; e['pupil'].outputs[0].default_value = pup; e['iris'].outputs[0].default_value = .8; e['B'].inputs['Emission Strength'].default_value = em
    t = np.linspace(-1, 1, 21); settube(G[smile], np.c_[t*.082*mw, -.301+.030*t**2, .198-.020*(1-(2*np.abs(t)-1)**2)*mw+.016*t**2*mw], .0062)
    show([G[mouth], G[tong]], mo > .04); show([G[h] for h in hls], lidv < .5)
    if mo > .04: G[mouth].scale = (.059, .052, .058*mo); G[mouth].location = (0, -.254, .190-.05*mo); G[tong].scale = (.040, .040, .026*mo); G[tong].location = (0, -.272, .168-.062*mo)
def pawpose(s, loc, rot, vis=True): PAW[s].location = loc; PAW[s].rotation_euler = rot; show(tree(PAW[s]), vis)

# ================================================================ ANIMASYON
CUT3 = (84, 140, 208, 272, 352, 430, 520, 590, 690); END = 800
def pose(f):
    sh = sum(f > c for c in CUT3)+1; k_ = lambda *k: float(K(f, *k)); bl = lambda c, w=3.: max(0, 1-abs(f-c)/w)
    ml, wave, room, dark = 1.25, 20., False, 0.; heartE, starOn = 1., False; showburn = False; hp = hq = None; bp = bq = None; catv = False; clothp = None; dim = 1.; spark = None; Sq = sock.rotation_quaternion.copy(); Sp = Vector(SOCK*MR)
    show(CAT, False); show([q for s in (-1, 1) for q in tree(PAW[s])], False)
    blink = lambda c: 1-.92*bl(c)
    flick = lambda: 1.
    if sh == 1:       # ayi parlatan neseli robot
        g = f-1; x = k_((1, -1.25), (40, -.28), (84, -.28)); walk = k_((36, 1), (42, 0)); ph = g*.62; st = sn(ph)
        sw = sn(g*.75)*k_((42, 0), (48, 1)); fl = 1-.65*bl(72, 2)-.8*bl(78, 2.5); ml = .85*fl
        up = k_((74, 0), (82, 1))
        W, H = robot(f, at=(x, -.75), yaw=.95*walk+.30*(1-walk), h=.24+.022*abs(sn(ph))*walk-.05*k_((40, 0), (48, 1), (74, 1), (80, 0)), lean=.08*walk+.30*k_((40, 0), (48, 1), (74, 1), (80, 0)), roll=.06*st*walk, hr=.10*sn(ph)*walk+.10*sw*(1-up), hp=-.05+.12*k_((40, 0), (48, 1))*(1-up), hy=-.75*walk*k_((14, 0), (22, 1), (34, 1), (40, 0))-.2*(1-walk)*up,
                     fL=(-.10, -.11*st*walk, .07*max(0, cs(ph))*walk), fR=(.10, .11*st*walk, .07*max(0, -cs(ph))*walk), L=(-.34, -.10+.10*st*walk, .04), R=(.30+.13*sw, -.30, .08-.13*k_((40, 0), (48, 1), (74, 1), (80, 0))), eye='a' if f < 73 else 'o', es=(1.05, 1.15), mc=1. if f < 73 else .0, mw=1. if f < 73 else .5)
        clothp = H[1]; u = g/83; camera((-.5+.4*u, -10.2+1.3*u, 4.3-.1*u), (-.15, 0, 3.05+.15*u), 34, 9.5-1.2*u, 1.6)
    elif sh == 2:     # titreyen isik, karanlik
        off = f >= 121; fl = 1. if f < 96 else (.25 if f in (97, 98, 104, 105, 106, 112, 113, 116) else (.8 if f < 121 else 0.)); ml = .85*fl
        if off: ml = max(0, .35*(1-(f-121)/6))
        j = -.03*(f in (97, 104, 112))
        W, H = robot(f, at=(-.28, -.75), yaw=.12, h=.24+j+.05*ex(-((f-121)/2.5)**2), hp=k_((86, .12), (92, .30), (110, .30), (118, .05), (126, .05), (134, .22)), hy=k_((88, 0), (94, .35), (108, -.3), (118, 0)), eye='o', es=(1.05+.15*off, (1.05+.25*off)*blink(131)), gz=k_((86, -.3), (94, -.8), (118, 0), (134, -.5)), gx=k_((88, 0), (94, .6), (108, -.6), (118, 0)), mc=-.6*(f > 96), mw=.7, L=(-.27, -.20, .10+.12*off), R=(.27, -.20, .10+.12*off), ant=.25*off)
        camera((.1, -5.0+.004*(f-85), 4.15), (-.25, 0, 3.72), 31, 4.35, 1.8)
    elif sh == 3:     # yanmis ampul
        ml = 0.; pull = k_((146, 0), (158, 1)); look = k_((158, 0), (170, 1)); shk = sn(f*1.5)*k_((172, 0), (175, 1), (188, 1), (191, 0)); sad = k_((190, 0), (200, 1))
        P0 = Sp+Vector(SOCK)*.02; Hw = P0.lerp(Vector((.44, -1.32, 3.62)), pull); Hw = Hw+Vector((.055*shk, 0, .02*shk))
        W, H = robot(f, at=(.10, -.62), yaw=.62-.30*look, h=.24-.09*(1-pull)-.03*sad, lean=.34*(1-pull)+.08*sad, hp=k_((141, .35), (156, .3), (168, .0), (190, .0), (200, .42)), hy=.55-.25*look, Rw=Hw-Vector((0, .0, .05)), L=(-.30, -.16, .06), eye='o', es=(1, (1.05-.25*sad)*blink(166)), tilt=.42*sad, gx=.5, gz=k_((141, -.5), (160, .2), (190, .2), (200, -.6)), mc=-.2-.8*sad, mw=.7, ant=.25+.5*sad)
        showburn = True; bp, bq = H[1]+Vector((0, -.03, .055)), Matrix.Rotation(.25+.30*shk, 3, 'Y').to_quaternion() @ Matrix.Rotation(.15, 3, 'X').to_quaternion()
        camera((1.0-.002*(f-141), -5.5, 4.25), (.18, 0, 3.52), 33, 4.75, 1.8)
    elif sh == 4:     # asagidaki korkmus gozler
        ml = 0.; catv = True; room = True; dark = 1.; tr = sn(f*2.4)*.05; peek = k_((211, 0), (222, 1))
        W, H = robot(f, at=(.05+.15*peek, -.8-1.05*peek), yaw=.12, h=.24-.07*peek, lean=.30*peek, hp=.30*peek, hy=.1, eye='o', es=(1.1, 1.1*blink(240)), mc=-.4, L=(-.28, -.18, .05), R=(.30, -.20, .10), ant=.3, upr=.5)
        gcatpose((.5+.6*tr, 6.0, -12.6+tr*.5), hrot=(-.34, .04*sn(f*.1), .0), pup=k_((226, .22), (250, .40)), lidv=max(k_((218, 1.), (225, .04)), bl(234, 3), bl(256, 3.)), earf=.75, gx=-.02, gz=.75, mw=.6, em=k_((216, .0), (226, .34)))
        u = (f-209)/63; camera((-.1, -19.5+.8*u, -1.2), (.0, 0, -2.5-.35*u), 40, 19.5, 6.)
    elif sh == 5:     # karar: kendi kalbi
        ml = 0.; dn = k_((280, 0), (290, 1)); tch = k_((292, 0), (302, 1)); dec = k_((312, 0), (318, 1)); op = k_((318, 0), (326, 1)); out = k_((330, 0), (344, 1)); tw = sn(f*1.3)*k_((326, 0), (329, 1), (334, 0))
        W0 = Mbot({**BD, 'at': (-.1, -.75), 'yaw': .10}) @ Mrb({**BD}); C, Q = chest(W0); T = C.lerp(W0 @ Vector((.14, -.40, .13)), out)
        W, H = robot(f, at=(-.1, -.75), yaw=.10, hp=k_((274, .30), (284, .25), (290, .40), (308, .40), (314, .0), (322, .0), (330, .42), (342, .20)), hy=k_((274, .5), (284, .45), (292, 0)), eye='a' if 312 <= f < 322 else 'o', es=(1.05, 1.05*blink(288)*blink(306)), tilt=.40*(1-dec), gx=k_((274, .8), (284, .8), (292, 0)), gz=k_((274, -.4), (292, -.8), (312, -.6), (330, -.8)), mc=-.5+1.2*dec, mw=.75, led=4-1.7*out, ant=.5-.25*dec+.35*out,
                     Lw=(W0 @ Vector((-.09-.10*op, -.27, .17+.02*op))) if f > 291 else None, L=(-.29, -.16, .05), Rw=(T+Vector((.02, -.05, .06))) if f > 322 else None, R=(.30, -.16, .05), door=op)
        if f > 291 and tch < 1: robot_ = H
        hp, hq = T, Q @ Matrix.Rotation(tw*.5, 3, 'Z').to_quaternion(); heartE = 1+.25*sn(f*.42)*(1-out)+.35*out
        camera((-.05+.0012*(f-273), -4.25+.005*(f-273), 3.98), (-.08, 0, 3.66), 30, 3.45, 1.7)
    elif sh == 6:     # kalp aya takilir, ay uyanir, robot soner
        ins = k_((356, 0), (368, 1)); tw = k_((368, 0), (386, 1)); on = k_((388, 0), (392, 1)); ml = .85*on*(1-.25*bl(390, 1.5)); wave = k_((388, .2), (418, 9.)); slp = k_((400, 0), (418, 1)); die = k_((394, 0), (416, 1)); sit = k_((398, 0), (412, 1))
        st_ = Sp+Vector(SOCK)*.42+Vector((-.25, -.1, .25)); T = st_.lerp(Sp+Vector(SOCK)*.02, ins); Hw = T+Vector(SOCK)*.17+Vector((-.03, -.04, .03))
        away = k_((388, 0), (396, 1)); rest_ = Vector((.55, -1.05, 3.05))
        W, H = robot(f, at=(.32-.42*sit, -.62), yaw=.62-.35*sit, h=.17+.05*away*(1-sit)-.075*sit, lean=.32*(1-away)+.20*slp, roll=-.06*slp, hp=k_((353, .32), (386, .32), (394, .10), (402, .10), (418, .55)), hr=.16*slp, hy=.5-.45*sit, eye='o' if f < 391 or f > 403 else 'a', es=(1., max(.12, 1.-.88*k_((403, 0), (414, 1)))), gx=.4*(1-sit), gz=-.5+.7*away, mc=.5, mw=.8, led=2.3*(1-die)**1.3, ant=.6+.4*slp, door=1.,
                     Rw=Hw.lerp(rest_, away) if away < .99 else None, R=(.27, -.18, -.02), L=(-.28, -.16, .02-.04*sit), fL=(-.14, -.30*sit, .05*sit), fR=(.14, -.30*sit, .05*sit), toe=1.15*sit)
        hp, hq = T, Sq @ Matrix.Rotation(tw*7, 3, 'Z').to_quaternion(); heartE = 1.35
        camera((.75-.002*(f-353), -5.4, 4.05), (.36, 0, 3.30), 34, 4.6, 1.8)
    else:
        room = True; catv = True; hp, hq = Sp+Vector(SOCK)*.02, Sq; ml = .80 if sh in (8, 9) else (.85+.35*k_((440, 0), (480, 1)) if sh == 7 else 1.2); heartE = 1.35; br = sn(TAU*f/72)
        slump = dict(at=(-.14, -.62), yaw=.27, h=.095, lean=.20, roll=-.06, hp=.55, hr=.16, hy=.05, led=0., ant=1., door=1., R=(.27, -.18, -.02), L=(-.28, -.16, -.02), fL=(-.14, -.30, .05), fR=(.14, -.30, .05), toe=1.15, mc=.3)
        CL = np.array([BX, 6.6, -18.9])
        if sh == 7:   # gercek boyut: ay bir gece lambasi
            g = f-430; robot(f, **slump); u = k_((436, 0), (482, 1)); v_ = u; calm = k_((474, 0), (496, 1))
            gcatpose(CL+np.array([0, 0, .12*br]), hrot=(-.30-.06*calm, .06*calm, -.10), gx=-.30, gz=.55, pup=k_((470, .30), (490, .62)), lidv=max(.06, bl(478), bl(484), .24*k_((500, 0), (514, 1))), earf=.7*(1-calm), mw=.7+.75*calm)
            pawpose(-1, (BX-4.0, 3.2, -17.3+.1*br), (.35, 0, .12)); pawpose(1, (BX+4.2, 3.2, -17.3+.1*br), (.35, 0, -.12))
            D = 5.2**(1-u)*46**u; w = min(1, (D-5.2)/40.8); camera((.7*(1-w), -D, 4.0*(1-w)-5.6*w), (.05+.35*w, 0, 3.35*(1-w)-7.4*w), 34+5*w, D-.6*(1-w)+3*w, 1.9+26*u)
        elif sh == 8: # kedi robotu fark eder
            robot(f, **slump); r = k_((522, 0), (546, 1)); idea = k_((566, 0), (572, 1))
            gcatpose((1.0+.9*k_((572, 0), (590, 1)), 17.0, -11.5+10.2*r+.08*br-1.2*k_((576, 0), (590, 1))), hrot=(.12, k_((548, 0), (558, .20), (566, .20), (572, -.04)), .10*sn(f*.05)+.45*k_((572, 0), (584, 1))), gx=k_((540, -.25), (570, -.25), (578, .7)), gz=k_((540, -.15), (570, -.18), (578, -.4)), pup=k_((530, .5), (552, .62), (566, .60), (572, .72)), lidv=max(.06, bl(550), bl(561)), earf=k_((544, 0), (554, .55), (566, .55), (572, -.25)), mo=.5*idea*(1-k_((580, 0), (586, 1))), mw=.75+.4*idea)
            camera((-.35+.004*(f-520), -8.6, 4.15), (.35, 0, 4.0), 41, k_((526, 7.9), (546, 19.)), 2.6)
        elif sh == 9: # yildiz kalp
            come = k_((594, 0), (622, 1)); go = k_((632, 0), (650, 1)); al = f >= 636; boot_ = k_((638, 0), (644, 1), (646, .1), (649, 1)); up = k_((646, 0), (660, 1)); lk = k_((664, 0), (672, 1)); joy = k_((672, 0), (678, 1))
            p = {**slump}; mixv = lambda a_, b_, t: tuple(np.array(a_)*(1-t)+np.array(b_)*t)
            p.update(hp=.55*(1-up)+.05*up-.28*lk, hr=.16*(1-up), hy=.05-.0*lk, lean=.20*(1-up), roll=-.06*(1-up)+.06*sn(f*.7)*joy, led=4.*boot_*al, gold=1., ant=1-up, door=1-k_((632, 0), (638, 1)), eye='o' if f < 653 else ('a' if f < 664 else ('h' if f >= 674 else 'o')), es=(1.05+.12*sn(f*.8)*joy, 1.1*(blink(650) if f < 660 else 1)), gz=.8*lk*(1-joy), gx=.3*lk*(1-joy), mc=1., mw=.9+.3*joy, L=mixv(slump['L'], (-.36, -.16, .34+.05*sn(f*.7)), joy) if joy > 0 else mixv(slump['L'], (-.10, -.27, .12), k_((652, 0), (660, 1), (664, 1), (672, 0))), R=mixv(slump['R'], (.36, -.16, .34+.05*sn(f*.7+1)), joy) if joy > 0 else slump['R'])
            W, H = robot(f, **p); tgt = W @ Vector(CH+np.array([0, .035, 0])); st_ = tgt+Vector((1.9, -.9, 1.9)); mid = tgt+Vector((.25, -.42, .22)); T = st_.lerp(mid, come); T = T.lerp(tgt, k_((620, 0), (632, 1))); starOn = True
            put(bstar, T, W.to_quaternion(), 1.+.25*ex(-((f-636)/3.)**2)); lift = Vector((2.6, -.4, 3.0))*go
            dp = Vector((-.62, -.10, -.78)).normalized(); pawpose(1, T-dp*1.02+Vector((0, .06, 0))+lift, dp.to_track_quat('-Y', 'Z').to_euler()); pp = PAW[1]; pp.scale = (5.4,)*3
            gcatpose((1.2, 18.5, -1.7+.08*br), hrot=(.15, .06*sn(f*.06), .05), gx=-.3, gz=-.2, pup=.68, lidv=max(.05, bl(646), .30*joy), mw=1.35, earf=-.1)
            if 636 <= f < 668: spark = (f-636)/32, tgt
            camera((-.50+.002*(f-590), -4.7, 4.15), (.02, 0, 3.52), 32, 3.95, 1.9)
        else:         # iyi geceler
            g = f-690; clk = k_((752, 0), (755, 1)); u = k_((691, 0), (748, 1)); sl = k_((700, 0), (724, 1)); yaw_ = .28; press = k_((742, 0), (751, 1), (757, 1), (766, 0)); sit2 = dict(at=(-.30, -1.05), h=.095, toe=1.0, fL=(-.12, -.27, .03+.05*sn(g*.22)), fR=(.12, -.27, .03-.05*sn(g*.22)))
            W, H = robot(f, yaw=yaw_, lean=.02+.22*press, hp=.18+.12*press-.10*clk, hy=.22, hr=.07*sn(g*.1), led=4., gold=1., eye='a' if f < 736 or f > 757 else 'o', es=(1, blink(746)), gz=-.6, gx=.4, mc=1., L=(-.28, -.16, 0), Rw=None if press < .02 else (Vector((.2, -1.4, 3.35)).lerp(Sp+Vector(SOCK)*.25+Vector((-.05, -.06, 0)), press)), R=(.29, -.16, .02), **sit2)
            starOn = True; put(bstar, W @ Vector(CH+np.array([0, .035, 0])), W.to_quaternion()); ml = 1.2*(1-clk); heartE = 1.35*(1-clk)+.06; dim = 1-clk
            br2 = sn(TAU*g/60); gcatpose(CL+np.array([0, 0, .22*br2-.3*sl]), hrot=(.10*sl, .26*sl, -.05), pup=.6, lidv=k_((691, .45), (700, .55), (706, .4), (716, 1.0)), mw=1.35, earf=.18, gx=-.2, gz=.3)
            pawpose(-1, (BX-4.0, 3.2, -17.4+.15*br2), (.35, 0, .12)); pawpose(1, (BX+4.2, 3.2, -17.4+.15*br2), (.35, 0, -.12)); qlt.scale = (1, 1, 1-.010*br2)
            D = 22+20*u; camera((.35*(1-u), -D, 1.5*(1-u)-5.6*u), (.3+.1*u, 0, -2.6*(1-u)-7.4*u), 38, D+3, 14.)
    if sh != 10: qlt.scale = (1, 1, 1)
    if sh != 9: PAW[1].scale = (GS,)*3
    # ---- ortak durum
    on = min(1, ml/.80); moonlight(ml if ml > .001 else 0., wave); wv_on = 1. if wave > 10 else min(1, wave/7)
    if hp is None and sh in (1, 2, 3, 4): hp, hq = chest(W); heartE = 1+.12*sn(f*.42)
    put(heart, hp, hq); gin = sh in (6, 7, 8, 9, 10) and (sh > 6 or f > 368); setglow(m_heart, 9*heartE); hL_.location = Vector(hp)+hq @ Vector((0, 0, .30 if gin or sh == 6 else .17))+(Vector((0, -.16, -.05)) if sh < 6 else Vector((0, -.05, 0))); hL_.data.energy = (3.2 if sh < 6 else 5.)*heartE
    if sh in (1, 2) and ml > 0: showburn = True
    if sh in (1, 2, ): showburn = True; bp, bq = Sp+Vector(SOCK)*.02, Sq
    show([q for q in tree(burn) if q.type != 'EMPTY'], showburn); b_ = m_burn.node_tree.nodes; pb = [q for q in b_ if q.type == 'BSDF_PRINCIPLED'][0]; pb.inputs['Emission Color'].default_value = lin('#ffd27a'); pb.inputs['Emission Strength'].default_value = 7*on if sh in (1, 2) else 0.
    if showburn: put(burn, bp, bq)
    show([q for q in tree(heart) if q.type != 'EMPTY'], True); show(BST, starOn); sL_.hide_render = not starOn; setglow(m_star, 5.)
    if starOn: sL_.location = bstar.matrix_basis @ Vector((0, -.22, 0)); sL_.data.energy = 3.4
    cloth.hide_render = clothp is None
    if clothp is not None: cloth.location = clothp+Vector((.01, -.075, -.015)); cloth.rotation_euler = (0, 0, f*.1)
    show(MOON, True); show([cord, cap_], sh in (7, 10)); show(ROOM, False); show(ROOM if sh in (7, 10) else (BG_ if sh > 7 else BG0), True); plug.hide_render = sh > 6; show(CAT, catv and True)
    if catv:     # gface'in gizlediklerini koru
        lv = G[lid[1]].rotation_euler[0]; show([G[h] for h in hls], lv < -.12); show(LASH.values(), lv > .70)
        show([G[mouth], G[tong]], sh == 8 and k_((566, 0), (572, 1), (580, 1), (586, 0)) > .1)
    big = sh in (7, 10); show(fishset, big); show(WE, sh > 6)
    if big:
        fish.location = BC+np.array([.15*sn(f*.05), 0, .1*sn(f*.07)+.15]); fish.scale = (.29,)*3; fish.rotation_euler = (0, .04*sn(f*.06), .35)
        for s in (-1, 1): fv = k_((691, .55), (715, 1.1)) if sh == 10 else .45; feye[s].rotation_euler = (.2, 0, -s*.2); flid[s].rotation_euler = (-1.15+fv*1.7, s*.3, 0); fin[s].rotation_euler = (.2, .35*sn(f*.12)*s+(math.pi if s < 0 else 0), -s*.5)
        show([ftong, f_in], False)
    wl = k_((728, .98), (734, .52), (748, .50), (762, 1.)) if sh == 10 else 1.; wel.rotation_euler = (-1.15+wl*1.75, 0, 0); welb.rotation_euler = (math.pi+1.15-wl*1.1, 0, 0); weh.hide_render = wl > .6; q = m_feye2.node_tree.nodes; q['pupil'].outputs[0].default_value = .36; q['iris'].outputs[0].default_value = .66; q['B'].inputs['Emission Strength'].default_value = .35
    web.rotation_euler = (-.22, 0, -.35)
    # isik kurgusu
    moonB.data.energy = 900*(.55 if ml > 0 else 1.)*(1 if sh < 7 else .7); moonR.data.energy = 1100*(.8 if ml > 0 else 1.); front.data.energy = 420*on*wv_on+45*(ml <= 0)*(sh < 7)
    if sh in (8, 9): front.data.energy = 300
    if sh == 4: moonB.data.energy *= .30; moonR.data.energy *= .16; front.data.energy = 0
    cl = room and sh != 4; rwin.hide_render = rfill.hide_render = not room; rwin.data.energy = 5200*(.45+.55*(1-on)) if cl else 260; rwin.data.energy *= (sh != 4); rfill.data.energy = (5200*dim if cl else 0.); mfill.data.energy = 1500*on*wv_on*(1 if cl else .5); mfill.hide_render = ml <= 0
    if sh in (8, 9): rfill.data.energy = 0; mfill.location = (0, 3.4, 5.4); mfill.data.energy = 520
    else: mfill.location = (0, -2.4, -6.2)
    setglow(m_stk, .55+1.5*(1-on)); m_wall.node_tree.nodes['B'].inputs['Emission Strength'].default_value = .20+.06*on*(sh != 4)-.10*(sh == 4)
    for o, d, v in zip(spk, spd, spv):
        o.hide_render = spark is None
        if spark: q, c_ = spark; r_ = (1-(1-q)**2.5)*v*.85; o.location = c_+Vector((d[0]*r_, -.15-abs(d[1])*r_*.6, d[2]*r_-.35*q*q)); o.scale = (.036*(1-q)*(1+.4*sn(f*1.3+v*9))+.0005,)*3; o.rotation_euler = (0, q*5*v, 0)
    if spark: setglow(m_starbg, 6)
if __name__ == '__main__': cam.clip_end = 400; calistir(pose)
