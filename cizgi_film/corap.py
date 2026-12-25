"""TEK CORAP - 26 saniyelik 3B cizgi film. Kullanim: python3 corap.py CIKTI KARELER [genislik] [ornek]"""
import sahne
globals().update({k: v for k, v in vars(sahne).items() if not k.startswith('__')})
sn, cs, ex, pi = math.sin, math.cos, math.exp, math.pi
def show(objs, v):
    for o in objs: o.hide_render = not bool(v)
def tree(o): return [o]+[q for c in o.children for q in tree(c)]
show([o for o in col.objects if o != camo], False)      # onceki filmin sahnesi kapali
rng = np.random.default_rng(21); sahne.rng = rng
def rbox(P, c, h, r): q = np.abs(P-np.array(c))-(np.array(h)-r); return np.linalg.norm(np.maximum(q, 0), axis=-1)-r+np.minimum(np.max(q, -1), 0)
ROOM, DRUM, LINE, BEACH = [], [], [], []
def rg(g, o): g += [q for q in tree(o) if q.type != 'EMPTY']; return o
def slab(name, lo, hi, mat, bev=.05, parent=None):
    lo, hi = np.array(lo, float), np.array(hi, float); c = (lo+hi)/2; x, y, z = (hi-lo)/2
    o = mesh(name, [(i*x, j*y, k*z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, parent, smooth=False); o.location = c
    if bev: m_ = o.modifiers.new('b', 'BEVEL'); m_.width = bev; m_.segments = 3
    return o
def circ(R, k=64, y=0.): a = np.linspace(0, TAU, k, False); return np.c_[R*np.cos(a), np.full(k, y), R*np.sin(a)]

# ================================================================ CORAP
NU, L0, L1, L2, L3 = 56, .15, .27, .44, .97; LT = L0+L1+L2+L3; NR, NC = 61, 40; RB = .28; RF = .20
_s = np.r_[LT*0+L0*(1-np.cos(np.linspace(.02, pi/2, 14))), np.linspace(L0, L0+L1, 10)[1:], np.linspace(L0+L1, L0+L1+L2, 26)[1:], np.linspace(L0+L1+L2, LT, 56)[1:]]; NVo = len(_s); NI = 9; IA = 14+9+25-1; IF = IA+1+int(.60*55)
def rad_(s): return np.where(s < L0, RF*np.sqrt(np.maximum(1-((L0-s)/L0)**2, 0)), np.interp(s, [L0, L0+L1, L0+L1+L2, L0+L1+L2+.4, LT-.18, LT-.16, LT], [RF, .205, .225, .245, .25, .272, .268]))
R0 = rad_(_s); A_ = np.linspace(0, TAU, NU, False); CA, SA = np.cos(A_), np.sin(A_)
CUFF = sst(LT-.19, LT-.15, _s); HEEL = np.exp(-((_s-(L0+L1+L2*.52))/.12)**2)
_nv = NVo+NI; _F = [(i*NU+j, i*NU+(j+1) % NU, (i+1)*NU+(j+1) % NU, (i+1)*NU+j) for i in range(_nv-1) for j in range(NU)]
_vv = np.r_[_s/LT, np.full(NI, .97)]; _UV = np.array([[(j/NU, _vv[i]), ((j+1)/NU, _vv[i]), ((j+1)/NU, _vv[i+1]), (j/NU, _vv[i+1])] for i in range(_nv-1) for j in range(NU)], np.float32).ravel()
def sockgeo(bx=0., by=0., st=1., w=1., ft=0., pinch=0., wob=0., wp=0., tap=0.):
    """bx/by: govde egilmesi, st: uzama, w: genislik, ft: burun kalkmasi, tap: uca dogru incelme"""
    C = np.zeros((NVo, 3)); T = np.zeros((NVo, 3)); s = _s; i1 = s <= L0+L1; i2 = (s > L0+L1) & (s <= L0+L1+L2+1e-9); i3 = s > L0+L1+L2+1e-9
    C[i1, 1] = -RB-(L0+L1-s[i1]); T[i1, 1] = 1; a = (s[i2]-L0-L1)/RB; C[i2, 1] = -RB+RB*np.sin(a); C[i2, 2] = RB*(1-np.cos(a)); T[i2, 1] = np.cos(a); T[i2, 2] = np.sin(a)
    u = (s[i3]-(L0+L1+L2))/L3; d = np.c_[np.sin(bx*u*1.3+wob*np.sin(u*7+wp)), np.sin(by*u*1.3), np.ones(len(u))]; d[:, 2] = np.sqrt(np.maximum(1-np.clip(d[:, 0]**2+d[:, 1]**2, 0, .97), .03)); d /= np.linalg.norm(d, axis=1, keepdims=True)
    ds = np.diff(np.r_[0, u])*L3*st; C[i3] = np.array([0, 0, RB])+np.cumsum(d*ds[:, None], 0); T[i3] = d; C[:, 2] += RF; q = np.clip((-.18-C[:, 1])/.5, 0, 2); C[:, 2] += ft*q**1.4*.5
    X = np.array([1., 0, 0])-T*T[:, :1]; X /= np.linalg.norm(X, axis=1, keepdims=True); Nn = np.cross(T, X); r = R0*w; r = np.where(i3, r*(st**-.35), r)
    if tap: r = r*(1-tap*np.clip((s-.7)/(LT-.7), 0, 1))
    rr = r[:, None]*(1+.020*CUFF[:, None]*np.cos(20*A_)[None])+.050*HEEL[:, None]*np.maximum(SA, 0)[None]**1.5; ny = 1-pinch*sst(LT-.5, LT-.05, s)[:, None]
    P = C[:, None]+rr[..., None]*(CA[None, :, None]*X[:, None]+(SA[None]*ny)[..., None]*Nn[:, None])
    P[..., 2] = np.where((s <= L0+L1+.15)[:, None], np.maximum(P[..., 2], .035+.0*P[..., 2]+ft*(q**1.4*.5)[:, None]), P[..., 2])       # taban duz
    k = np.arange(1, NI+1)/NI; In = P[-1][None]*(1-0)-T[-1]*(.42*k**1.3)[:, None, None]; cc = C[-1]-T[-1]*(.42*k**1.3)[:, None]; In = cc[:, None]+(In-cc[:, None])*(.88-.0*k)[:, None, None]
    return np.concatenate([P, In]), C, X, Nn, T
def knitmat(name, img):
    m, n, o = newmat(name); uv = n('ShaderNodeUVMap', dict(uv_map='uv')); s = n('ShaderNodeSeparateXYZ', i0=uv.outputs[0]); im = bpy.data.images.new(name, NC, NR); im.pixels.foreach_set(np.concatenate([img, np.ones((NR, NC, 1))], -1).astype(np.float32).ravel()); im.update(); im.pack()
    fx = n.math('FRACT', n.math('MULTIPLY', s.outputs[0], float(NC))); side = n.math('MULTIPLY', n.math('ABSOLUTE', n.math('SUBTRACT', fx, .5)), 2.); y = n.math('SUBTRACT', n.math('MULTIPLY', s.outputs[1], float(NR)), n.math('MULTIPLY', side, -.75)); fy = n.math('FRACT', y)
    v = n('ShaderNodeCombineXYZ', i0=s.outputs[0], i1=n.math('DIVIDE', y, float(NR))); t = n('ShaderNodeTexImage', dict(interpolation='Closest', extension='EXTEND'), Vector=v.outputs[0]); t.image = im
    h = n.math('MULTIPLY', n.math('POWER', n.math('SINE', n.math('MULTIPLY', fy, pi)), .6), n.math('POWER', n.math('SINE', n.math('MULTIPLY', n.math('ADD', n.math('MULTIPLY', side, .92), .04), pi)), .6))
    tc = n('ShaderNodeTexCoord'); nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=90., Detail=3.); h2 = n.math('ADD', h, n.math('MULTIPLY', nz.outputs[0], .35))
    mx = n('ShaderNodeMix', dict(data_type='RGBA', blend_type='MULTIPLY')); n.set(mx, 0, 1.); n.set(mx, 6, t.outputs[0]); n.set(mx, 7, n.ramp(h, [(0, '#8d7f86'), (.55, '#ffffff')]))
    bp = n('ShaderNodeBump', Strength=.75, Distance=.018, Height=h2); b = n('ShaderNodeBsdfPrincipled', Roughness=.92, i0=mx.outputs[2]); n.set(b, 'Sheen Weight', .35); n.set(b, 'Normal', bp.outputs[0]); n.set(o, 0, b.outputs[0]); return m
def srgb(h): h = h.lstrip('#'); return np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
RT, RH0, RH1, RC_ = 9, 14, 29, NR-6
def desen(base, tip, cuff, fn):
    I = np.zeros((NR, NC, 3)); r, c = np.mgrid[0:NR, 0:NC]; I[:] = srgb(base); fn(I, r, c); I[r < RT] = srgb(tip); hc = np.abs((c+.5)/NC-.25)*NC; hr = np.abs(r-(RH0+RH1)/2)
    I[(hr < 8) & (hc < 10.5-hr*.8)] = srgb(tip); I[r >= RC_] = srgb(cuff); return I
def f_str(c2, k=4):
    def fn(I, r, c): I[(r//k) % 2 == 1] = srgb(c2)
    return fn
def f_dot(c2):
    def fn(I, r, c): x = (c+5*((r//10) % 2)) % 10-4.5; y = r % 10-4.5; I[x*x*1.6+y*y < 11.5] = srgb(c2)
    return fn
def f_arg(c2, c3):
    def fn(I, r, c): x = np.abs(c % 20-9.5); y = np.abs(r % 22-10.5); I[x*1.1+y < 9.5] = srgb(c2); I[np.abs(np.abs((c+10) % 20-9.5)*1.1-np.abs(r % 22-10.5)) < .7] = srgb(c3)
    return fn
def f_spr(c2, c3):
    def fn(I, r, c): I[(r > 46) & (r < 50)] = srgb(c2); I[(r > 51) & (r < 54)] = srgb(c3)
    return fn
def f_nor(c2, c3):
    def fn(I, r, c): z = np.abs(c % 10-4.5); I[(np.abs((r % 14)-3-z) < 1.2)] = srgb(c2); I[((r % 14) == 11) & (c % 2 == 0)] = srgb(c3)
    return fn
m_blush = pbr('blush', '#ff7d86', .9); m_br = pbr('cbrow', '#4a2230', .8, Sheen_Weight=.5); m_lens = pbr('lens', '#17131f', .05, Coat_Weight=1.); m_frm = pbr('frm', '#ff4f9a', .25, Coat_Weight=.8); m_thr = pbr('thr', '#3a1c26', .8)
SOCKS = []; ER2 = .125
class Sock:
    def __init__(s, name, img, eyes, lidc, brow=True):
        s.root = empty(name); v, *_ = sockgeo(); s.o = mesh(name+'g', v.reshape(-1, 3), _F, knitmat(name+'m', img), s.root); uv = s.o.data.uv_layers.new(name='uv'); uv.data.foreach_set('uv', _UV)
        s.f = empty(name+'f', s.root); s.f.rotation_mode = 'QUATERNION'; s.em = eyemat(name+'e', eyes, '#ffffff'); ml = pbr(name+'l', lidc, .85, Sheen_Weight=.4); s.eye, s.lid, s.lidb, s.brow, s.hl = {}, {}, {}, {}, []
        for k in (-1, 1):
            e = (k*.125, -.205, .05); s.eye[k] = sphere('se', ER2, s.em, s.f, e, 40); s.lid[k] = halfsphere('sl', ER2*1.05, ml, s.f); s.lidb[k] = halfsphere('slb', ER2*1.04, ml, s.f); s.lid[k].location = s.lidb[k].location = e
            s.hl += [sphere('shl', .024, m_hl, s.f, (e[0]-.040, e[1]-ER2*.90, e[2]+.048), 14, (1, .45, 1.1)), sphere('shl', .011, m_hl, s.f, (e[0]+.042, e[1]-ER2*.92, e[2]-.036), 10, (1, .5, 1))]
            sphere('sbl', .05, m_blush, s.f, (k*.205, -.172, -.095), 20, (1, .35, .62)).rotation_euler = (0, 0, k*.85); s.brow[k] = tube('sbr', [(0, 0, 0)]*9, .016, m_br, s.f)
        s.sm = tube('ssm', [(0, 0, 0)]*15, .0115, m_thr, s.f); s.mo = sphere('smo', 1, m_mouth, s.f, seg=28); s.to = sphere('sto', 1, m_tongue, s.f, seg=20); s.mg = sphere('smg', 1, m_mouth, s.f, seg=36, noise=lambda v: np.c_[v[:, 0]*(1-.0*v[:, 2]), v[:, 1], np.where(v[:, 2] > 0, v[:, 2]*.22, v[:, 2]*1.25)]); s.ls = {k: tube('sls', [(0, 0, 0)]*13, .012, m_thr, s.f) for k in (-1, 1)}
        s.gl = empty('gl', s.f); fr = [tube('gf', np.c_[k*.128+.118*np.cos(A_), np.full(NU, 0), .108*np.sin(A_)], .016, m_frm, s.gl, True) for k in (-1, 1)]; [sphere('gn', 1, m_lens, s.gl, (k*.128, .004, 0), 28, (.116, .022, .106)) for k in (-1, 1)]; tube('gb', [(-.03, -.01, .03), (0, -.02, .04), (.03, -.01, .03)], .014, m_frm, s.gl)
        for k in (-1, 1): tube('gt', [(k*.24, 0, .03), (k*.285, .12, .03), (k*.27, .26, .02)], .013, m_frm, s.gl)
        s.G = [q for q in tree(s.gl) if q.type != 'EMPTY']; s.all = [q for q in tree(s.root) if q.type != 'EMPTY' and q not in s.G]; SOCKS.append(s)
    def hide(s): show(s.all+s.G, False)
    def pose(s, pos=(0, 0, 0), yaw=0., tilt=0., roll=0., piv=0., sc=1., sq=0., st=1., bx=0., by=0., ft=0., pinch=0., wob=0., wp=0., tap=0., gx=0., gz=0., pup=.5, lid=.06, mo=0., mw=1., mc=1., brow=0., bh=0., glas=None, tw=0., sclera=1.):
        show(s.all, True); w = 1-.45*sq; v, C, X, Nn, T = sockgeo(bx, by, st*(1+sq), w, ft, pinch, wob, wp, tap); s.o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); s.o.data.update()
        q = Matrix.Rotation(yaw, 3, 'Z') @ Matrix.Rotation(roll, 3, 'Y') @ Matrix.Rotation(tilt, 3, 'X') @ Matrix.Rotation(tw, 3, 'Z'); s.root.rotation_mode = 'QUATERNION'; s.root.rotation_quaternion = q.to_quaternion(); pv = Vector((0, 0, piv*sc)); s.root.location = Vector(pos)+pv-q @ pv; s.root.scale = (sc,)*3
        i = IF; M = Matrix((X[i], Nn[i], T[i])).transposed(); s.f.location = C[i]; s.f.rotation_quaternion = M.to_quaternion(); fs = (1-.45*sq)*st**-.15; s.f.scale = (fs, fs, fs*(1+.6*sq))
        for k in (-1, 1):
            s.eye[k].rotation_euler = (-gz*.6, 0, gx*.6); u = lid; s.lid[k].rotation_euler = (-1.12+u*2, k*.1*(1-u), 0); s.lidb[k].rotation_euler = (pi+1.2-.62*u, 0, 0)
            t = np.linspace(-1, 1, 9); x = k*.128+t*.072; z = .200+.055*bh+.014*(1-t*t)-k*t*.036*brow; settube(s.brow[k], np.c_[x, -np.sqrt(np.maximum((.262+.026*sst(.165, .215, z))**2-x*x, .004))-.012, z], .016*(1-.4*t*t))
        n_ = s.em.node_tree.nodes; n_['pupil'].outputs[0].default_value = pup; n_['iris'].outputs[0].default_value = .74; show(s.hl, lid < .5)
        t = np.linspace(-1, 1, 15); x = t*.075*mw; settube(s.sm, np.c_[x, -np.sqrt(.276**2-x*x)-.002, -.118-.034*mc*(1-t*t)+.012*mc], .0145); s.sm.hide_render = bool(mo > .04); show([s.to], mo > .04); show([s.mg], mo > .04 and mc > 0); show([s.mo], mo > .04 and mc <= 0)
        a = np.linspace(-1.05, 1.05, 13)
        for k in (-1, 1):
            s.ls[k].hide_render = bool(lid < .72)
            if lid >= .72: hp = 1 if mc > .3 else -1; z = hp*(.050*np.cos(a*1.45)-.02)-.012; rr = ER2*1.06; settube(s.ls[k], np.c_[k*.125+rr*np.sin(a)*.93, -.205-np.sqrt(np.maximum(rr**2-(rr*np.sin(a)*.93)**2-z*z, 1e-5)), .05+z], .0125)
        if mo > .04: s.mo.scale = s.mg.scale = (.078*mw, .042, .088*mo); s.mo.location = (0, -.256, -.140-.012*mo); s.mg.location = (0, -.256, -.112); s.to.scale = (.046*mw, .026, .032*mo); s.to.location = (0, -.272, (-.140-.060*mo if mc <= 0 else -.112-.072*mo))
        show(s.G, glas is not None)
        if glas is not None: s.gl.location = (0, -.335+.02*glas, .055-.18*glas); s.gl.rotation_euler = (-.35*glas, .12*glas, 0)
EB = [(0, '#1b3f9c'), (.5, '#3f8cf0'), (1, '#9fe0ff')]; EG = [(0, '#7a3d10'), (.5, '#c9772a'), (1, '#ffd07a')]; EV = [(0, '#1d6b4a'), (.5, '#35b87a'), (1, '#c4f59a')]
HI = desen('#e5303f', '#ffc935', '#ffc935', f_str('#fff1dc')); DI = desen('#7a4fd0', '#ff8ac0', '#ff8ac0', f_dot('#ffe27a'))
A = Sock('A', HI, EB, '#d8303c'); B = Sock('B', HI, EG, '#d8303c')
D1 = Sock('D1', DI, EV, '#7a4fd0'); D2 = Sock('D2', DI, EV, '#7a4fd0')
c_ = [Sock('Yes', desen('#1f8f63', '#12523f', '#12523f', f_arg('#f2c14e', '#fdf3dc')), EG, '#1f8f63'), D1, Sock('Spor', desen('#f6f7fa', '#dfe4ee', '#f6f7fa', f_spr('#e23b3b', '#2f62d9')), EB, '#dfe4ee'), Sock('Bebe', desen('#ffa9c9', '#fff3f8', '#fff3f8', f_str('#ffc6dc', 3)), EB, '#ffa9c9'),
      Sock('Yun', desen('#3e567c', '#c9563c', '#c9563c', f_nor('#f3efe4', '#ffcf6a')), EG, '#3e567c'), Sock('Sari', desen('#ffd23c', '#ff7b2e', '#ff7b2e', f_str('#ff9d3a', 3)), EV, '#ffc030')]; CROWD = c_
# B'nin yamasi (cift ayirt edilsin)
pt = empty('yama', B.f); pt.location = (.150, -.205, -.30); pt.rotation_euler = (0, .18, .62)
pat = slab('ym', (-.065, -.012, -.065), (.065, .012, .065), pbr('ym', '#4a7fd6', .9, Sheen_Weight=.4), .012, pt)
st_ = [tube('yd', [(x-dx*.026, -.016, z-dz*.026), (x+dx*.026, -.016, z+dz*.026)], .006, pbr('yd', '#fff1dc', .8), pt) for x, z, dx, dz in [(q*.065, w*.03, 1, 0) for q in (-1, 1) for w in (-1, 1)]+[(w*.03, q*.065, 0, 1) for q in (-1, 1) for w in (-1, 1)]]; B.all += [pat, *st_]

# ================================================================ CAMASIR ODASI
def tiles(name, c1, c2, mort, sc, plane, check=False, rough=.2):
    m, n, o = newmat(name); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[0]); v = n('ShaderNodeCombineXYZ', i0=s.outputs[0], i1=s.outputs[2 if plane == 'xz' else 1])
    if check: t = n('ShaderNodeTexChecker', Vector=v.outputs[0], Scale=sc); n.set(t, 1, lin(c1)); n.set(t, 2, lin(c2))
    else: t = n('ShaderNodeTexBrick', dict(offset=.0), Vector=v.outputs[0], Scale=sc); n.set(t, 1, lin(c1)); n.set(t, 2, lin(c2)); n.set(t, 3, lin(mort)); n.set(t, 'Mortar Size', .012); n.set(t, 'Brick Width', .5); n.set(t, 'Row Height', .5)
    b = n('ShaderNodeBsdfPrincipled', Roughness=rough, i0=t.outputs[0]); n.set(b, 'Coat Weight', .4); n.set(o, 0, b.outputs[0]); return m
rg(ROOM, mesh('duv', [(-30, 7.6, 0), (30, 7.6, 0), (30, 7.6, 20), (-30, 7.6, 20)], [(0, 1, 2, 3)], tiles('duvm', '#7cc4c0', '#74bcb9', '#cfe9e4', .55, 'xz'), smooth=False)); rg(ROOM, mesh('zem', [(-30, -30, 0), (30, -30, 0), (30, 7.6, 0), (-30, 7.6, 0)], [(0, 1, 2, 3)], tiles('zemm', '#e9d9bd', '#c98f5c', '#ffffff', .55, 'xy', True, .25), smooth=False))
MZ, MR_ = 3.2, 1.62; m_wh = pbr('wh', '#eef1f4', .25, Coat_Weight=.7); m_chr = pbr('chr', '#d4dae2', .16, Metallic=1.); m_dark = pbr('dk', '#22262f', .3, Coat_Weight=.6)
def govde(P): r = np.hypot(P[..., 0], P[..., 2]-MZ); d = rbox(P, (0, 4.6, 3.35), (2.95, 2.6, 3.35), .28); d = np.maximum(d, -np.maximum(r-MR_, P[..., 1]-6.6)); return d
mk = rg(ROOM, sdf('mk', govde, (-3.1, 1.85, -.1), (3.1, 7.4, 6.85), .055, m_wh))
rg(ROOM, tube('mr', circ(MR_+.10)+np.array([0, 1.98, MZ]), .13, m_chr, None, True)); rg(ROOM, slab('pnl', (-2.6, 1.90, 5.45), (2.6, 2.1, 6.4), pbr('pnl', '#c9d3dc', .3, Coat_Weight=.5), .08)); knob = rg(ROOM, tube('knb', [(0, 0, 0), (0, -.28, 0)], .33, m_chr)); knob.location = (1.75, 1.92, 5.92); kn2 = rg(ROOM, slab('kn2', (-.04, -.31, .05), (.04, -.27, .3), pbr('kn2', '#e5303f', .4), .01, knob))
m_ekr = glow('ekr', '#56e0c8', .9); rg(ROOM, slab('ekr', (-.75, 1.86, 5.65), (.75, 1.95, 6.2), m_ekr, .04)); rg(ROOM, slab('cek', (-2.4, 1.86, 5.62), (-1.0, 1.95, 6.24), m_wh, .05))
for k in range(3): rg(ROOM, sphere('btn', .09, pbr('btn', ['#ff7b6b', '#ffd05a', '#5cc7b8'][k], .3, Coat_Weight=.7), None, (-.45+.45*k, 1.86, 5.50), 20, (1, .5, 1))).hide_render = False
# tambur
m_drm, n, o = newmat('drm'); uv = n('ShaderNodeUVMap', dict(uv_map='uv')); s = n('ShaderNodeSeparateXYZ', i0=uv.outputs[0]); rw = n.math('MULTIPLY', s.outputs[1], 16.); of = n.math('MULTIPLY', n.math('MODULO', n.math('FLOOR', rw), 2.), .5)
u_ = n.math('SUBTRACT', n.math('FRACT', n.math('ADD', n.math('MULTIPLY', s.outputs[0], 48.), of)), .5); v_ = n.math('SUBTRACT', n.math('FRACT', rw), .5); d_ = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', u_, u_), n.math('MULTIPLY', v_, v_)))
b = n('ShaderNodeBsdfPrincipled', Roughness=.28, i0=n.ramp(d_, [(.17, '#07080c'), (.21, '#aab3c0')])); n.set(b, 'Metallic', n.ramp(d_, [(.17, (0, 0, 0, 1)), (.21, (.85, .85, .85, 1))])); n.set(o, 0, b.outputs[0])
def drum(name, R, y0, y1, parent):
    k = 96; V = np.concatenate([circ(R, k, y0), circ(R, k, (y0+y1)/2), circ(R, k, y1), circ(R*.02, k, y1)]); F = [(i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j) for i in range(3) for j in range(k)]
    vv = [0, .5, 1, 1.6]; o = mesh(name, V, F, m_drm, parent); u = o.data.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.array([[(j/k, vv[i]), ((j+1)/k, vv[i]), ((j+1)/k, vv[i+1]), (j/k, vv[i+1])] for i in range(3) for j in range(k)], np.float32).ravel())
    e_ = o.modifiers.new('e', 'EDGE_SPLIT'); e_.split_angle = .8
    for q in range(3): a = TAU*q/3; r_ = R*.93; w_ = tube(name+'p', [(r_*cs(a), y0+.25, r_*sn(a)), (r_*cs(a+.05), (y0+y1)/2, r_*sn(a+.05)), (r_*cs(a), y1-.1, r_*sn(a))], [R*.05, R*.12, R*.07], m_chr, parent)
    return o
dr1 = empty('dr1'); dr1.location = (0, 0, MZ); drum('d1', 1.78, 2.35, 5.6, dr1); rg(ROOM, dr1)
kapi = empty('kapi'); kapi.location = (-MR_-.18, 1.86, MZ); kx = MR_+.18; rg(ROOM, tube('kr', circ(MR_-.12)+np.array([kx, -.02, 0]), .20, m_chr, kapi, True)); rg(ROOM, tube('kr2', circ(MR_+.06)+np.array([kx, -.10, 0]), .10, m_wh, kapi, True)); kc = rg(ROOM, sphere('kc', 1, m_glass, kapi, (kx, .05, 0), 64, (MR_-.18, .42, MR_-.18))); kc.visible_shadow = False; rg(ROOM, slab('kh', (2*kx-.30, -.38, -.35), (2*kx-.12, -.12, .35), m_chr, .06, kapi))
# sepet + deterjan
def sepet():
    e = empty('sep'); wd = pbr('sepm', '#c99a5e', .8)
    for k in range(9): tube('sp', circ(1.02+.035*k, 40)[:, [0, 2, 1]]+np.array([0, 0, .12+.17*k]), .085, wd, e, True)
    for k in range(7): sphere('cms', .55, pbr('cms', ['#f2a65a', '#6fa8ff', '#fff2dc', '#ff8fa3', '#8fd6a8', '#ffffff', '#b79cff'][k], .9, Sheen_Weight=.5), e, (.55*cs(k*2.1), .55*sn(k*2.1), 1.42+.10*sn(k*5)), 32, (1, .9, .5), lambda v: v*(1+.10*pn(v*5))[:, None])
    return e
sp_ = rg(ROOM, sepet()); sp_.location = (3.9, .6, 0); sp_.scale = (1.15,)*3; dt = empty('dt'); rg(ROOM, slab('dtb', (-.7, -.35, 0), (.7, .35, 1.9), pbr('dtb', '#ff8a3c', .4, Coat_Weight=.4), .08, dt)); rg(ROOM, sphere('dts', .48, pbr('dts', '#fff3d6', .4), dt, (0, -.35, 1.05), 32, (1, .08, 1))); rg(ROOM, slab('dtc', (-.5, -.3, 1.9), (.1, .3, 2.25), pbr('dtc', '#2f8fd0', .4, Coat_Weight=.4), .08, dt)); dt.location = (2.0, 3.4, 6.7); dt.rotation_euler = (0, 0, -.2)
# girdap (gecit)
m_por, n, o = newmat('por'); tc = n('ShaderNodeTexCoord'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3]); r_ = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', s.outputs[0], s.outputs[0]), n.math('MULTIPLY', s.outputs[2], s.outputs[2]))); an_ = n.math('ARCTAN2', s.outputs[2], s.outputs[0]); tv = n('ShaderNodeValue'); tv.name = 'T'; ev = n('ShaderNodeValue'); ev.name = 'E'; ev.outputs[0].default_value = 1.
nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=2.4, Detail=3.); ph = n.math('ADD', n.math('ADD', n.math('MULTIPLY', an_, 4.), n.math('MULTIPLY', n.math('LOGARITHM', n.math('ADD', r_, .06), 2.718), 7.)), n.math('ADD', tv.outputs[0], n.math('MULTIPLY', nz.outputs[0], 3.)))
sw = n.math('ADD', n.math('MULTIPLY', n.math('SINE', ph), .30), n.math('SUBTRACT', 1.0, r_)); c = n.ramp(sw, [(0, '#2a1470'), (.28, '#7a34e0'), (.5, '#ff5fb0'), (.72, '#ffc45a'), (1, '#fff8dc')])
al = n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=n.math('ADD', r_, n.math('MULTIPLY', n.math('SINE', ph), .05)), i1=.93, i2=.80); e = n('ShaderNodeEmission', Color=c, Strength=ev.outputs[0]); n.set(o, 0, n('ShaderNodeMixShader', i0=al.outputs[0], i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=e.outputs[0]).outputs[0])
por = mesh('por', np.r_[circ(1., 64), [[0, 0, 0]]], [(j, (j+1) % 64, 64) for j in range(64)], m_por, smooth=False); por.visible_shadow = False
# buyuk tambur ici
dr2 = empty('dr2'); drum('d2', 3.3, -9, 7., dr2); rg(DRUM, dr2)
m_bub, n, o = newmat('bubm'); lw = n('ShaderNodeLayerWeight', Blend=.30); cl = n.ramp(lw.outputs[1], [(.1, '#ffffff'), (.5, '#a9e6ff'), (.8, '#ffc4f0'), (1, '#ffffff')]); n.set(o, 0, n('ShaderNodeMixShader', i0=n.math('MULTIPLY', n.math('POWER', lw.outputs[1], 2.2), .75), i1=n('ShaderNodeBsdfTransparent').outputs[0], i2=n('ShaderNodeEmission', Color=cl, Strength=.9).outputs[0]).outputs[0])
bub = [(sphere('bub', 1, m_bub, None, seg=28), rng.uniform(0, TAU), rng.uniform(.25, 1.35), rng.uniform(.06, .20), rng.uniform(-.5, .9)) for _ in range(34)]; BUB = [q[0] for q in bub]; show(BUB, False)
for q in BUB: q.visible_shadow = False
m_kop = pbr('kop', '#ffffff', .6, Sheen_Weight=.4, Emission_Color='#dff2ff', Emission_Strength=.12); kop = [sphere('kop', rng.uniform(.14, .30), m_kop, None, (x, rng.uniform(2.5, 3.0), MZ-1.42+.22*x*x+rng.uniform(-.05, .12)), 24) for x in np.linspace(-1.15, 1.15, 17)]

