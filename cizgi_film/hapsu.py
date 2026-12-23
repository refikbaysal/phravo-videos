"""HAPSU - 20 saniyelik 3B cizgi film (YEM'in devami). Kullanim: python3 hapsu.py CIKTI KARELER [genislik] [ornek]"""
import sahne
globals().update({k: v for k, v in vars(sahne).items() if not k.startswith('__')})
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'      # parlayan yuzeyler ayrica orneklenmesin (hiz)
    except Exception: pass
# gezegen esyalari tek kokte, kedi serbest
rest = empty('rest'); rig = empty('rig'); cloud_o = bpy.data.objects['cloud']
CATSET = {cat, star, rod, reel, line, fish, stalk, cloud_o, camo, rest, rig, sm, ssp, *L_all, *L_fish, *pf, *[b[0] for b in burst], *[q[0] for q in stars]}
ribs = [o for o in col.objects if o.name.startswith('rib')]
for o in list(col.objects):
    if o.parent is None and o not in CATSET and o not in ribs: o.parent = rest
for l in L_all: l.parent = rig
def show(objs, v):
    for o in objs: o.hide_render = not v

# ---- tuylu olta ucu
feather = empty('feather'); tube('quill', [(0, 0, 0), (0, 0, .28), (.03, 0, .62)], [.012, .009, .004], m_stem, feather)
fcore = sphere('fcore', 1, m_nose, feather, (.01, 0, .36), 32, noise=lambda v: v*np.array([.05, .02, .25]))
fur(fcore, 5000, .17, .0022, lambda P: mixc(np.tile(rgb('#ff4f9a'), (len(P), 1)), rgb('#ffe14f'), sst(.05, .24, P[:, 2])), None, (0, 0, .8), mat=m_fur)
FE = [o for o in col.objects if o.parent in (feather, fcore)]
# ---- kucuk dil + damak
uv = empty('uv'); uv.location = (1.12, .0, 4.7)
m_uv = pbr('uv', '#ff5f86', .22, Coat_Weight=.9, Emission_Color='#ff2f6a', Emission_Strength=.12)
sdf('uvm', lambda P: smin(cone(P, (0, 0, .4), (0, 0, -1.25), .34, .20), ell(P, (0, 0, -1.55), (.40, .40, .46)), .25), (-1, -1, -2.2), (1, 1, 1.), .03, m_uv, uv)
UV = [sphere('pal', 1, m_uv, None, (1.1, 1.0, 6.0), 80, (4.2, 3.2, 1.45))]+list(uv.children)
# ---- hiz cizgileri
m_strk = glow('strk', '#cfe6ff', 3); m_strk.cycles.emission_sampling = 'NONE'
stm = sphere('strm', 1, m_strk, seg=8); stm.hide_render = True; strk = []
for k in range(90):
    a = rng.uniform(0, TAU); r_ = rng.uniform(2.2, 9); o = link(bpy.data.objects.new('strk', stm.data)); o.scale = (.012, rng.uniform(.8, 2.2), .012)
    strk.append((o, r_*math.cos(a), r_*math.sin(a)+1.5, rng.uniform(0, 40)))

# ---------------------------------------------------------------- ODA (dev olcek)
ROOM = []
def rm(o): ROOM.append(o); return o
BC, BR = np.array([0, 6, 8.]), 20.
def bowl():
    v, f = [], []; M, J = 40, 96
    for i in range(M+1):
        th = .62+(math.pi-.62-.55)*i/M
        for j in range(J): a = TAU*j/J; v.append(BC+BR*np.array([math.sin(th)*math.cos(a), math.sin(th)*math.sin(a), math.cos(th)]))
    for i in range(M):
        for j in range(J): f.append((i*J+j, (i+1)*J+j, (i+1)*J+(j+1) % J, i*J+(j+1) % J))
    return rm(mesh('bowl', v, f, m_glass))
