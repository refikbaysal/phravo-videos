"""Pofi ve Tosbi 3D: malzemeler, karakter kuklaları ve bahçe (Blender bpy, kodla).

Karakterler elipsoitlerden kurulu "oyuncak" tarzı 3D kuklalardır; her eklem bir boş
nesnedir (pivot). Ön yüz -y yönüne bakar, ayaklar z=0'dadır.
"""
import math
import bpy

R = math.radians


def lin(h, a=1.0):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (*[f(v) for v in c], a)


MAT = {}


def _bsdf(m):
    return m.node_tree.nodes['Principled BSDF']


def mat(ad, renk, rough=0.5, tuy=False, parla=False, emis=0.0, metal=0.0, sss=0.0):
    if ad in MAT:
        return MAT[ad]
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    nt = m.node_tree
    b = _bsdf(m)
    b.inputs['Base Color'].default_value = lin(renk)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (0.05, 0.03, 0.02)
        b.inputs['Subsurface Scale'].default_value = 0.05
    if tuy:
        # yumuşak tüy hissi: sheen + ince gürültü kabartması
        b.inputs['Sheen Weight'].default_value = 0.8
        b.inputs['Sheen Roughness'].default_value = 0.35
        b.inputs['Sheen Tint'].default_value = (1, 0.95, 0.9, 1)
        n = nt.nodes.new('ShaderNodeTexNoise')
        n.inputs['Scale'].default_value = 260
        n.inputs['Detail'].default_value = 6
        bm = nt.nodes.new('ShaderNodeBump')
        bm.inputs['Strength'].default_value = 0.15
        bm.inputs['Distance'].default_value = 0.003
        nt.links.new(n.outputs['Fac'], bm.inputs['Height'])
        nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    if parla:
        b.inputs['Coat Weight'].default_value = 1.0
        b.inputs['Coat Roughness'].default_value = 0.03
    if emis:
        b.inputs['Emission Color'].default_value = lin(renk)
        b.inputs['Emission Strength'].default_value = emis
    MAT[ad] = m
    return m


def mat_desen(ad, r1, r2, olcek=6.0, tip='voronoi', rough=0.5, kabart=0.0, parla=False):
    """İki renk arası desenli malzeme (kabuk, çimen)."""
    if ad in MAT:
        return MAT[ad]
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    nt = m.node_tree
    b = _bsdf(m)
    b.inputs['Roughness'].default_value = rough
    if tip == 'voronoi':
        t = nt.nodes.new('ShaderNodeTexVoronoi')
        t.feature = 'DISTANCE_TO_EDGE'
        cikis = t.outputs['Distance']
    else:
        t = nt.nodes.new('ShaderNodeTexNoise')
        t.inputs['Detail'].default_value = 4
        cikis = t.outputs['Fac']
    t.inputs['Scale'].default_value = olcek
    rmp = nt.nodes.new('ShaderNodeValToRGB')
    e = rmp.color_ramp.elements
    if tip == 'voronoi':
        e[0].position, e[1].position = 0.0, 0.08
        e[0].color, e[1].color = lin(r2), lin(r1)
    else:
        e[0].position, e[1].position = 0.3, 0.7
        e[0].color, e[1].color = lin(r1), lin(r2)
    nt.links.new(cikis, rmp.inputs['Fac'])
    nt.links.new(rmp.outputs['Color'], b.inputs['Base Color'])
    if kabart:
        bm = nt.nodes.new('ShaderNodeBump')
        bm.inputs['Strength'].default_value = kabart
        nt.links.new(cikis, bm.inputs['Height'])
        nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    if parla:
        b.inputs['Coat Weight'].default_value = 0.6
        b.inputs['Coat Roughness'].default_value = 0.1
    MAT[ad] = m
    return m


_KURE = {}


def _kure_mesh(seg):
    if seg not in _KURE:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1)
        o = bpy.context.object
        for p in o.data.polygons:
            p.use_smooth = True
        _KURE[seg] = o.data
        bpy.data.objects.remove(o)
    return _KURE[seg]


def nesne(ad, data, ebeveyn, loc, olc, m, rot=(0, 0, 0)):
    o = bpy.data.objects.new(ad, data)
    bpy.context.collection.objects.link(o)
    o.parent = ebeveyn
    o.location = loc
    o.scale = olc if not isinstance(olc, (int, float)) else (olc, olc, olc)
    o.rotation_euler = rot
    if m is not None:
        if not o.data.materials:
            o.data.materials.append(m)
        o.material_slots[0].link = 'OBJECT'
        o.material_slots[0].material = m
    return o