# ================================================================ IP
def skymat(name, stops, z0, z1, cl, cs_, st, lo=.52, hi=.66):
    m, n, o = newmat(name); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[0]); f = n('ShaderNodeMapRange', i0=s.outputs[2], i1=z0, i2=z1); c1 = n.ramp(f.outputs[0], stops); mp = n('ShaderNodeMapping', Vector=g.outputs[0]); mp.inputs['Scale'].default_value = (1, 1, 2.6); nz = n('ShaderNodeTexNoise', Vector=mp.outputs[0], Scale=cs_, Detail=5.)
    mx = n('ShaderNodeMix', dict(data_type='RGBA')); n.set(mx, 0, n.math('MULTIPLY', n('ShaderNodeMapRange', dict(interpolation_type='SMOOTHSTEP'), i0=nz.outputs[0], i1=lo, i2=hi).outputs[0], .85)); n.set(mx, 6, c1); n.set(mx, 7, lin(cl)); n.set(o, 0, n('ShaderNodeEmission', Color=mx.outputs[2], Strength=st).outputs[0]); return m
def dome(name, mat, g): o = sphere(name, 95, mat, None, (0, 0, 0), 96); o.visible_diffuse = False; o.visible_shadow = False; rg(g, o); return o
dome('dusk', skymat('dusk', [(0, '#c98f9c'), (.35, '#8f7fae'), (1, '#46568f')], -8, 45, '#5f6590', .035, .55), LINE)
def tepe(name, x, y, z, r, c, g): o = sphere(name, r, pbr(name, c, .95, Sheen_Weight=.4), None, (x, y, z), 64, (1.6, 1, .55)); rg(g, o); return o
tepe('t1', -14, 40, -7, 14, '#5b7a6a', LINE); tepe('t2', 14, 46, -8, 17, '#4d6d68', LINE); tepe('t3', 2, 30, -9, 12, '#688a6c', LINE)
LZ = 4.; m_ip = pbr('ip', '#f3e8d2', .8); rg(LINE, tube('ipt', [(x, 0, LZ+.0045*x*x) for x in np.linspace(-14, 14, 60)], .028, m_ip)); m_mnd = pbr('mnd', '#e2ad6a', .6)
def mandal(x, g=LINE):
    e = empty('mnd'); 
    for k in (-1, 1): slab('mn', (-.055, k*.045-.03, -.17), (.055, k*.045+.03, .17), m_mnd, .02, e)
    tube('my', [(-.07, 0, .02), (.07, 0, .02)], .035, m_metal, e); e.location = (x, 0, LZ-.02); rg(g, e); return e