bowl(); a = np.linspace(0, TAU, 96, False); rr = BR*math.sin(.62)
m_rim = pbr('rim', '#cfe9ff', .08, Coat_Weight=1., Emission_Color='#8fc4ff', Emission_Strength=.25)
rm(tube('rimt', np.c_[rr*np.cos(a), 6+rr*np.sin(a), np.full(96, 8+BR*math.cos(.62))], .55, m_rim, None, True))
zb = 8-BR*math.cos(.55); rb = BR*math.sin(.55); rm(tube('rimb', np.c_[rb*np.cos(a), 6+rb*np.sin(a), np.full(96, zb)], .5, m_rim, None, True))
gs = [sphere('gs', 1, pbr('g', c, .4, Coat_Weight=.4), seg=14) for c in ('#ff7eb0', '#4fd8d0', '#ffd15a', '#9a7bff')]; show(gs, False)
for k in range(420):    # akvaryum cakillari
    z = rng.uniform(zb+.6, -5.8); R_ = math.sqrt(max(0, BR**2-(z-8)**2))-1.; u = math.sqrt(rng.uniform(.25 if z > zb+1.5 else 0, 1))*R_; a_ = rng.uniform(0, TAU)
    o = rm(link(bpy.data.objects.new('gr', gs[k % 4].data))); o.location = (u*math.cos(a_), 6+u*math.sin(a_), z); o.scale = (rng.uniform(.7, 1.15),)*3
bst = []
for k in range(90):     # akvaryumun icindeki yildizlar
    q = rng.normal(0, 1, 3); q = q/np.linalg.norm(q)*BR*rng.uniform(.3, .88)+BC
    if q[2] < 0 or q[2] > 21: continue
    o = rm(link(bpy.data.objects.new('bs', (sm if k % 4 == 0 else ssp).data))); o.location = q; bst.append((o, .32 if k % 4 == 0 else .16, rng.uniform(0, TAU)))