def kure(ad, ebeveyn, loc, olc, m, rot=(0, 0, 0), seg=48):
    return nesne(ad, _kure_mesh(seg), ebeveyn, loc, olc, m, rot)


def bos(ad, ebeveyn, loc, rot=(0, 0, 0)):
    o = bpy.data.objects.new(ad, None)
    bpy.context.collection.objects.link(o)
    o.parent = ebeveyn
    o.location = loc
    o.rotation_euler = rot
    o.empty_display_size = 0.05
    return o


def silindir(ad, ebeveyn, loc, r, h, m, rot=(0, 0, 0), r2=None, seg=40):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=seg, radius=1, depth=1)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=seg, radius1=1, radius2=r2 / r, depth=1)
    o = bpy.context.object
    o.name = ad
    bpy.ops.object.shade_smooth()
    o.parent = ebeveyn
    o.location, o.scale, o.rotation_euler = loc, (r, r, h), rot
    o.data.materials.append(m)
    return o


def kutu(ad, ebeveyn, loc, olc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name = ad
    mod = o.modifiers.new('bevel', 'BEVEL')
    mod.width, mod.segments = 0.02, 3
    o.parent = ebeveyn
    o.location, o.scale, o.rotation_euler = loc, olc, rot
    o.data.materials.append(m)
    return o


def halka(ad, ebeveyn, loc, R_, r, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, major_segments=48, minor_segments=12)
    o = bpy.context.object
    o.name = ad
    bpy.ops.object.shade_smooth()
    o.parent = ebeveyn
    o.location, o.rotation_euler = loc, rot
    o.data.materials.append(m)
    return o


def egri(ad, ebeveyn, noktalar, kalin, m):
    cu = bpy.data.curves.new(ad, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = kalin
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER')
    sp.bezier_points.add(len(noktalar) - 1)
    for bp, p in zip(sp.bezier_points, noktalar):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(ad, cu)
    bpy.context.collection.objects.link(o)
    o.parent = ebeveyn
    o.data.materials.append(m)
    return o


# ---------------------------------------------------------------- gözler / ağız

def goz(ad, ebeveyn, loc, olc, iris, rot=(0, 0, 0), oran=0.84):
    """Göz: pivot (kırpma = z ölçeği) + bebek (bakış yönü)."""
    pv = bos(ad, ebeveyn, loc, rot)
    beyaz = mat('goz_beyaz', '#FFFFFF', 0.15, parla=True)
    kure(ad + '_beyaz', pv, (0, 0, 0), (olc[0], olc[1], olc[2]), beyaz)
    bb = bos(ad + '_bebek', pv, (0, 0, 0))
    kure(ad + '_iris', bb, (0, -olc[1] * 0.62, 0), (olc[0] * oran, olc[1] * 0.55, olc[2] * oran),
         mat('iris_' + iris, iris, 0.2, parla=True))
    kure(ad + '_gozbebegi', bb, (0, -olc[1] * 1.02, 0), (olc[0] * oran * 0.6, olc[1] * 0.25, olc[2] * oran * 0.6),
         mat('gozbebegi', '#0B0705', 0.1, parla=True))
    isil = mat('isilti', '#FFFFFF', 0.2, emis=6.0)
    kure(ad + '_isilti1', bb, (-olc[0] * 0.3, -olc[1] * 1.22, olc[2] * 0.35), olc[0] * 0.2, isil)
    kure(ad + '_isilti2', bb, (olc[0] * 0.25, -olc[1] * 1.18, -olc[2] * 0.3), olc[0] * 0.09, isil)
    return pv, bb


def agiz(ad, ebeveyn, loc, gen):
    pv = bos(ad, ebeveyn, loc)
    koyu = mat('agiz_ic', '#5A1414', 0.4)
    gulus = egri(ad + '_gulus', pv, [(-gen, 0, gen * 0.25), (0, -0.004, -gen * 0.3), (gen, 0, gen * 0.25)],
                 0.0055, mat('agiz_cizgi', '#2B120A', 0.5))
    ic = kure(ad + '_ic', pv, (0, 0.002, -0.01), (gen * 0.75, 0.012, 0.001), koyu)
    dil = kure(ad + '_dil', ic, (0, -0.2, -0.45), (0.55, 0.6, 0.5), mat('dil', '#E8566A', 0.4))
    return pv, gulus, ic


# ---------------------------------------------------------------- Pofi

def pofi(x=0, y=0, don=0):
    turuncu = mat('pofi_turuncu', '#EE6A22', 0.7, tuy=True)
    koyu = mat('pofi_koyu', '#7A2A12', 0.75, tuy=True)
    krem = mat('pofi_krem', '#F8E8CF', 0.7, tuy=True)
    iz = mat('pofi_iz', '#A23A16', 0.75, tuy=True)
    sari = mat('tulum', '#F4B820', 0.6)
    yesil = mat('yaprak', '#4FB23A', 0.45)
    siyah = mat('burun', '#1A0E0A', 0.15, parla=True)

    P = {}
    k = P['kok'] = bos('pofi', None, (x, y, 0), (0, 0, R(don)))
    g = P['govde'] = bos('pofi_govde', k, (0, 0, 0.28))
    kure('pofi_govde_m', g, (0, 0, 0.15), (0.2, 0.18, 0.25), koyu)
    kure('pofi_gogus', g, (0, -0.06, 0.24), (0.15, 0.13, 0.15), turuncu)
    kure('pofi_tulum', g, (0, -0.004, 0.06), (0.215, 0.195, 0.19), sari)
    kure('pofi_tulum_on', g, (0, -0.125, 0.17), (0.125, 0.07, 0.11), sari)
    kure('pofi_cep', g, (0, -0.19, 0.15), (0.06, 0.012, 0.04), mat('tulum_cep', '#E5A812', 0.6))
    kure('pofi_yaprak', g, (0.0, -0.205, 0.165), (0.032, 0.008, 0.019), yesil, rot=(0, R(25), 0))
    for s in (-1, 1):
        kure(f'pofi_aski{s}', g, (s * 0.085, -0.13, 0.29), (0.022, 0.04, 0.075), sari, rot=(R(-15), R(s * -12), 0))
        kure(f'pofi_dugme{s}', g, (s * 0.085, -0.19, 0.245), 0.014, mat('dugme', '#3B7A2A', 0.3, parla=True))

    b = P['bas'] = bos('pofi_bas', g, (0, 0, 0.36))
    kure('pofi_kafa', b, (0, 0, 0.2), (0.3, 0.27, 0.255), turuncu)
    kure('pofi_burunluk', b, (0, -0.205, 0.115), (0.125, 0.095, 0.082), krem)
    for s in (-1, 1):
        kure(f'pofi_yanak{s}', b, (s * 0.165, -0.165, 0.11), (0.095, 0.08, 0.075), krem)
        kure(f'pofi_kas{s}', b, (s * 0.105, -0.22, 0.315), (0.045, 0.02, 0.028), krem)
        kure(f'pofi_iz{s}', b, (s * 0.13, -0.215, 0.12), (0.032, 0.03, 0.06), iz, rot=(0, R(s * 15), 0))
    P['goz'], P['bebek'] = [], []
    for s in (-1, 1):
        pv, bb = goz(f'pofi_goz{s}', b, (s * 0.1, -0.215, 0.215), (0.074, 0.045, 0.084), '#4A2410',
                     rot=(0, 0, R(-s * 12)))
        P['goz'].append(pv)
        P['bebek'].append(bb)
    kure('pofi_burun', b, (0, -0.296, 0.152), (0.036, 0.024, 0.026), siyah)
    P['agiz'], P['gulus'], P['agiz_ic'] = agiz('pofi_agiz', b, (0, -0.287, 0.093), 0.036)
    P['kulak'] = []
    for s in (-1, 1):
        kp = bos(f'pofi_kulak{s}', b, (s * 0.2, 0.0, 0.37), (0, R(s * 28), 0))
        kure(f'pofi_kulak{s}_m', kp, (0, 0, 0.07), (0.095, 0.045, 0.1), turuncu)
        kure(f'pofi_kulak{s}_ic', kp, (0, -0.025, 0.065), (0.07, 0.025, 0.075), krem)
        kure(f'pofi_kulak{s}_koyu', kp, (0, -0.038, 0.06), (0.04, 0.015, 0.048), koyu)
        P['kulak'].append(kp)

    P['kol'] = []
    for s in (-1, 1):
        kp = bos(f'pofi_kol{s}', g, (s * 0.175, -0.01, 0.27))
        kure(f'pofi_kol{s}_m', kp, (0, 0, -0.1), (0.055, 0.055, 0.115), koyu)
        kure(f'pofi_pati{s}', kp, (0, -0.005, -0.21), (0.06, 0.058, 0.06), koyu)
        P['kol'].append(kp)
    P['bacak'] = []
    for s in (-1, 1):
        bp = bos(f'pofi_bacak{s}', k, (s * 0.095, 0, 0.21))
        kure(f'pofi_bacak{s}_m', bp, (0, 0, -0.09), (0.068, 0.068, 0.1), koyu)
        kure(f'pofi_ayak{s}', bp, (0, -0.035, -0.18), (0.072, 0.095, 0.038), koyu)
        P['bacak'].append(bp)
    kp = P['kuyruk'] = bos('pofi_kuyruk', g, (0, 0.16, 0.02))
    renk = [turuncu, krem, turuncu, krem, turuncu, koyu]
    for i in range(6):
        a = i / 5
        kure(f'pofi_kuyruk{i}', kp, (0.0, 0.06 + 0.11 * a, -0.04 + 0.32 * a ** 1.4),
             0.085 - 0.012 * a, renk[i])
    return P


# ---------------------------------------------------------------- Tosbi

def _tosbi_gozluk(ad, ebeveyn, gx, gy, gz, r):
    bronz = mat('gozluk', '#B9823F', 0.25, metal=0.9)
    for s in (-1, 1):
        halka(f'{ad}_cerceve{s}', ebeveyn, (s * gx, gy, gz), r, r * 0.1, bronz, rot=(R(90), 0, 0))
    silindir(f'{ad}_kopru', ebeveyn, (0, gy - 0.004, gz + r * 0.25), r * 0.08, gx * 2 - r * 2, bronz,
             rot=(0, R(90), 0))


def tosbi(x=0, y=0, don=0):
    yesil = mat('tosbi_yesil', '#6DB043', 0.45, sss=0.3)
    acik = mat('tosbi_acik', '#98CC64', 0.5, sss=0.3)
    kabuk = mat_desen('tosbi_kabuk', '#7E5A2C', '#4A3418', olcek=5.0, kabart=0.4, rough=0.55)
    karin = mat_desen('tosbi_karin', '#E3CF98', '#C9AF72', olcek=3.2, kabart=0.08, rough=0.55)
    lacivert = mat('sapka', '#22306E', 0.7)

    T = {}
    k = T['kok'] = bos('tosbi', None, (x, y, 0), (0, 0, R(don)))
    g = T['govde'] = bos('tosbi_govde', k, (0, 0, 0.25))
    kure('tosbi_kabuk', g, (0, 0.05, 0.18), (0.255, 0.22, 0.285), kabuk)
    kure('tosbi_kabuk_kenar', g, (0, 0.02, 0.18), (0.262, 0.2, 0.265), mat('kabuk_kenar', '#6B4E26', 0.5))
    kure('tosbi_karin', g, (0, -0.075, 0.16), (0.205, 0.16, 0.245), karin)
    kure('tosbi_boyun', g, (0, -0.02, 0.43), (0.09, 0.085, 0.09), yesil)

    b = T['bas'] = bos('tosbi_bas', g, (0, -0.02, 0.45))
    kure('tosbi_kafa', b, (0, 0, 0.17), (0.225, 0.205, 0.19), yesil)
    kure('tosbi_cene', b, (0, -0.1, 0.085), (0.15, 0.12, 0.085), acik)
    T['goz'], T['bebek'] = [], []
    for s in (-1, 1):
        pv, bb = goz(f'tosbi_goz{s}', b, (s * 0.088, -0.16, 0.2), (0.068, 0.045, 0.076), '#6B3A16',
                     rot=(0, 0, R(-s * 14)))
        T['goz'].append(pv)
        T['bebek'].append(bb)
    _tosbi_gozluk('tosbi_gozluk', b, 0.09, -0.212, 0.2, 0.083)
    for s in (-1, 1):
        kure(f'tosbi_burun{s}', b, (s * 0.022, -0.212, 0.13), 0.007, mat('burun_delik', '#2C4A1A', 0.5))
    T['agiz'], T['gulus'], T['agiz_ic'] = agiz('tosbi_agiz', b, (0, -0.2, 0.085), 0.045)
    sp = bos('tosbi_sapka', b, (0, 0.0, 0.24))
    kure('tosbi_sapka_m', sp, (0, 0.01, 0.03), (0.228, 0.214, 0.15), lacivert)
    kure('tosbi_siper', sp, (0, -0.19, 0.035), (0.16, 0.12, 0.022), lacivert, rot=(R(-12), 0, 0))
    kure('tosbi_sapka_dugme', sp, (0, 0.01, 0.18), 0.022, lacivert)

    T['kol'] = []
    for s in (-1, 1):
        kp = bos(f'tosbi_kol{s}', g, (s * 0.205, -0.04, 0.32))
        kure(f'tosbi_kol{s}_m', kp, (0, 0, -0.09), (0.05, 0.05, 0.105), yesil)
        kure(f'tosbi_el{s}', kp, (0, -0.004, -0.19), (0.054, 0.05, 0.055), yesil)
        T['kol'].append(kp)
    T['bacak'] = []
    for s in (-1, 1):
        bp = bos(f'tosbi_bacak{s}', k, (s * 0.1, -0.01, 0.2))
        kure(f'tosbi_bacak{s}_m', bp, (0, 0, -0.09), (0.07, 0.07, 0.1), yesil)
        kure(f'tosbi_ayak{s}', bp, (0, -0.035, -0.175), (0.075, 0.095, 0.04), yesil)
        T['bacak'].append(bp)

    # saklanmış hâli: kapalı kabuk, ön delikten bakan gözler ve gözlük
    sk = T['kabuk'] = bos('tosbi_saklan', None, (x, y, 0), (0, 0, R(don)))
    sg = T['kabuk_govde'] = bos('tosbi_saklan_g', sk, (0, 0, 0))
    kure('tosbi_saklan_kubbe', sg, (0, 0.02, 0.17), (0.29, 0.3, 0.25), kabuk)
    kure('tosbi_saklan_kenar', sg, (0, 0.02, 0.06), (0.3, 0.31, 0.075), mat('kabuk_kenar', '#6B4E26', 0.5))
    kure('tosbi_saklan_delik', sg, (0, -0.255, 0.15), (0.13, 0.05, 0.085), mat('delik', '#0E0905', 0.9))
    gb = T['kabuk_gozler'] = bos('tosbi_saklan_gozler', sg, (0, -0.27, 0.155))
    T['kabuk_goz'], T['kabuk_bebek'] = [], []
    for s in (-1, 1):
        pv, bb = goz(f'tosbi_sg{s}', gb, (s * 0.047, -0.012, 0), (0.036, 0.024, 0.04), '#6B3A16', oran=0.55)
        T['kabuk_goz'].append(pv)
        T['kabuk_bebek'].append(bb)
    _tosbi_gozluk('tosbi_sg_gozluk', gb, 0.046, -0.022, 0.0, 0.039)
    kure('tosbi_sg_siper', gb, (0, -0.035, 0.06), (0.09, 0.05, 0.012), lacivert, rot=(R(-8), 0, 0))
    sk.scale = (0.001, 0.001, 0.001)
    return T


# ---------------------------------------------------------------- bahçe

def bahce():
    sc = bpy.context.scene
    w = bpy.data.worlds.new('gok')
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes['Background']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    rmp = nt.nodes.new('ShaderNodeValToRGB')
    rmp.color_ramp.elements[0].position = 0.45
    rmp.color_ramp.elements[0].color = lin('#CDEFFF')
    rmp.color_ramp.elements[1].position = 1.0
    rmp.color_ramp.elements[1].color = lin('#4FB3F0')
    nt.links.new(tc.outputs['Window'], sep.inputs[0])
    nt.links.new(sep.outputs['Y'], rmp.inputs['Fac'])
    nt.links.new(rmp.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 1.0

    cimen = mat_desen('cimen', '#5DB536', '#43952A', olcek=1.2, tip='noise', rough=0.85)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 10, 0))
    z = bpy.context.object
    z.name = 'zemin'
    z.data.materials.append(cimen)
    # patika
    toprak = mat_desen('patika', '#E2B57A', '#C99A5E', olcek=4, tip='noise', rough=0.9)
    kure('patika', None, (0.4, 0.4, -0.012), (1.6, 0.75, 0.02), toprak, seg=64)

    # büyük ağaç
    gov = mat_desen('agac_govde', '#8A5A33', '#6B4325', olcek=8, tip='noise', rough=0.8, kabart=0.5)
    yap = mat_desen('agac_yaprak', '#4DB848', '#2F8F36', olcek=3, tip='noise', rough=0.7)
    silindir('agac', None, (-0.95, 0.55, 1.3), 0.26, 2.6, gov, r2=0.17)
    for (ax, ay, az, r) in [(-0.95, 0.6, 2.9, 0.95), (-0.25, 0.7, 2.6, 0.65), (-1.6, 0.6, 2.55, 0.7),
                            (-0.7, 0.4, 3.45, 0.7), (-1.3, 0.8, 3.3, 0.6), (-0.4, 0.9, 3.25, 0.55)]:
        kure('yaprak', None, (ax, ay, az), (r, r * 0.9, r * 0.85), yap)
    for i, (ex, ez) in enumerate([(-0.5, 2.3), (-1.3, 2.6), (-0.8, 3.0), (-0.2, 2.75)]):
        kure(f'elma{i}', None, (ex, 0.05 + 0.1 * i % 2, ez), 0.07, mat('elma', '#E8322E', 0.3, parla=True))
    # kökler
    for s in (-1, 1):
        kure(f'kok{s}', None, (-0.95 + s * 0.24, 0.5, 0.05), (0.16, 0.12, 0.08), gov)

    # çit
    tahta = mat('cit', '#F3E1C0', 0.7)
    for i in range(-14, 15):
        kutu(f'cit{i}', None, (i * 0.34, 3.2, 0.42), (0.2, 0.05, 0.84), tahta)
        kure(f'cit_uc{i}', None, (i * 0.34, 3.2, 0.84), (0.1, 0.025, 0.1), tahta)
    for zz in (0.25, 0.62):
        kutu(f'cit_kusak{zz}', None, (0, 3.24, zz), (10.0, 0.04, 0.07), tahta)

    # domates fideleri ve çiçekler
    fide = mat('fide', '#3E9B32', 0.6)
    domates = mat('domates', '#F03A22', 0.25, parla=True)
    for i, dx in enumerate([1.0, 1.55, 2.1, -2.0, -2.6]):
        kure(f'fide{i}', None, (dx, 2.75, 0.3), (0.22, 0.2, 0.32), fide)
        for j in range(3):
            kure(f'domates{i}{j}', None, (dx - 0.1 + 0.1 * j, 2.58, 0.2 + 0.12 * (j % 2)), 0.06, domates)
    cicek_r = ['#FF5FA2', '#FFD93B', '#B66DFF', '#FFFFFF', '#FF7A3D']
    import random
    rnd = random.Random(4)
    for i in range(26):
        cx, cy = rnd.uniform(-2.2, 2.4), rnd.uniform(-0.4, 2.4)
        if abs(cx - 0.0) < 0.9 and cy < 1.0:
            continue
        sap = mat('sap', '#3E9B32', 0.6)
        silindir(f'sap{i}', None, (cx, cy, 0.06), 0.008, 0.12, sap)
        m = mat('cicek' + cicek_r[i % 5], cicek_r[i % 5], 0.5)
        for a in range(5):
            aa = a * 2 * math.pi / 5
            kure(f'yaprakcik{i}_{a}', None, (cx + 0.03 * math.cos(aa), cy, 0.125 + 0.03 * math.sin(aa)),
                 (0.025, 0.01, 0.025), m, seg=16)
        kure(f'gobek{i}', None, (cx, cy - 0.006, 0.125), 0.016, mat('gobek', '#FFB000', 0.4), seg=16)

    # uzak tepeler, ağaçlar, ev, bulutlar
    tepe = mat_desen('tepe', '#8BD45A', '#6CBF45', olcek=0.4, tip='noise', rough=0.9)
    for (tx, ty, sx, sz) in [(-6, 16, 9, 2.2), (5, 18, 10, 2.8), (14, 20, 8, 2.0), (-15, 19, 9, 2.6)]:
        kure('tepe', None, (tx, ty, 0), (sx, 3, sz), tepe, seg=64)
    for i, (tx, ty) in enumerate([(2.8, 6), (-3.6, 7), (4.6, 9), (-1.8, 10), (1.0, 12)]):
        silindir(f'u_govde{i}', None, (tx, ty, 0.6), 0.12, 1.2, gov)
        kure(f'u_yaprak{i}', None, (tx, ty, 1.5), 0.7, yap)
    duvar = mat('ev_duvar', '#FFE9B8', 0.8)
    cati = mat('ev_cati', '#E5533D', 0.6)
    kutu('ev', None, (3.4, 4.6, 1.0), (2.2, 1.6, 2.0), duvar)
    kutu('ev_cati', None, (3.4, 4.6, 2.25), (2.4, 1.8, 0.5), cati)
    kutu('ev_kapi', None, (2.9, 3.79, 0.55), (0.5, 0.05, 1.1), mat('ev_kapi', '#2F6FD0', 0.5))
    kutu('ev_pencere', None, (3.85, 3.79, 1.25), (0.55, 0.05, 0.5), mat('ev_pencere', '#9EDCFF', 0.1, emis=0.3))
    bulut = mat('bulut', '#FFFFFF', 0.9, emis=0.6)
    for i, (bx, bz, s) in enumerate([(-2.5, 6.2, 1.0), (2.8, 7.0, 1.3), (0.6, 8.2, 0.8), (-4.5, 8.5, 1.1)]):
        for j, (ox, oz, r) in enumerate([(0, 0, 0.6), (0.55, -0.1, 0.45), (-0.55, -0.12, 0.42), (0.2, 0.25, 0.4)]):
            kure(f'bulut{i}{j}', None, (bx + ox * s, 14, bz + oz * s), (r * s, 0.3 * s, r * 0.8 * s), bulut)

    # ışık
    gun = bpy.data.lights.new('gunes', 'SUN')
    gun.energy = 3.6
    gun.angle = R(8)
    gun.color = lin('#FFF1D8')[:3]
    o = bpy.data.objects.new('gunes', gun)
    sc.collection.objects.link(o)
    o.rotation_euler = (R(52), R(-6), R(-38))
    dolgu = bpy.data.lights.new('dolgu', 'AREA')
    dolgu.energy = 120
    dolgu.size = 4
    dolgu.color = lin('#DCEBFF')[:3]
    o = bpy.data.objects.new('dolgu', dolgu)
    sc.collection.objects.link(o)
    o.location = (1.5, -4, 2.5)
    o.rotation_euler = (R(65), 0, R(20))
    arka = bpy.data.lights.new('arka', 'AREA')
    arka.energy = 80
    arka.size = 3
    o = bpy.data.objects.new('arka', arka)
    sc.collection.objects.link(o)
    o.location = (-1, 3, 2.5)
    o.rotation_euler = (R(-60), 0, R(180))


def kamera():
    sc = bpy.context.scene
    cd = bpy.data.cameras.new('kamera')
    cd.lens = 35
    cd.sensor_fit = 'VERTICAL'
    cd.sensor_height = 24
    cd.clip_start = 0.05
    cd.clip_end = 100
    o = bpy.data.objects.new('kamera', cd)
    sc.collection.objects.link(o)
    sc.camera = o
    hedef = bos('kamera_hedef', None, (0, 0, 0.6))
    c = o.constraints.new('TRACK_TO')
    c.target = hedef
    c.track_axis = 'TRACK_NEGATIVE_Z'
    c.up_axis = 'UP_Y'
    return o, hedef


def kur(motor='BLENDER_EEVEE_NEXT', olcek=100):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = olcek
    sc.render.fps = 24
    sc.render.engine = motor
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'Medium High Contrast'
    if motor == 'CYCLES':
        sc.cycles.samples = 24
        sc.cycles.use_denoising = True
        sc.cycles.device = 'CPU'
        sc.cycles.max_bounces = 4
    else:
        sc.eevee.taa_render_samples = 16
        sc.eevee.use_shadows = True
        sc.eevee.use_raytracing = True
        sc.eevee.ray_tracing_options.resolution_scale = '2'
        sc.eevee.fast_gi_method = 'GLOBAL_ILLUMINATION'
    bahce()
    return pofi(), tosbi(), kamera()