XB, XE = .66, 1.16; PG = [mandal(x) for x in (-1.12, -.50, XE)]; pgB = mandal(XB); PGB = [q for q in tree(pgB) if q.type != 'EMPTY']
tear = sphere('tear', .05, pbr('tear', '#bfe6ff', .02, Coat_Weight=1., Emission_Color='#8fd0ff', Emission_Strength=.35), None, seg=24, noise=lambda v: v*np.c_[np.ones(len(v)), np.ones(len(v)), np.where(v[:, 2] > 0, 1.7, 1)]*np.where(v[:, 2] > 0, 1-.6*v[:, 2]/.05, 1)[:, None]**np.array([1, 1, 0])); rg(LINE, tear)

# ================================================================ TEKLER ADASI
def gz_(x, y): r = np.hypot(x*.9, (y-1)); return .10*np.sin(x*1.1+.5)*np.cos(y*.9)+.05*np.sin(x*2.7+y*1.9)-2.2*sst(8.5, 14.5, r+.5*np.sin(np.arctan2(y, x)*5))
gx_, gy_ = np.meshgrid(np.linspace(-17, 17, 230), np.linspace(-20, 17, 250), indexing='ij'); V = np.stack([gx_, gy_, gz_(gx_, gy_)], -1).reshape(-1, 3)
m_san, n, o = newmat('san'); g = n('ShaderNodeNewGeometry'); s = n('ShaderNodeSeparateXYZ', i0=g.outputs[0]); nz = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=60., Detail=3.); n2 = n('ShaderNodeTexNoise', Vector=g.outputs[0], Scale=1.6, Detail=3.); zc = n('ShaderNodeMapRange', i0=s.outputs[2], i1=-.75, i2=-.25); c = n.ramp(zc.outputs[0], [(0, '#b98a55'), (1, '#f0d29a')])
h = n.math('ADD', n.math('MULTIPLY', nz.outputs[0], .25), n.math('MULTIPLY', n2.outputs[0], 2.)); b = n('ShaderNodeBsdfPrincipled', Roughness=.95, i0=c); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.45, Distance=.05, Height=h).outputs[0]); n.set(o, 0, b.outputs[0])
rg(BEACH, mesh('kum', V, [(i*250+j, (i+1)*250+j, (i+1)*250+j+1, i*250+j+1) for i in range(229) for j in range(249)], m_san))
m_sea, n, o = newmat('sea'); g = n('ShaderNodeNewGeometry'); tv = n('ShaderNodeValue'); tv.name = 'T'; mp = n('ShaderNodeVectorMath', dict(operation='ADD'), i0=g.outputs[0], i1=n('ShaderNodeCombineXYZ', i0=tv.outputs[0], i2=tv.outputs[0]).outputs[0]); n1 = n('ShaderNodeTexNoise', Vector=mp.outputs[0], Scale=.9, Detail=3.)
ds = n('ShaderNodeVectorMath', dict(operation='DISTANCE'), i0=g.outputs[0], i1=(0, 1, -.5)).outputs[1]; c = n.ramp(n('ShaderNodeMapRange', i0=n.math('ADD', ds, n.math('MULTIPLY', n1.outputs[0], 1.6)), i1=11., i2=46.).outputs[0], [(0, '#f4fffb'), (.035, '#8ff0dc'), (.25, '#29bfc6'), (1, '#1576b8')])
b = n('ShaderNodeBsdfPrincipled', Roughness=.12, i0=c); n.set(b, 'Coat Weight', .4); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.35, Distance=.25, Height=n1.outputs[0]).outputs[0]); n.set(o, 0, b.outputs[0]); rg(BEACH, mesh('sea', [(-95, -95, -.55), (95, -95, -.55), (95, 95, -.55), (-95, 95, -.55)], [(0, 1, 2, 3)], m_sea, smooth=False))
dome('gok', skymat('gok', [(0, '#ffe3bd'), (.16, '#a6e2f2'), (.55, '#4fb4ee'), (1, '#2f86dc')], -2, 62, '#ffffff', .045, .82), BEACH)
SKY = Vector((0, 40, 27)); SR = 9.; sk = empty('sk'); sk.location = SKY; sk.rotation_euler = (.42, 0, 0); rg(BEACH, tube('skr', circ(SR, 90), 1.15, m_chr, sk, True)); rg(BEACH, tube('skr2', circ(SR+1.2, 90, .3), .75, m_wh, sk, True)); rg(BEACH, slab('skh', (SR+.7, -1.3, -1.6), (SR+1.8, -.5, 1.6), m_chr, .3, sk))
m_lf = pbr('lf', '#3fae4e', .5, Coat_Weight=.3); m_lf2 = pbr('lf2', '#62c45a', .5, Coat_Weight=.3); m_trk = pbr('trk', '#a97a4c', .85)
def palm(x, y, H, lean, sc=1.):
    e = empty('palm'); P = bez([(0, 0, -.4), (lean*.1, 0, H*.4), (lean*.5, 0, H*.75), (lean, 0, H)], 60); tube('pt', P, (.30-.12*np.linspace(0, 1, 60))*(1+.16*(np.linspace(0, 14, 60) % 1)), m_trk, e); top = P[-1]; lv = []
    for k in range(10):
        a = TAU*k/10+.2; l = empty('yp', e); l.location = top; L = 3.1+.4*sn(k*3); t = np.linspace(0, 1, 26); V, F = [], []
        for i, u in enumerate(t):
            w = .62*sn(pi*min(1, u*.92+.08))**.7*(1 if i % 2 else .62); c = np.array([L*u*(1-.12*u), 0, 1.0*u-2.35*u*u]); V += [c+np.array([.10*w, w, -.28*w]), c, c+np.array([.10*w, -w, -.28*w])]
        for i in range(25): F += [(i*3, i*3+1, i*3+4, i*3+3), (i*3+1, i*3+2, i*3+5, i*3+4)]
        mesh('yl', V, F, (m_lf, m_lf2)[k % 2], l, smooth=False); l.rotation_euler = (0, .12*sn(k*2), a); lv.append(l)
    for k in range(3): sphere('hc', .26, pbr('hc', '#6b4226', .8), e, top+np.array([.28*cs(k*2.1), .28*sn(k*2.1)-.1, -.25]), 24)
    e.location = (x, y, gz_(x, y)); e.scale = (sc,)*3; rg(BEACH, e); return lv