# masa, yuvarlak pencereli duvar
m_table, n, o = newmat('table'); tc = n('ShaderNodeTexCoord'); mp = n('ShaderNodeMapping', Vector=tc.outputs[3]); mp.inputs['Scale'].default_value = (.012, .11, .1)
nz = n('ShaderNodeTexNoise', Vector=mp.outputs[0], Scale=2.2, Detail=6.0, Distortion=1.5); c = n.ramp(nz.outputs[0], [(.3, '#5a2c18'), (.5, '#9a5528'), (.7, '#c98046')])
b = n('ShaderNodeBsdfPrincipled', Roughness=.35, i0=c); n.set(b, 'Coat Weight', .4); n.set(o, 0, b.outputs[0])
zt = zb-.6
rm(mesh('table', [(-200, -140, zt), (200, -140, zt), (200, 62, zt), (-200, 62, zt)], [(0, 1, 2, 3)], m_table))
m_wall = pbr('wall', '#2c5c78', .9); WC, WR = np.array([0, 92, 66.]), 35.
v = [WC+r_*np.array([math.cos(TAU*j/96), 0, math.sin(TAU*j/96)]) for r_ in (WR, 330.) for j in range(96)]
rm(mesh('wall', v, [(j, (j+1) % 96, 96+(j+1) % 96, 96+j) for j in range(96)], m_wall, smooth=False))
m_frame = pbr('frame', '#f3e3c8', .4, Coat_Weight=.4)
rm(tube('wf', WC+np.c_[WR*np.cos(a), np.full(96, -1.), WR*np.sin(a)], 2.6, m_frame, None, True))
rm(tube('wfh', WC+np.array([(-WR, 0, 0), (WR, 0, 0)]), 1.2, m_frame)); rm(tube('wfv', WC+np.array([(0, 0, -WR), (0, 0, WR)]), 1.2, m_frame))
def box(name, c, s, mat, rz=0, bev=.6):
    x, y, z = np.array(s)/2
    o = rm(mesh(name, [(i*x, j*y, k*z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, smooth=False))
    o.location = c; o.rotation_euler = (0, 0, rz); m_ = o.modifiers.new('b', 'BEVEL'); m_.width = bev; m_.segments = 3; return o
for k, (c_, w_, h_, rz) in enumerate([('#e8553f', 24, 4.5, .15), ('#f2b63c', 21, 3.8, -.12), ('#3fa796', 22, 5, .3), ('#6a57c9', 17, 3.4, -.05)]):
    z_ = zt+[2.25, 6.4, 10.8, 15.][k]; box('bk', (-31, 24, z_), (w_, 17, h_), pbr('bkm', c_, .5, Coat_Weight=.2), rz); box('bp', (-30.5, 23.4, z_), (w_-1, 17.2, h_-1.2), m_stem, rz, .1)
m_yarn = pbr('yarn', '#ff5f7f', .8, Sheen_Weight=.6); yc = np.array([28, 2, zt+7.4]); rm(sphere('yb', 7.2, m_yarn, None, yc, 40))
for k in range(26):
    q = Vector(rng.normal(0, 1, 3)).to_track_quat('Z', 'Y').to_matrix(); h_ = rng.uniform(-3.5, 3.5); r_ = math.sqrt(7.3**2-h_**2)
    rm(tube('yt', np.array([q @ Vector((r_*math.cos(t), r_*math.sin(t), h_)) for t in np.linspace(0, TAU, 60, False)])+yc, .42, m_yarn, None, True))
t = np.linspace(0, 1, 40); rm(tube('ye', np.c_[28-26*t, -4-16*t+5*np.sin(t*9), np.full(40, zt+.45)], .42, m_yarn))
# DEV KEDI: ayni kafanin kopyasi
G = {}; m_eye2 = m_eye.copy(); GS = 42.
def dup(o, parent):
    q = o.copy()
    if o == smile: q.data = o.data.copy()
    if o in eye.values(): q.data = o.data.copy(); q.data.materials[0] = m_eye2
    col.objects.link(q); q.parent = parent; q.matrix_parent_inverse = o.matrix_parent_inverse.copy(); G[o] = q; rm(q)
    for c_ in list(o.children): dup(c_, q)
gcat = empty('gcat'); gcat.scale = (GS,)*3; dup(head, gcat)
gb = rm(sdf('gbody', lambda P: smin(ell(P, (0, .06, -.32), (.36, .30, .45)), ell(P, (0, .02, .02), (.25, .22, .2)), .1), (-.5, -.4, -.9), (.5, .5, .3), .02, m_skin, gcat))
rm(fur(gb, 26000, .06, .0022, lambda P: mixc(CR, mixc(np.tile(OR, (len(P), 1)), DK, sst(.3, .7, np.sin(P[:, 2]*30))*(np.abs(P[:, 0]) > .17)), sst(.10, .2, np.abs(P[:, 0]))), lambda P, Nn: P[:, 1] < .15, (0, -.1, -.8), mat=m_fur))
def paw(P):
    d = smin(ell(P, (0, 0, 0), (.115, .15, .085)), cone(P, (0, .05, .02), (0, .3, .25), .09, .12), .04)
    for x_, y_ in ((-.055, -.10), (0, -.115), (.055, -.10)): d = smin(d, ell(P, (x_, y_, -.01), (.05, .06, .06)), .02)
    return d
for s in (-1, 1):
    g_ = rm(sdf('gpaw', paw, (-.25, -.25, -.15), (.25, .5, .45), .012, m_skin)); rm(fur(g_, 14000, .035, .0016, lambda P: mixc(CR, np.tile(OR, (len(P), 1)), sst(-.02, .08, P[:, 1])), None, (0, -.5, -.3), mat=m_fur))
    g_.scale = (32,)*3; g_.location = (s*21.5, 9, zt+2.7); g_.rotation_euler = (0, 0, s*-.12)
# dev yem yildizi + penceredeki goz
star2 = empty('star2'); starmesh('st2', 5.2, m_star, star2); S2 = list(star2.children)
for x in (-1.1, 1.1): S2.append(sphere('se2', .42, m_line, star2, (x, -2.5, .4), 16, (1, .5, 1.5)))
S2.append(tube('sm2', [(-.8, -2.6, -.7), (-.35, -2.66, -1.), (.35, -2.66, -1.), (.8, -2.6, -.7)], .13, m_line, star2)); st2l = tube('stk2', [(0, 0, 0)]*24, .5, stalk.data.materials[0]); S2.append(st2l)
l2 = bpy.data.lights.new('s2L', 'POINT'); l2.color = (1, .66, .25); l2.shadow_soft_size = 5; l2o = link(bpy.data.objects.new('s2L', l2), star2)
m_feye2 = m_feye.copy(); we = empty('we'); we.location = (0, 128, 66)
web = sphere('web', 33, m_feye2, we, seg=96); wel = halfsphere('wel', 35, m_flid, we); welb = halfsphere('welb', 35, m_flid, we); weh = sphere('weh', 5, m_hl, we, (-12, -29, 13), 24, (1, .4, 1.1))
WE = [web, wel, welb, weh, mesh('wskin', [(-120, 150, -60), (120, 150, -60), (120, 150, 190), (-120, 150, 190)], [(0, 1, 2, 3)], m_flid)]
R_L = [area('lamp', (75, -60, 95), (0, 15, 20), 45, 330000, (1, .72, .45)), area('moon', (-20, 84, 85), (0, 20, 25), 40, 210000, (.4, .6, 1)), area('soft', (-90, -90, 40), (0, 10, 15), 70, 60000, (.7, .6, 1)), area('wallw', (60, 30, 100), (30, 92, 60), 30, 90000, (1, .75, .5))]
gw = bpy.data.lights.new('gw', 'POINT'); gw.color = (.75, .4, 1); gw.shadow_soft_size = 3; gwo = link(bpy.data.objects.new('gw', gw)); gwo.location = (0, 8, 15)
# cam yansimasi seritleri
m_sh, n, o = newmat('sh'); n.set(o, 0, n('ShaderNodeMixShader', i0=.06, i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission').outputs[0]).outputs[0])
SH = [mesh('shn', [(x, 0, -4), (x+w_, 0, -4), (x+w_+3.4, 0, 4), (x+3.4, 0, 4)], [(0, 1, 2, 3)], m_sh) for x, w_ in ((-2.9, .5), (-2.2, .14), (-.2, .28))]

# ================================================================ ANIMASYON
CUT2 = (66, 132, 200, 290, 338, 376)
def gface(gx, gz, pup, lidv, mo, earf):
    for s in (-1, 1):
        G[eye[s]].rotation_euler = (-gz*.55, 0, gx*.55); G[lid[s]].rotation_euler = (-1.12+lidv*2, s*.1*(1-lidv), 0); G[lidb[s]].rotation_euler = (math.pi+1.2-.62*lidv, 0, 0)
        G[ear[s]].rotation_euler = (-.12, s*(.34+.6*earf), -s*.25)
    e = m_eye2.node_tree.nodes; e['pupil'].outputs[0].default_value = pup; e['iris'].outputs[0].default_value = .8; e['B'].inputs['Emission Strength'].default_value = .3
    t = np.linspace(-1, 1, 21); settube(G[smile], np.c_[t*.082, -.301+.030*t**2, .198-.020*(1-(2*np.abs(t)-1)**2)+.016*t**2], .0062)
    show([G[mouth], G[tong]], mo > .04); show([G[h] for h in hls], lidv < .5)
    if mo > .04: G[mouth].scale = (.059, .052, .058*mo); G[mouth].location = (0, -.254, .190-.05*mo); G[tong].scale = (.040, .040, .026*mo); G[tong].location = (0, -.272, .168-.062*mo)
def pose(f):
    sh = sum(f > c for c in CUT2)+1; idle = math.sin(TAU*f/60); k_ = lambda *k: float(K(f, *k)); bl = lambda c, w=3.2: max(0, 1-abs(f-c)/w); sn, cs, ex = math.sin, math.cos, math.exp
    d = dict(yaw=.0, lean=0., hy=0., hp=0., hr=0., ear=0., lidu=0., gx=0., gz=0., pup=.42, mo=0., mw=1., bounce=0., tip=(1.0, -.9, 2.2), star=(0, -50, 0), hL=(-.12, -.40, .36), hR=(.17, -.36, .40),
             light=1., amb=1., rodv=True, fishp=None, op=0., fl=0., bend=0., inG=.6, mw_e=0., eyeE=.18, flid=.7, starE=0., scat=1.)
    x = dict(rib=.3, sky=True, rest=(0, 0, 0), restr=(0, 0, 0), catp=None, cats=None, feather=False, uv=None, room=False, strk=False, cloudy=0., rig=(0, 0, 0), eyes=None, frot=0., fsc=(1, 1, 1), burst=None, ribs=True, sh=False, starS=1., s2=0., on=0.)
    fear = dict(hL=(-.36, -.18, .80), hR=(.36, -.18, .80), rodv=False)
    if sh == 1:     # midede can sikintisi: gok kubbe aslinda kaburga
        u = f/66; hb = sum(ex(-((f-c)/2.6)**2) for c in (12, 18, 40, 46)); sigh = k_((24, 0), (34, 1), (50, 0))
        d.update(yaw=.15, lidu=max(k_((0, .42), (50, .42), (58, .12)), bl(28)), gx=k_((6, .2), (16, -.45), (32, -.4), (44, .45), (54, .1)), gz=k_((4, -.2), (14, .55), (44, .5), (56, .25)), hp=k_((4, .12), (16, -.16), (48, -.14), (60, 0)), hy=k_((6, .1), (18, -.22), (32, -.2), (46, .25), (58, 0)),
                 tip=(1.28, -.95, 1.98), star=(1.34, -1, -2.6), ear=k_((0, .25), (50, .25), (58, -.1)), bounce=-.02*sigh)
        x.update(rib=.62+.75*hb); camera((.35-.1*u, -10.8+1.5*u, .5), (.15, 0, 1.9+.1*u), 42, 10.5-1.5*u, 2.)
    elif sh == 2:   # fikir!
        g = f-66; up = k_((96, 0), (108, 1))
        d.update(yaw=.05, gz=k_((78, .0), (83, .55), (96, .5), (104, .0)), gx=k_((94, .0), (104, .5), (118, .5), (122, 0)), pup=k_((78, .42), (84, .66), (104, .5)), ear=k_((76, .1), (81, -.3)), lidu=k_((104, .0), (116, .36)), mw=k_((100, 1), (116, 1.55)),
                 mo=k_((80, 0), (85, .5), (98, .4), (106, 0)), hr=k_((104, 0), (118, .13)), hy=k_((100, 0), (118, .12)), bounce=.03*ex(-((f-84)/3.)**2), hR=(.24, -.38, .36+.14*up), tip=(.92, -.75, .75+1.05*up+.03*sn(f*.9)*up), starE=float(g > 14 and f < 101), star=(-.05, -.25, 2.66+.03*sn(f*.5)))
        x.update(feather=True, starS=max(.01, back((g-14)/8)*(1-k_((96, 0), (101, 1)))), rib=.4); camera((.28-.0025*g, -4.7+.010*g, 1.72), (.1, 0, 1.78), 30, 4.45-.01*g, 1.8)
    elif sh == 3:   # gidiklama
        g = f-132; w = k_((140, .4), (160, 1), (178, 1), (182, 0)); wob = k_((142, 0), (160, .45), (178, 1), (200, 1.6)); fr = k_((178, 0), (184, 1)); fx = .10*sn(g*.95)*w
        d.update(yaw=.25, hp=-.22, hy=.22, gx=.42, gz=.55, lidu=.34*(1-fr), pup=k_((178, .5), (185, .2)), mw=1.5-.7*fr, mo=k_((150, 0), (156, .55), (177, .5), (183, 0))*(1+.2*sn(g*1.3)), ear=k_((178, -.1), (186, .85)), bounce=.02*abs(sn(g*.7))*w+.012*sn(f*2.9)*fr,
                 hR=(.24+.3*fx, -.36, .58+.04*sn(g*.95)*w), hL=(-.10, -.42, .44), tip=(.70+fx, -.42, 2.26), lean=-.05)
        x.update(feather=True, uv=(.16*sn(g*1.05+.6)*wob, .13*sn(g*.8)*wob), rib=.4); camera((-.75+.004*g, -6.6, 1.55), (.42, 0, 2.02), 40, 6.4, 2., .018*sn(f*2.1)*k_((180, 0), (190, 1)))
    elif sh == 4:   # aa.. aaa.. HAPSU
        inh = .28*k_((206, 0), (214, 1))-.12*k_((215, 0), (220, 1))+.34*k_((222, 0), (230, 1))-.12*k_((231, 0), (236, 1))+.55*k_((238, 0), (248, 1))
        bang = k_((250, 0), (253, 1)); rel = k_((264, 0), (282, 1)); hot = bang*(1-rel); sq = inh*(1-bang); tr = sn(f*2.7)*(.4+inh)*(1-rel)
        d.update(fishp=(.05*tr, 10.6+1.6*sq-2.6*hot, 2.2+.7*sq-.5*hot), op=min(1., .02+.30*sq+bang-.85*rel*bang), fl=1., flid=k_((201, .45), (214, .85), (250, 1.02), (268, 1.05), (282, .55)), starE=1., star=(2.6+.3*sn(f*.4), -.6-1.6*hot, 3.6+.5*sq+.5*sn(f*.9)*hot), rodv=False, inG=.7, mw_e=150)
        x.update(rest=(0, 90, -90), catp=(0, 90, -90), ribs=False, frot=.02*tr, fsc=(1+.05*sq-.05*hot, 1-.03*sq+.10*hot, 1+.10*sq-.06*hot))
        if f >= 252:
            q = (f-252)/19; p = (.2+1.7*q, 3.5-20*q**1.15, 1.6+.1*q-1.2*q*q); d.update(mo=1.3, pup=.17, ear=.8, gz=.1, **fear); x.update(rest=p, catp=(p[0], p[1], p[2]+.97), restr=(0, 0, .25*sn(f)), burst=(f-250)/30)
        shk = ex(-max(0, f-251)/7)*(f >= 251); camera((.2+.25*shk*sn(f*2.9), -14.5-.8*sq, .3+.25*shk*cs(f*3.7)), (0, 3, 2.7), 46, 17 if f < 256 else 13, 2.6, .02*tr*inh)
    elif sh == 5:   # kuyruklu yildiz gibi
        g = f-290
        d.update(yaw=.1*sn(g*.3), lean=-.10, hp=-.05, hr=.12*sn(g*.55), gx=.25*sn(g*.3), gz=.05, pup=k_((291, .18), (310, .2), (318, .66)), mo=1.15+.2*sn(g*1.1), mw=1.25, ear=k_((306, .75), (318, -.25)), rodv=False, hL=(-.40, -.12+.04*sn(g*1.7), .78+.06*sn(g*1.5)), hR=(.40, -.12, .78+.06*sn(g*1.6+1)), bounce=.02*sn(g*1.9),
                 fishp=(-2.2, 14+1.35*g, 3.0+.1*g), op=.12, fl=1., flid=.5, starE=1., star=(-.6, 5+1.35*g, 4.4+.1*g), inG=.4)
        x.update(ribs=False, strk=True, cloudy=1.3*g); camera((.45*sn(g*.08)+.2, -5.0, 1.45+.05*sn(g*1.3)), (0, 0, 1.42), 44, 4.8, 2.4, .10*sn(g*.16)+.012*sn(g*2.3))
    elif sh == 6:   # TOK: gorunmez cam
        g = f-338; h = g-7; hit = h >= 0; sq = ex(-h/4.)*cs(h*1.1) if hit else 0.; sl = k_((356, 0), (376, 1)); y = 3.*max(0, 1-g/7); sk = .06*ex(-h/3) if hit else 0.
        d.update(rodv=False, mo=.28 if hit else 1.2, mw=.7 if hit else 1.2, pup=.24 if hit else .5, ear=.75 if hit else 0., hL=(-.36, -.40, .66), hR=(.36, -.40, .60), lidu=max(.10, bl(364, 2.6)) if hit else 0., hr=.10*sl if hit else 0.)
        x.update(ribs=False, rest=(-2.6, 5.5, .2), restr=(.3, .5, .2+.01*g), catp=(0, y, 1.-.75*sl), cats=(1.03+.16*sq, 1-.42*sq-.10*hit, 1+.04*sq), eyes=(.62, -.62) if hit else None, sh=hit, cloudy=9.)
        camera((.05+sk*sn(f*3), -4.4, 1.55+sk*cs(f*4)), (.0, 0, 1.55-.25*sl), 34, 3.9+y, 3.)
    else:           # hepsi bir akvaryumda... ve o da
        g = f-376; u = k_((380, 0), (428, 1)); D = 11**(1-u)*131**u; ey = k_((446, 0), (454, 1)); dk = 1-.45*ey; look = k_((428, 0), (436, 1))
        d.update(mo=.3, mw=.8, pup=.3, ear=.6, rodv=False, hL=(-.36, -.40, .66), hR=(.36, -.40, .60), fishp=(4.6, 13+.5*idle, 6.6+.3*idle), op=.06, fl=.55, flid=.55, starE=1., star=(8.4, 1.6, 8.4+.3*idle), inG=.5)
        x.update(room=True, ribs=False, sky=False, rest=(-6.5, -1, 8.5+.3*idle), restr=(.25, .3, .3), catp=(0, -13.45, 7.6-.02*g), cats=(1.03, .9, 1), rig=(0, -13.4, 6.6), on=k_((384, 0), (414, 1))*dk, s2=back((f-424)/20) if f > 424 else 0., eye=ey, dk=dk, wl=k_((446, 1.), (453, .22), (460, .22), (463, .9), (467, .22)))
        gface(k_((376, .0), (400, .15), (414, -.15), (428, 0), (436, .62)), -.50+.55*look, k_((376, .55), (400, .45), (430, .45), (438, .74)), max(k_((376, .1), (428, .22), (434, 0)), bl(406, 3.6)), k_((430, 0), (438, .55)), k_((428, 0), (434, -.3)))
        gcat.location = (0, 36, 12.5+.25*idle); gcat.rotation_euler = (.10-.10*look, .03*idle+.05*look, .06*look)
        v_ = min(1, D/131*1.02); z0 = 8.2*(1-v_)+27*v_; camera((.6*(1-v_), -14-D, z0+.3+4*v_), (.0, -13.4*(1-v_)+6*v_, z0), 30*(1-u)+38.5*u, D+.5+21*v_, 2.+70*u)
    apply2(f, d, x)
def apply2(f, d, x):
    P = TAU*f/240; room = x['room']
    ghide = {o: o.hide_render for o in (G[mouth], G[tong], *[G[h] for h in hls])}
    sahne.apply(f, d)
    rest.location = x['rest']; rest.rotation_euler = x['restr']; rig.location = x['rig']; show(ribs, x['ribs']); setglow(m_rib, x['rib'])
    for e, *_ in stars: e.hide_render = not x['sky']
    if x['catp']: cat.location = Vector(x['catp'])+Vector((0, 0, d['bounce']))
    cat.scale = x['cats'] or (1, 1, 1)
    if x['eyes']:
        for s, e in zip((-1, 1), x['eyes']): eye[s].rotation_euler = (0, 0, e*.6)
    show(FE, x['feather'])
    if x['feather']:
        line.hide_render = True; tip = Vector(d['tip']); hr = Matrix.Translation(cat.location) @ Matrix.Rotation(d['yaw'], 4, 'Z') @ Vector(d['hR']); feather.location = tip; feather.rotation_mode = 'QUATERNION'
        feather.rotation_quaternion = (tip-hr).to_track_quat('Z', 'Y') @ Matrix.Rotation(.35*math.sin(f*.95-.8), 3, 'Y').to_quaternion()
    star.scale = (star.scale[0]*x['starS'],)*3; show(UV, x['uv'] is not None)
    if x['uv']: uv.rotation_euler = (x['uv'][1], x['uv'][0], 0); uv.scale = (1, 1, 1+.05*math.sin(f*1.7))
    for o, a_, b_, t0 in strk:
        o.hide_render = not x['strk']
        if x['strk']: o.location = (a_, (t0+(f-290)*2.3) % 40-7, b_)
    cloud_o.location = (0, x['cloudy'], 0)
    for o, a, r, s, t0 in burst:
        q = x['burst']; vis = q is not None and 0 < q < 1.15; o.hide_render = not vis
        if vis:
            e = 1-(1-min(1, q))**2; k = (.25+1.1*r*(.4+t0/14)); o.location = (math.cos(a)*k*(1+6*e), 3.0-(7+7*r)*e, 1.8+math.sin(a)*k*(1+4.5*e)); o.scale = (s*.62*min(1, q*6)*max(.02, 1-q/1.15),)*3; o.rotation_euler = (q*4, a, q*5)
    if d['fishp']: fish.scale = x['fsc']; fish.rotation_euler = (0, x['frot'], 0)
    show(SH, x['sh'])
    for o in SH: o.location = (0, -.56, 1.5)
    s2 = room and x['s2'] > 0; show(ROOM, room); show(S2, s2); show(WE, room); on = x['on']; l2o.hide_render = not s2; gwo.hide_render = not room
    for l in R_L: l.data.energy = l['p']*on; l.hide_render = not room
    if room:
        for o, h in ghide.items(): o.hide_render = h
        gw.energy = 7500*(.5+.5*x['dk']); scn.world.node_tree.nodes['BG'].inputs[1].default_value = .10+.10*on
        for o, s, ph in bst: o.scale = (s*(1+.25*math.sin(P*4+ph)),)*3
        z = 110-86*x['s2']; star2.location = (15.5, 4, z); star2.rotation_euler = (0, .16*math.sin(P*6), .25*math.sin(P*4)); l2.energy = 45000
        settube(st2l, bez([(15.5, 4, z+4.4), (16, 5, z+22), (24, 12, z+50), (26, 16, z+90)], 24), np.linspace(.35, 1.1, 24))
        wl = x['wl']; wel.rotation_euler = (-1.15+wl*1.75, 0, 0); welb.rotation_euler = (math.pi+1.15-wl*1.1, 0, 0); weh.hide_render = wl > .6; web.rotation_euler = (.12, 0, 0)
        q = m_feye2.node_tree.nodes; q['pupil'].outputs[0].default_value = .30-.08*x['eye']; q['iris'].outputs[0].default_value = .62; q['B'].inputs['Emission Strength'].default_value = .15+.45*x['eye']
if __name__ == '__main__': cam.clip_end = 900; calistir(pose)