PLM = palm(-4.2, 3.6, 7.2, 1.6)+palm(5.0, 5.2, 6.0, -1.3)
def semsiye(x, y):
    e = empty('sms'); tube('sd', [(0, 0, -.3), (0, 0, 3.5)], .06, m_wh, e); mm = [pbr('s1', '#ff5d5d', .7), pbr('s2', '#fff6e6', .7)]; K_ = 10
    for k in range(K_):
        V, F = [], []
        for i in range(9):
            for j in range(9): a = TAU*(k+j/8)/K_; r = 1.9*i/8; V.append((r*cs(a), r*sn(a), 3.55-.9*(i/8)**1.8-.10*sn(pi*j/8)*(i/8)*-1))
        for i in range(8): F += [(i*9+j, i*9+j+1, (i+1)*9+j+1, (i+1)*9+j) for j in range(8)]
        mesh('sk_', V, F, mm[k % 2], e)
    e.location = (x, y, gz_(x, y)); e.rotation_euler = (.12, -.16, 0); rg(BEACH, e); return e
SMS = semsiye(3.1, 1.6)
def sezlong(x, y, rz):
    e = empty('sz'); w = pbr('szw', '#c98a4e', .6); 
    for k in (-1, 1): tube('sa', [(k*.5, -1.0, .12), (k*.5, .15, .42), (k*.5, .95, 1.45)], .05, w, e); tube('sb', [(k*.5, .55, 0), (k*.5, -.2, .38)], .045, w, e)
    P = bez([(0, -.95, .16), (0, .0, .25), (0, .2, .5), (0, .92, 1.42)], 24)
    for q in range(5): x0 = -.45+.18*q; mesh('sf', [p+np.array([x0+d, 0, 0]) for p in P for d in (0, .18)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(23)], pbr('sf', ['#2fb6c4', '#fff6e6'][q % 2], .9), e)
    e.location = (x, y, gz_(x, y)); e.rotation_euler = (0, 0, rz); rg(BEACH, e); return e
SZL = sezlong(2.45, .2, .25)
top_ = [sphere('tp', .55, pbr('tp', c, .3, Coat_Weight=.6), None, (0, 0, 0), 48) for c in ('#ffffff',)]
m_top2, n, o = newmat('tpm'); tc = n('ShaderNodeTexCoord'); s = n('ShaderNodeSeparateXYZ', i0=tc.outputs[3]); a_ = n.math('FRACT', n.math('ADD', n.math('DIVIDE', n.math('ARCTAN2', s.outputs[1], s.outputs[0]), TAU), .5)); rp = n('ShaderNodeValToRGB', i0=a_); rp.color_ramp.interpolation = 'CONSTANT'; el = rp.color_ramp.elements
while len(el) < 6: el.new(.5)
for q, (x, c) in enumerate(zip(el, ['#ff5a5a', '#ffffff', '#ffd23c', '#ffffff', '#3f9cf0', '#ffffff'])): x.position = q/6; x.color = lin(c)
b = n('ShaderNodeBsdfPrincipled', Roughness=.25, i0=rp.outputs[0]); n.set(b, 'Coat Weight', .7); n.set(o, 0, b.outputs[0]); top_[0].data.materials[0] = m_top2; rg(BEACH, top_[0])
# tabela + kayip esyalar
tb = empty('tb'); m_tht = pbr('tht', '#b9814a', .75); slab('t0', (-.10, -.05, -.4), (.10, .10, 2.3), m_tht, .03, tb); slab('t1', (-1.25, -.12, 1.45), (1.25, .02, 2.25), pbr('th2', '#d49a5c', .75), .06, tb)
def yazi(t, sz, x, z):
    c = bpy.data.curves.new('yz', 'FONT'); c.body = t; c.size = sz; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .02; c.bevel_depth = .012; c.materials.append(pbr('yz', '#fff6e2', .6)); o = link(bpy.data.objects.new('yz', c), tb); o.location = (x, -.14, z); o.rotation_euler = (pi/2, 0, 0); return o
yazi('TEKLER', .42, 0, 2.03); yazi('ADASI', .36, 0, 1.68); tb.location = (-1.75, .9, gz_(-1.75, .9)); tb.scale = (1.12,)*3; tb.rotation_euler = (0, -.05, .22); rg(BEACH, tb)
km = empty('km'); slab('k0', (-.28, -.10, -.2), (.28, .10, 1.45), m_dark, .07, km); [sphere('kb', .055, pbr('kb', ['#ff5a5a', '#e9edf2', '#e9edf2'][k % 3], .4), km, (-.14+.14*(k % 3), -.11, .2+.18*(k//3)), 14, (1, .5, 1)) for k in range(18)]; km.location = (.55, 2.4, -.1); km.rotation_euler = (-.12, .22, .3); rg(BEACH, km)
kl = empty('kl'); tube('kg', [(0, 0, -.2), (0, 0, 1.5)], .11, pbr('kg', '#ffc93c', .4, Coat_Weight=.4), kl); tube('kg2', [(0, 0, 1.5), (0, 0, 1.68)], .115, m_metal, kl); sphere('kg3', .12, m_nose, kl, (0, 0, 1.72), 20); kl.location = (1.1, 3.9, 0); kl.rotation_euler = (.1, -.25, 0); rg(BEACH, kl)
# hindistan cevizi kokteyli
kk = empty('kk'); sphere('kk0', .24, pbr('kk0', '#7a4a28', .85), kk, (0, 0, .2), 32); tube('kk1', [(0, 0, .30), (0, 0, .385)], .19, pbr('kk1', '#fffaf0', .5), kk); tube('kk2', bez([(.05, 0, .35), (.08, 0, .6), (.1, 0, .7), (.24, -.05, .74)], 12), .018, m_frm, kk); mesh('kk3', [(-.08, 0, .82)]+[(-.08+.20*cs(TAU*j/12), .20*sn(TAU*j/12), .68) for j in range(12)], [(0, 1+j, 1+(j+1) % 12) for j in range(12)], pbr('kk3', '#ffd23c', .6), kk, smooth=False); tube('kk4', [(-.08, 0, .35), (-.08, 0, .82)], .009, m_tht, kk); KK = [q for q in tree(kk) if q.type != 'EMPTY']
# kum patlamasi, kalpler
kmp = [(sphere('kmp', 1, m_san, None, seg=10), rng.uniform(0, TAU), rng.uniform(.4, 1.6), rng.uniform(.010, .042), rng.uniform(.6, 1.4)) for _ in range(110)]; KMP = [q[0] for q in kmp]
def hmesh(R, D):    # yuvarlak kalp
    def fn(P): x, y, z = P[..., 0]/R, P[..., 1]/D, P[..., 2]/R; return ((x*x*1.15+2.2*y*y+z*z-1)**3-x*x*z**3-.0*y)*.05
    return fn
m_hrt = pbr('hrt', '#ff3f64', .25, Coat_Weight=.8, Emission_Color='#ff3f64', Emission_Strength=.35); hrt = [sdf('hrt', hmesh(.13, .13), (-.19, -.12, -.19), (.19, .12, .19), .008, m_hrt) for _ in range(7)]
def hearts(f, f0, base, k=7, gap=5, sp=.6, z=1.3, sc=1.):
    for i, o in enumerate(hrt[:k]):
        u = (f-f0-i*gap)/30; o.hide_render = not 0 < u < 1
        if 0 < u < 1: o.location = Vector(base)+Vector((sp*sn(i*2.3)+.10*sn(u*7+i), -.15, z*u)); o.rotation_euler = (0, .25*sn(u*6+i), .3*sn(i)); o.scale = (sc*(sn(pi*min(1, u*1.04))**.5+.01),)*3
def kumla(f, f0, base, pw=1.):
    for o, a, v, r, h in kmp:
        u = (f-f0)/20; o.hide_render = not 0 < u < 1
        if 0 < u < 1: z = base[2]+pw*(3.0*h*u-3.6*u*u); o.hide_render = bool(z < base[2]-.15); o.location = (base[0]+cs(a)*v*pw*u*1.4, base[1]+sn(a)*v*pw*u*1.2, z); o.scale = (r*pw**.5,)*3
# DEV AYAK
m_ten, n, o = newmat('ten'); tc = n('ShaderNodeTexCoord'); nz = n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=.8, Detail=4.); b = n('ShaderNodeBsdfPrincipled', Roughness=.45, i0=n.ramp(nz.outputs[0], [(.3, '#e8926f'), (.55, '#f6b590'), (.75, '#ffc9a6')])); n.set(b, 'Coat Weight', .15); n.set(b, 'Sheen Weight', .2); n.set(b, 'Normal', n('ShaderNodeBump', Strength=.12, Distance=.08, Height=n('ShaderNodeTexNoise', Vector=tc.outputs[3], Scale=9., Detail=3.).outputs[0]).outputs[0]); n.set(o, 0, b.outputs[0])
ay = empty('ayak')
def ayf(P):
    d = smin(ell(P, (.05, 2.3, .85), (2.12, 2.3, 1.05)), ell(P, (0, 4.6, 1.2), (1.45, 1.7, 1.35)), .6); d = smin(d, cone(P, (0, 4.2, 1.9), (0, 4.9, 13.5), 1.30, 1.75), .9)
    for k in (-1, 1): d = smin(d, np.linalg.norm(P-np.array([k*1.25, 4.4, 2.6]), axis=-1)-.38, .45)
    return np.maximum(d, -P[..., 2]-.05)
sdf('ay0', ayf, (-2.8, -.4, -.2), (2.8, 7., 13), .085, m_ten, ay); PRM = []; m_trn = pbr('trn', '#ffd9c8', .2, Coat_Weight=.8)
for x, r, y0, L in ((-1.36, .74, .10, 1.25), (-.30, .53, -.05, 1.25), (.52, .48, .05, 1.12), (1.22, .44, .28, 1.0), (1.84, .40, .62, .85)):
    e = empty('pr', ay); e.location = (x, y0+.7, r*.86); sdf('prm', lambda P: smin(cone(P, (0, 1.0, 0), (0, -L*.62, 0), r*.86, r*.80), ell(P, (0, -L*.78, -.02), (r, r*.92, r*.90)), r*.35), (-r*1.4, -L-r*1.2, -r*1.4), (r*1.4, 1.+r*1.2, r*1.4), r/14, m_ten, e)
    nl = sphere('trn', 1, m_trn, e, (0, -L*.78-r*.50, r*.42), 32, (r*.52, r*.34, r*.42)); nl.rotation_euler = (.65, 0, 0); PRM.append(e)
bnt = tube('bnt', [(-.55*.93, -.55, .0)]*2, .01, m_ten, PRM[1]); bnt.hide_render = True
yb = empty('yb', PRM[3]); m_yb = pbr('ybm', '#e0a271', .7); a = np.linspace(0, TAU, 40, False); tube('yb1', np.c_[.405*np.cos(a), np.full(40, -.22), .40*np.sin(a)], .10, m_yb, yb, True)
for k in range(9): x = rng.uniform(-.35, .35); y = rng.uniform(-.55, .0); tube('kil', bez([(x, y, .56), (x, y-.05, .70), (x+.06, y-.16, .80), (x+.10, y-.30, .78+.03*sn(k))], 8), np.linspace(.014, .003, 8), m_thr, PRM[0])
for k in range(26): a = rng.uniform(-pi, 0); z = rng.uniform(3.6, 9.5); y = 4.2+.7*(z-1.9)/11.6; r = 1.30+.45*(z-1.9)/11.6; c = np.array([r*cs(a), y+r*sn(a), z]); d = np.array([cs(a), sn(a), 0]); tube('kil', bez([c, c+d*.12, c+d*.24+np.array([0, 0, -.12]), c+d*.28+np.array([0, 0, -.35])], 8), np.linspace(.018, .004, 8), m_thr, ay)
AYAK = [q for q in tree(ay) if q.type != 'EMPTY' and q != bnt]

# ---------------------------------------------------------------- isik
sun = bpy.data.lights.new('sun', 'SUN'); suno = link(bpy.data.objects.new('sun', sun))
LR = empty('lr'); kf = area('ckf', (5, -8, 7), (0, 0, 1), 5, 100, (1, 1, 1)); kr_ = area('ckr', (-4, 5, 7), (0, 0, 1), 4, 100, (1, 1, 1)); kf.parent = kr_.parent = LR
pl = bpy.data.lights.new('cpl', 'POINT'); pl.shadow_soft_size = .6; plo = link(bpy.data.objects.new('cpl', pl)); pl2 = bpy.data.lights.new('cp2', 'POINT'); pl2.shadow_soft_size = .8; pl2o = link(bpy.data.objects.new('cp2', pl2)); LGT = [suno, kf, kr_, plo, pl2o]
nt = scn.world.node_tree
for l in list(nt.links):
    if l.to_node.name == 'BG' and l.to_socket.name == 'Color': nt.links.remove(l)
bg = nt.nodes['BG']
def env(se, sc, sd, sa, bc, be, kfe=0., kfc=(1, 1, 1), kre=0., krc=(1, 1, 1), lr=(0, 0, 0), p=0., pc=(1, 1, 1), pp=(0, 0, 0), p2=0., p2c=(1, 1, 1), p2p=(0, 0, 0)):
    show(LGT, True); sun.energy = se; sun.color = sc; sun.angle = sa; suno.rotation_euler = (-Vector(sd)).to_track_quat('-Z', 'Y').to_euler(); bg.inputs[0].default_value = lin(bc); bg.inputs[1].default_value = be
    kf.data.energy = kfe; kf.data.color = kfc; kr_.data.energy = kre; kr_.data.color = krc; LR.location = lr; pl.energy = p; pl.color = pc; plo.location = pp; pl2.energy = p2; pl2.color = p2c; pl2o.location = p2p
for m in bpy.data.materials:
    try: m.cycles.emission_sampling = 'NONE'
    except Exception: pass
NEWO = [o for o in col.objects if o.type not in ('EMPTY', 'CAMERA', 'LIGHT') and not o.hide_render]+BUB

# ================================================================ ANIMASYON
CUT5 = (84, 140, 196, 248, 286, 346, 396, 434, 466, 538); END = 624
def hop(f, f0, per, h): u = ((f-f0)/per) % 1; z = h*4*u*(1-u); return z, .10*sn(pi*u)-.20*max(0, 1-min(u, 1-u)*7)
CPOS = [(-1.75, -1.6, .35, 1.0), (1.55, -1.5, -.30, .95), (-3.0, -2.4, .5, 1.05), (.75, -2.3, -.15, .58), (3.05, -1.6, -.5, 1.18), (-.65, -.4, .1, .98)]
def crowd(f, mode='dans', look=(0, 0), skip=(), **kw):
    for i, (s, (x, y, yaw, sc)) in enumerate(zip(CROWD, CPOS)):
        if i in skip: s.hide(); continue
        z, sq = hop(f, i*3.1, 13 if mode == 'dans' else 9, .28 if mode == 'dans' else .55); d = dict(pos=(x, y, gz_(x, y)+z), yaw=yaw+.25*sn(f*.12+i), sc=sc, sq=sq, bx=.42*sn(f*TAU/26+i*1.3), lid=.08+max(0, 1-abs((f+i*17) % 61-5)/2.5)*.9, mo=.55+.35*sn(f*.4+i), mw=1.35, gx=look[0], gz=look[1], pup=.52, glas=0. if i in (0, 4) else None, bh=.4)
        d.update({k: (v(i, d[k]) if callable(v) else v) for k, v in kw.items()}); s.pose(**d)
def pose(f):
    sh = sum(f > c for c in CUT5)+1; k_ = lambda *k: float(K(f, *k)); bl = lambda c, w=3.: max(0, 1-abs(f-c)/w); fl = lambda p, w=3.: ex(-max(0, f-p)/w)*(f >= p)
    show(NEWO, False); show(ROOM, sh in (1, 2, 9)); show(DRUM, sh == 3); show(LINE, sh in (4, 8)); show(BEACH, sh in (5, 6, 7, 10, 11)); P_ = m_por.node_tree.nodes; P_['T'].outputs[0].default_value = f*.30; P_['E'].outputs[0].default_value = 1.
    m_sea.node_tree.nodes['T'].outputs[0].default_value = f*.012; por.rotation_euler = (0, 0, 0); tear.hide_render = True; show(PGB, sh in (4, 8)); kapi.rotation_euler = (0, 0, 0); dr1.rotation_euler = (0, 0, 0); pt.scale = (1,)*3; show(kop, sh in (2,)); knob.rotation_euler = (0, 0, 0); mk.location = (0, 0, 0)
    t_ = (-2.35, -2.3) if sh == 11 else (-1.75, .9); tb.location = (*t_, gz_(*t_)); tb.scale = ((.72,)*3 if sh == 11 else (1.12,)*3); SMS.location.x = 4.6 if sh == 11 else 3.1; SZL.location.x = 3.5 if sh == 11 else 2.45
    for i, l in enumerate(PLM): l.rotation_euler[1] = .12*sn(i*2)+.05*sn(f*.09+i)
    top_[0].location = (-2.2+.3*sn(f*.05), -3.4, gz_(-2.2, -3.4)+.52); top_[0].rotation_euler = (.5, .06*f*0+.3*sn(f*.05), .4)
    beach = lambda e=1., dim=0.: env(3.3*(1-.72*dim), (1, .90, .74), (-5, -8, 9), .05, '#bfe0ff', .42*(1-.35*dim), 260*(1-.5*dim), (1, .93, .85), 420*(1-.6*dim), (1, .85, .65), e if isinstance(e, tuple) else (0, 0, 0))
    room = lambda **k: env(1.25, (1, .93, .80), (-6, -8, 9), .10, '#d8ecff', .26, 170, (1, .95, .88), 60, (.8, .9, 1), (0, -1, 1), **k)
    if sh == 1:       # ayrilmaz ikili
        nz_ = k_((32, 0), (39, 1), (52, 1), (57, 0)); cr = k_((59, 0), (64, 1), (66, 0)); J = max(0, min(1, (f-65)/13)); kp = k_((76, 0), (83, 1)); z, sq = hop(f, 1, 10, .30) if f < 31 else (0, 0); kapi.rotation_euler = (0, 0, -1.95*(1-kp**1.6)); room(p=60, pc=(.7, .85, 1), pp=(0, 3.6, 4.2))
        for s, k in ((A, -1), (B, 1)):
            x = k*(.44-.04*nz_); s.pose(pos=(x*(1-.15*J), -1.3+5.0*J, z+1.95*J+3.9*J*(1-J)), yaw=-k*(.32*(1-nz_)+.14*nz_)+k*.0, sc=1.0, sq=sq-.24*cr+.16*(0 < J < 1)+.03*sn(f*.4)*(f > 31), bx=-k*(.50*nz_+.06*sn(f*.31)), lid=max(.06, .92*nz_, bl(12, 2.5), bl(60, 2.5)*0), gx=-k*k_((1, .55), (28, .55), (30, .8), (58, .8), (62, 0)), gz=k_((57, 0), (62, .3)), mo=.75*(f < 30)*(1 if z > .05 else .6)+.95*(f > 63), mw=1.35, mc=1.25, brow=0, bh=.3+.5*(f > 60), ft=.25*(z > .1)+.35*(0 < J < 1), tilt=.35*sn(pi*J))
        hearts(f, 34, (0, -1.7, 1.75), 4, 5, .35, 1.5, 1.5); sh_ = .05*fl(83, 2)*sn(f*3); camera((.35-.004*f, -8.9+.012*f, 1.75), (0, 0, 2.18+sh_), 39, 7.6, 3.5)
    elif sh == 2:     # yikama
        g = f-84; th = .05*g+.0032*g*g*1.0; glo = k_((116, 0), (134, 1)); pull = k_((124, 0), (141, 1)); j = .035*sn(f*2.9); dr1.rotation_euler = (0, -th*1.0, 0)
        for s, k in ((A, 0), (B, pi)):
            a = th+k; R_ = .80*(1-.55*pull*(s is A)); c = Vector((R_*cs(a), 3.05+1.3*pull*(s is A), MZ+R_*sn(a)*.92)); ro = -a; q = Matrix.Rotation(ro, 3, 'Y') @ Vector((0, 0, .80)); shk = f > 122
            s.pose(pos=c-q, roll=ro, sc=1.0, bx=.35*sn(g*.2+k), ft=.3*sn(g*.4), gx=.8*sn(f*.7+k)*(not shk), gz=.8*cs(f*.7+k)*(not shk), pup=.45 if not shk else .24, mo=.8+.2*sn(f*.6), mw=1.4 if not shk else 1., mc=-1. if shk else 1.4, lid=.05, bh=.6, brow=1.3*shk, wob=.10, wp=g*.5)
        show(BUB, True)
        for o, a, r, q, y in bub: a_ = a+th*.55; o.location = (r*cs(a_), 2.55+.6*abs(y), MZ+r*sn(a_)*.95+.08*sn(g*.2+a)); o.scale = (q,)*3
        por.hide_render = glo < .02; por.location = (0, 5.35, MZ); por.scale = (1.62*glo+.001,)*3; P_['E'].outputs[0].default_value = 1.5
        room(p=110, pc=(.62, .85, 1), pp=(0, 2.9, MZ+1.2), p2=130*glo, p2c=(1, .6, .8), p2p=(0, 4.6, MZ)); camera((j, -5.6+.022*g, MZ+.02+j*.7), (0, 2, MZ+.05), 42, 8.2-.022*g, 4., .02*sn(f*1.7))
    elif sh == 3:     # girdap yutuyor
        dr2.rotation_euler = (0, -.05*(f-140), 0); op = k_((186, 1), (192, 0)); gone = max(0, min(1, (f-178)/7))**1.6; stc = 1+1.5*k_((146, 0), (176, 1))+.06*sn(f*2.1); w = sn(f*1.9)*.05
        por.hide_render = op < .02; por.location = (0, 5.6, .6); por.scale = ((2.7+.12*sn(f*.6))*op+.001,)*3; P_['E'].outputs[0].default_value = 1.7
        env(0, (1, 1, 1), (0, 0, 1), .1, '#5a6aa8', .10, 0, lr=(0, 0, 0), p=520+260*(1-op), pc=(.80, .86, 1), pp=(1.2, -5.6, 2.6), p2=560*op, p2c=(1, .55, .75), p2p=(0, 3.9, .7))
        P0 = Vector((.62, -.55, -.75)); P1 = Vector((0, 5.4, .5))
        if gone < 1: A.pose(pos=P0.lerp(P1, gone)+Vector((w, 0, w)), tilt=-.92-.5*gone, roll=-.12, sc=1.05*(1-.93*gone), st=stc, tap=.35*(stc-1)/1.5, gx=-.55, gz=k_((141, .1), (150, -.5)), pup=.20, mo=1.05+.1*sn(f*1.3), mc=-1., mw=1., brow=1.5, bh=1., lid=0., wob=.10, wp=f*.9, ft=.4*sn(f*1.2))
        else: A.hide()
        ln = k_((146, 0), (160, 1), (178, 1), (184, 0)); sad = k_((188, 0), (194, 1)); zb = hop(f, 141, 6, .12)[0]*(f < 184)
        B.pose(pos=(-.78+.25*ln, -1.0+.35*ln, -1.75+zb), sc=1.05, yaw=k_((141, .85), (184, 1.15), (196, .25)), bx=.55*ln-.0, by=.2*ln, tilt=-.12*ln, gx=.5*(1-sad), gz=.15*(1-sad), pup=k_((178, .28), (186, .17)), mo=k_((141, 1), (182, 1.05), (188, .35)), mc=-1.2, mw=.9, brow=1.5, bh=1., lid=max(0, bl(190, 2)), sq=-.10*k_((184, 0), (190, 1)))
        show(BUB, True)
        for i, (o, a, r, q, y) in enumerate(bub): u = ((f-140)/40*(.6+y*.3)+i*.13) % 1; rr = (2.4+r*.4)*(1-.8*u); o.location = (rr*cs(a+u*3), -4+9*u, .3+rr*sn(a+u*3)); o.scale = (q*(1-u*.6)*(op if f > 184 else 1)+.001,)*3
        camera((.05+w*.6, -6.6, 1.15+w*.4), (.05, 0, -.10), 46, 6.2, 3.5, .06*sn(f*.35))
    elif sh in (4, 8): # ipte yalniz
        pt.scale = (1,)*3; g = f-197; swg = .05*sn(f*.09); env(1.1, (1, .72, .62), (-7, -5, 4), .1, '#8f9ad0', .42, 180, (.85, .85, 1), 260, (1, .62, .55), (0, 0, 3)); top = LZ-.08; HT = RF+RB+L3
        def hang(s, x, sw, **k): s.pose(pos=(x, 0, top-HT), roll=sw, piv=HT, pinch=.62, **k)
        for i, (s, x) in enumerate(((D1, -1.12), (D2, -.50))):
            k = 1-2*i
            if sh == 4: hang(s, x, .05*sn(f*.09+.2)+0*k, bx=0, yaw=k*.25, gx=k*.6, gz=0, lid=.5+.45*k_((200, 0), (212, 1), (232, 1), (240, .6)), mc=1.3, mw=1.1, pup=.55, ft=.1*sn(f*.2+i))
            else: hang(s, x, .04*sn(f*.2), yaw=.45, gx=.75, gz=.3*(f > 420), lid=.02, mo=.45, mc=-1., mw=.8, pup=.30, bh=1., brow=.4, ft=0)
        if sh == 4:
            lk = k_((206, 0), (213, 1), (222, 1), (229, 0)); sg = k_((226, 0), (231, 1), (240, 0)); hang(B, XB, swg, yaw=.10+.35*lk, gx=.85*lk-.05, gz=-.45*(1-lk)+.05*lk, lid=max(.30+.18*sg, bl(203), bl(224)), mc=-1.3, mw=.8, pup=.60, brow=1.6, bh=.3, st=1.02+.03*sg, ft=-.05)
            u = (f-230)/14; tear.hide_render = not 0 < u < 1.6
            if 0 < u: tear.location = (XB+.19+.02*u, -.40-.02*u, top-.62-.10*u-1.6*max(0, u-.4)**2); tear.scale = (min(1, u*3),)*3
            e_ = PG[2]; e_.rotation_euler = (0, .25*sn(f*.09), 0); camera((.0+.003*g, -9.6+.012*g, 3.1), (.0+.002*g, 0, 3.42), 33, 9.5, 2.8)
        else:
            g = f-396; amp = k_((404, 0), (424, 1.15)); fly = max(0, (f-425)/9); sw = amp*sn((f-404)*TAU/9.8*.98) if f < 425 else 0.; det = k_((398, 0), (402, 1))
            if fly == 0: hang(B, XB, sw, yaw=.05, gx=0, gz=k_((397, -.4), (401, .15)), lid=max(.22*(1-det)+.16*det, bl(399, 2.5)), mc=-.8+1.3*det, mw=.9, pup=.42, brow=-1.7*det+1.4*(1-det), bh=.0, ft=.3*sw, bx=.25*sn((f-406)*TAU/9.8)*amp)
            else: B.pose(pos=(XB+.9*fly+.3, -1.6*fly, top-HT+.5+4.6*fly), roll=.7+3.2*fly, piv=.8, st=1.18, mo=1., mw=1.3, brow=-1.5, lid=.05, pup=.42, bh=.2, ft=.4)
            pgB.location = (XB+1.6*fly, -.6*fly, LZ-.02+2.2*fly-3.5*fly*fly); pgB.rotation_euler = (0, 5*fly, 3*fly); j = .04*fl(425, 3)*sn(f*3); camera((.06, -9.2+.012*g, 3.1+j), (.10+.10*fly, 0, 3.42+j+.2*fly), 33, 9.1, 2.8)
    elif sh == 5:     # kuma cakilis
        beach(); por.hide_render = False; por.parent = None; y0 = -5.; u = min(1, (f-249)/8); out = max(0, min(1, (f-273)/9)); g0 = gz_(0, y0); wg = (f >= 257)*(f < 273); up = out
        z = g0+.95+(1-u**1.3)*6.5 if f < 257 else g0+.95+.05*fl(257, 3)*sn(f*2); pr = k_((268, 0), (272, 1), (273, 0))
        if out == 0: A.pose(pos=(0, y0, z), roll=pi, yaw=.7, sc=1.05, sq=.12*(f < 257)-.25*fl(257, 2.5)-.14*pr, ft=.55*sn(f*1.5)*wg, mo=1., mc=-1., lid=0, bx=.10*sn(f*1.1)*wg, piv=0)
        else: A.pose(pos=(0, y0-.25*out, g0+.95*(1-out)+2.2*out*(1-out)), roll=pi*(1+out), piv=0.8*(1-out) if False else 0., yaw=.7*(1-out)+.12*out, sc=1.05, sq=-.24*fl(282, 3), pup=.40, lid=max(.05, bl(285, 2)), gx=.8*sn(f*.8), mo=.35, mw=.7, bh=.6, bx=.15*sn(f*1.4)*(f > 282))
        A.root.location.z += 0; kumla(f, 257 if f < 272 else 273, (0, y0, g0), 1.15); j = .10*fl(257, 3)
        CROWDx = [s.hide() for s in CROWD]; camera((.3, y0-6.6, 1.15+j*sn(f*3)), (0, y0, 1.38+j*cs(f*2.7)), 32, 6.5, 2.2)
    elif sh == 6:     # adanin tanitimi
        beach(); por.hide_render = False; g = f-287; back_ = k_((322, 0), (330, 1)); crowd(f); A.pose(pos=(.15, -6.9, gz_(.15, -6.9)+.35*max(0, sn((f-330)*.5))*(330 < f < 337)), yaw=pi*.93*(1-back_)+.15*back_, sc=1.05, sq=-.10*fl(287, 5)+.05*sn(f*.4)*back_, gx=.2, gz=.1, pup=.62, mo=.95*back_, mw=1.4, bh=1., lid=.0, bx=.18*sn(g*.10)*(1-back_))
        u = k_((287, 0), (322, 1)); camera((1.0-.8*u, -12.6-3.4*u, 1.7+1.7*u), (.0, -2.0+1.*u, 2.2+1.35*u), 40+3*u, 7.5+1.5*u, 7.5)
    elif sh == 7:     # tatilde ama yalniz
        beach(); por.hide_render = False; yo = -5.4; g0 = gz_(0, yo); dr = k_((365, 0), (371, 1)); up = k_((378, 0), (385, 1)); sg = k_((372, 0), (377, 1), (384, 0)); crowd(f, look=(0, 0)); show(KK, True); kk.location = (.58, yo-.1, gz_(.58, yo-.1)-.02); kk.scale = (1.25,)*3; kk.rotation_euler = (0, .08, .3)
        z, sq = hop(f, 347, 12, .05) if f < 359 else (0, 0); A.pose(pos=(-.12, yo, g0+z), yaw=.06, sc=1.05, sq=sq*.5+.05*sg-.03*dr, bx=.22*sn((f-347)*TAU/24)*(1-dr)+.10*dr, glas=dr*.95, lid=max(.42*dr*(1-up)+.12*up, bl(380, 2.5)), gx=-.1*up, gz=-.35*dr*(1-up)+.95*up, pup=.60, mo=.35*(1-k_((355, 0), (361, 1))), mw=1.3-.4*dr, mc=k_((358, 1.2), (367, -1.3)), brow=1.7*dr, bh=.4*dr)
        camera((.10, yo-4.9+.010*(f-347), 1.35), (.12, yo, 1.10+.10*up), 34, 4.65, 2.6)
    elif sh == 9:     # makineye dalis
        J = max(0, min(1, (f-437)/10)); kp = k_((446, 0), (452, 1)); fw = k_((455, 0), (459, 1), (464, .5)); kapi.rotation_euler = (0, 0, -1.95*(1-kp**1.6)); s_ = .10*(fl(452, 2)+.5*fw)*sn(f*3)
        if 0 < J and f < 460: P0 = Vector((-3.4, -4.6, 5.6)); P1 = Vector((0, 3.7, 2.55)); ic = k_((452, 0), (460, 1))**1.5; B.pose(pos=P0.lerp(P1, J)+Vector((0, 1.4*ic, 1.0*J*(1-J)+.6*ic)), roll=.5*(1-J), tilt=-1.0*(1-J)-.6*sn(pi*J), yaw=.4*(1-J)+5*ic, sc=1.-.93*ic, st=1.2-.2*J, mo=1., mw=1.3, brow=-1.6, lid=.04, bh=.2, pup=.42, ft=.4)
        por.hide_render = fw < .02; por.location = (0, 5.3, MZ); por.scale = (1.7*fw+.001,)*3; P_['E'].outputs[0].default_value = 1.6+3*fl(457, 3); dr1.rotation_euler = (0, -.3*max(0, f-452), 0); knob.rotation_euler = (0, 2.4*kp, 0); room(p=60+500*fl(457, 4), pc=(1, .75, .85), pp=(0, 2.6, MZ+.3), p2=260*fw, p2c=(1, .6, .8), p2p=(0, 4.4, MZ)); camera((.3, -8.6, 2.5+s_), (0, 1, 3.05+s_), 39, 10.2, 4.5)
    elif sh == 10:    # kavusma
        beach(); por.hide_render = False; yo = -5.0; g0 = gz_(0, yo); u = max(0, min(1, (f-474)/9)); lnd = f >= 483; hg = k_((497, 0), (504, 1)); orb = 2*TAU*max(0, f-504)/46*(1-.0) if f > 504 else 0.; orb = min(orb, TAU*1.0+0) if f > 504 else 0; ce = Vector((0, yo, g0)); jy = max(0, sn((f-497)/7*pi))*(497 < f < 504)*.5; h2, sq2 = hop(f, 504, 11.5, .22) if f > 504 else (0, 0)
        crowd(f, look=(0, .5) if f < 484 else (0, -.2), mode='dans' if not 474 < f < 500 else 'dans')
        for s, k in ((A, -1), (B, 1)):
            r_ = .62*(1-hg)+.36*hg; a = (0 if k == 1 else pi)+orb; p = ce+Vector((r_*cs(a), r_*sn(a)*.75, jy+h2)); fy = k*0
            if s is A: d = dict(yaw=k_((467, .05), (487, .05), (491, .75), (497, .75), (504, .25)), gx=k_((467, 0), (485, .2), (489, .8), (504, .8)), gz=k_((467, -.4), (471, -.3), (475, .95), (482, .95), (486, 0)), pup=k_((470, .5), (476, .25), (488, .25), (494, .68)), lid=max(k_((467, .30), (473, .02)), .95*k_((503, 0), (507, 1))), mc=k_((467, -1.2), (486, -1.2), (494, 1.4)), brow=k_((467, 1.5), (490, 1.2), (494, 0)), mo=.55*k_((473, 0), (476, 1), (486, 1), (489, .2))+.95*k_((493, 0), (497, 1), (504, 1), (508, 0)), mw=k_((486, .8), (494, 1.4)), sq=-.12*fl(483, 3), bh=.5)
            else: d = dict(yaw=k_((484, .0), (491, -.75), (497, -.75), (504, -.25)), roll=(1-u)*4.4, gx=k_((485, 0), (489, -.8)), gz=0., pup=k_((484, .25), (490, .25), (494, .68)), lid=max(.02, bl(488, 2.5), .95*k_((503, 0), (507, 1))), mc=k_((487, -1), (493, 1.4)), mo=k_((484, 1), (488, .2), (493, .2), (497, 1), (504, 1), (508, 0)), mw=1.35, sq=-.30*fl(483, 3), bh=.5, piv=.7)
            if s is B and not lnd: p = p+Vector((1.2*(1-u), 2.0*(1-u), 7.5*(1-u**1.5)))
            if s is B and f < 474: s.hide(); continue
            if f > 504: d['yaw'] = d['yaw']+0*orb; d['sq'] = sq2; d['bx'] = -.55*cs(a); d['ft'] = .2
            else: d['bx'] = -k*(.55*hg)
            s.pose(pos=p, sc=1.05, **d)
        fsh = fl(473, 4); P_['E'].outputs[0].default_value = 1+3*fsh; kumla(f, 483, (.62, yo, g0), .9); hearts(f, 499, (0, yo-.3, g0+1.65), 7, 4, .75, 1.3, 1.35); j = .06*fl(483, 3)*sn(f*3)
        u_ = k_((467, 0), (483, 1)); camera((.0, yo-7.6+.9*u_, 1.55+j), (0, yo, 2.35-.95*u_+j), 38-4*u_, 7.3-.9*u_, 2.6)
    elif sh == 11:    # DEV AYAK
        dim = k_((553, 0), (561, 1)); yo = -5.0; hit = 565; beach(dim=dim*.85); por.hide_render = False; dn = k_((561, 0), (565, 1)); show(AYAK, f > 560); ay.scale = (1.22,)*3; ay.location = (.10, .75, 17*(1-max(0, min(1, (f-560)/5))**1.7)-.12); wig = k_((586, 0), (589, 1)); jp = max(0, sn((f-hit)/9*pi))*(hit < f < hit+9)*.75; trn = k_((573, 0), (583, 1), (601, 1), (605, 0)); scr = f >= 605; ju = max(0, sn((f-605)/6.5*pi))*(605 < f)*.55
        for i, e in enumerate(PRM): e.rotation_euler = (-(.10+.42*max(0, sn((f-588)*.62-i*.75)))*wig, 0, .05*sn(f*.5+i)*wig)
        lk = k_((552, 0), (558, 1)); fz = hit <= f
        def cr(i, v): return v
        x_ = lambda i: CPOS[i][0]
        for i, (s, (x, y, yaw, sc)) in enumerate(zip(CROWD, CPOS)):
            x = x*1.0+(.55 if x > 0 else -.55)*1.0; y = [-3.4, -3.3, -3.9, -4.5, -3.5, -3.6][i]; x = [-1.62, 1.40, -2.30, 1.95, 2.30, -.98][i]; sc = sc*.92
            if i == 5: x = -.95; y = -3.0
            z, sq = hop(f, i*3.1, 12, .28) if f < 554 else (jp*(.8+.1*i)+ju*(1+.12*sn(i*3)), 0); di = 1 if x > 0 else -1
            s.pose(pos=(x*(1+.0*ju), y, gz_(x, y)+z), yaw=yaw*.6*(1-trn)+di*-0.0+trn*(-di)*(-2.55)*1.0, sc=sc, sq=sq-.22*fl(hit+9, 3)-.05*fz+.10*(ju > .1), bx=(.4*sn(f*TAU/24+i) if f < 554 else .10*sn(f*2.3+i)*(scr)), lid=.02 if f > 552 else .10, gx=0, gz=.9*lk*(not fz) + (0 if not fz else .1), pup=.52-.32*lk, mo=(.75 if f < 552 else .55 if not fz else 1.15 if scr else .28), mc=1.3 if f < 552 else -1., mw=1.3 if f < 552 else (1.25 if scr else .6), brow=1.5*lk, bh=.4+.6*lk, glas=(0. if not fz else k_((hit, 0), (hit+5, 1.0))) if i in (0, 4) else None)
        for s, k in ((A, -1), (B, 1)):
            z, sq = hop(f, 539, 12, .16) if f < 552 else (jp+ju, 0); s.pose(pos=(k*.36, yo-.9, gz_(0, yo-.9)+z), yaw=-k*.25*(1-trn)*(not scr)+k*trn*2.65, sc=1.05, sq=sq-.24*fl(hit+9, 3)+.12*(ju > .1), bx=-k*(.42*(1-.75*lk) if not scr else .30)+.06*sn(f*2.7)*scr, lid=max(.02, .95*k_((539, 1), (547, 1), (551, 0))), gx=-k*.2*(1-lk), gz=.9*lk*(not fz), pup=.55-.37*lk, mo=.25*lk*(not scr)+1.2*scr, mw=.8+.5*scr, mc=1.4 if f < 552 else -1., brow=1.5*lk, bh=.4+.6*lk)
        kumla(f, hit, (.25, -1.2, .1), 3.2); hearts(f, 529, (0, yo-1.1, 1.75), 4, 4, .5, 1.1, 1.2) if f < 560 else show(hrt, False); j = .22*fl(hit, 4); camera((.0, -15.2, 4.5+j*sn(f*3.1)), (.0+j*.5*cs(f*2.6), -3, 2.05+j*sn(f*2.9)), 38, 10.6, 9.)
    if sh in (5, 6, 7, 10, 11): por.location = SKY; por.rotation_euler = (.42, 0, 0); por.scale = (SR*1.05,)*3
if __name__ == '__main__': cam.clip_end = 400; calistir(pose)
