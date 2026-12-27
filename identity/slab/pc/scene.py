# blender -b --factory-startup -P scene.py -- <lang> <out dir> <width> <samples> <frames "12,60" | "0-389"> [save.blend]
import bpy, sys, json, math, random, os, time
from mathutils import Vector, noise, Euler
from mathutils.geometry import delaunay_2d_cdt
A = sys.argv[sys.argv.index('--')+1:]; LANG, OUT, WID, SPP, FR = A[0], A[1], int(A[2]), int(A[3]), A[4]; ROOT = os.path.dirname(os.path.abspath(__file__)); MAP = ROOT+'/maps/'
S = bpy.context.scene; pi = math.pi; END = 366; W, H, T, Z0 = 6.4, 4.0, .56, 2.06
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
G = json.load(open(MAP+f'pieces-{LANG}.json')); PART = json.load(open(MAP+'parts.json')); M = G['m']; K = G['key']
def srgb(h): f = lambda c: c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4; return tuple(f(int(h[i:i+2], 16)/255) for i in (0, 2, 4))+(1,)
def link(o): S.collection.objects.link(o); return o
def empty(n, par=None, loc=(0, 0, 0)): o = link(bpy.data.objects.new(n, None)); o.parent = par; o.location = loc; return o
# ---------- materials
class N:
    def __init__(s, name): s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.b = next(n for n in s.t.nodes if n.type == 'BSDF_PRINCIPLED')
    def n(s, k, **kw):
        q = s.t.nodes.new('ShaderNode'+k)
        for a, v in kw.items(): setattr(q, a, v)
        return q
    def l(s, a, b): s.t.links.new(a, b)
    def put(s, v, sock): s.l(v, sock) if hasattr(v, 'links') else setattr(sock, 'default_value', v)
    def math(s, op, a, b=0): q = s.n('Math', operation=op); s.put(a, q.inputs[0]); s.put(b, q.inputs[1]); return q.outputs[0]
    def mix(s, f, a, b): q = s.n('Mix', data_type='RGBA'); s.put(f, q.inputs[0]); c = [i for i in q.inputs if i.type == 'RGBA']; s.put(a, c[0]); s.put(b, c[1]); return [o for o in q.outputs if o.type == 'RGBA'][0]
    def rest(s): a = s.n('Attribute'); a.attribute_name = 'rest'; return a.outputs['Vector']
    def noise(s, co, scale, detail=6, rough=.55): q = s.n('TexNoise'); s.l(co, q.inputs['Vector']); q.inputs['Scale'].default_value = scale; q.inputs['Detail'].default_value = detail; q.inputs['Roughness'].default_value = rough; return q.outputs[0]
    def ramp(s, v, a, b, c=0, d=1): q = s.n('MapRange'); s.l(v, q.inputs[0]); [setattr(q.inputs[i+1], 'default_value', x) for i, x in enumerate((a, b, c, d))]; return q.outputs[0]
    def img(s, f, uv='UVMap'): u = s.n('UVMap'); u.uv_map = uv; q = s.n('TexImage'); q.image = bpy.data.images.load(MAP+f, check_existing=True); q.image.colorspace_settings.name = 'Non-Color'; q.extension = 'CLIP'; s.l(u.outputs[0], q.inputs[0]); r = s.n('SeparateColor'); s.l(q.outputs[0], r.inputs[0]); return r.outputs
CTL = empty('ctl'); CTL['side'] = 0.0; CTL['trace'] = 0.0; CTL['glow'] = 0.0; CTL['done'] = 0.0
def drive(sock, key):
    d = sock.driver_add('default_value').driver; v = d.variables.new(); v.name = 'v'; v.targets[0].id = CTL; v.targets[0].data_path = f'["{key}"]'; d.expression = 'v'
def stone(name, face=None, crack=None):
    m = N(name); co = m.rest(); big = m.noise(co, 1.1, 4); fine = m.noise(co, 14, 8, .65); pore = m.ramp(m.noise(co, 46, 3), .27, .34)
    c = m.mix(m.ramp(big, .3, .72), srgb('F6F4EE'), srgb('E9E5DB')); c = m.mix(m.ramp(fine, .4, .8, 0, .32), c, srgb('CFC8B8')); c = m.mix(m.math('MULTIPLY', m.math('SUBTRACT', 1, pore), .5), c, srgb('A8997A'))
    h = m.math('ADD', m.math('MULTIPLY', fine, .10), m.math('MULTIPLY', pore, .07)); m.b.inputs['Roughness'].default_value = .82
    if face:
        r, g, b = m.img(face)[:3]
        c = m.mix(m.math('MULTIPLY', r, .55), c, srgb('CFC7B6')); c = m.mix(m.math('MULTIPLY', g, .96), c, srgb('1D2024')); c = m.mix(m.math('MULTIPLY', b, .96), c, srgb('B5432B'))
        h = m.math('SUBTRACT', h, m.math('MULTIPLY', r, 2.2))
    if crack:
        r, g, b = m.img(crack)[:3]
        for mask, key in ((r, 'side'), (g, 'trace')):
            q = m.n('Math', operation='LESS_THAN'); m.l(b, q.inputs[0]); drive(q.inputs[1], key); k = m.math('MULTIPLY', mask, q.outputs[0]); c = m.mix(k, c, srgb('B5432B')); h = m.math('SUBTRACT', h, m.math('MULTIPLY', k, .5))
    m.l(c, m.b.inputs['Base Color']); bp = m.n('Bump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = .085; m.l(h, bp.inputs['Height']); m.l(bp.outputs[0], m.b.inputs['Normal']); return m.m
def rose():
    m = N('rose'); co = m.rest(); st = m.n('Mapping'); st.inputs['Scale'].default_value = (1, 1, 1); m.l(co, st.inputs[0]); a = m.noise(st.outputs[0], 2.2, 6); b = m.noise(co, 22, 8, .7)
    c = m.mix(m.ramp(a, .3, .7), srgb('B5432B'), srgb('93301C')); c = m.mix(m.ramp(b, .45, .85, 0, .55), c, srgb('D9755A')); m.l(c, m.b.inputs['Base Color']); m.b.inputs['Roughness'].default_value = .85
    bp = m.n('Bump'); bp.inputs['Strength'].default_value = 1; bp.inputs['Distance'].default_value = .06; m.l(b, bp.inputs['Height']); m.l(bp.outputs[0], m.b.inputs['Normal']); return m.m
def plain(name, col, rough=.4, coat=0, glow=None, done=False):
    m = N(name); c = srgb(col); m.b.inputs['Base Color'].default_value = c; m.b.inputs['Roughness'].default_value = rough; m.b.inputs['Coat Weight'].default_value = coat
    if done: v = m.n('Value'); drive(v.outputs[0], 'done'); m.l(m.mix(v.outputs[0], c, srgb('2A7A3B')), m.b.inputs['Base Color'])
    if glow: m.b.inputs['Emission Color'].default_value = srgb('E0A040'); drive(m.b.inputs['Emission Strength'], 'glow')
    return m.m
def label_mat(f, col):
    m = N('label '+f); g = m.img(f)[1]; m.b.inputs['Base Color'].default_value = srgb(col); m.b.inputs['Roughness'].default_value = .5; m.l(g, m.b.inputs['Alpha']); return m.m
FRONT, BACK, INSIDE, OUTER = stone('front', f'front-{LANG}.png', f'crack-{LANG}.png'), stone('back', f'back-{LANG}.png'), rose(), stone('outer')
# ---------- the slab: prisms cut from one outline, so neighbours share their broken edge exactly
TURN = empty('turn', loc=(0, 0, Z0)); R = .14
def on_edge(p): 
    x, y = abs(p[0]), abs(p[1]); 
    if x > W/2-R and y > H/2-R: return math.hypot(x-W/2+R, y-H/2+R) > R-.012
    return x > W/2-.006 or y > H/2-.006
def inset(p, d):
    x, y = p; sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1); ax, ay = abs(x), abs(y)
    if ax > W/2-R and ay > H/2-R: k = (R-d)/R; return (sx*(W/2-R+(ax-W/2+R)*k), sy*(H/2-R+(ay-H/2+R)*k))
    return (sx*min(ax, W/2-d), sy*min(ay, H/2-d))
RING = [(0, .035), (.012, .012), (.035, 0), (.13, 0), (.22, 0), (.31, 0), (.40, 0), (.49, 0), (T-.035, 0), (T-.012, .012), (T, .035)]
def prism(i, P):
    o = P['o']; ar = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1])); o = o if ar > 0 else o[::-1]; n = len(o); cx, cy = sum(p[0] for p in o)/n, sum(p[1] for p in o)/n
    E = [on_edge(p) for p in o]; v = []
    for d, ins in RING:
        for p, e in zip(o, E):
            if e or not (abs(p[0]) < W/2-ins and abs(p[1]) < H/2-ins): q = inset(p, ins)
            else:
                k = min(1, min(d, T-d)*9); nv = noise.noise_vector(Vector((p[0]*3.1, p[1]*3.1, d*6))); q = (p[0]+nv.x*.045*k, p[1]+nv.y*.045*k)
            v.append((q[0], d-T/2, q[1]))
    f, mt, top = [], [], (len(RING)-1)*n                       # the faces are split by a constrained Delaunay: a long broken outline is too much for a plain n-gon
    for base, m in ((0, 0), (top, 1)):
        q = [Vector((v[base+j][0], v[base+j][2])) for j in range(n)]; vo, _, tri, src, _, _ = delaunay_2d_cdt(q, [], [list(range(n))], 1, 1e-6); assert all(src), f'piece {i}: the outline crosses itself'
        for t in tri: ids = [base+src[k][0] for k in t]; f.append(ids if m == 0 else ids[::-1]); mt.append(m)
    for r in range(len(RING)-1):
        for j in range(n):
            k = (j+1) % n; f.append([r*n+j, (r+1)*n+j, (r+1)*n+k, r*n+k]); mt.append(3 if E[j] and E[k] else 2)
    me = bpy.data.meshes.new(f'p{i}'); me.from_pydata([(x-cx, y, z-cy) for x, y, z in v], [], f); [me.materials.append(m) for m in (FRONT, BACK, INSIDE, OUTER)]
    me.polygons.foreach_set('material_index', mt); a = me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', [c for p in v for c in p]); uv = me.uv_layers.new(name='UVMap')
    for pl in me.polygons:
        for li in pl.loop_indices: x, _, z = v[me.loops[li].vertex_index]; uv.data[li].uv = ((.5-x/W if pl.material_index == 1 else .5+x/W), .5+z/H)
    me.update(); ob = link(bpy.data.objects.new(f'p{i}', me)); ob.parent = TURN; ob.location = (cx, 0, cy); return ob, Vector((cx, cy)), P['key']
PC = [prism(i, p) for i, p in enumerate(G['pieces'])]
# ---------- small parts, modelled in Sculta
def glb(name, mats):
    b = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=MAP+name+'.glb'); new = [o for o in bpy.data.objects if o not in b]; g = empty(name)
    for o in new:
        if o.type == 'MESH':
            o.matrix_world = o.matrix_world.copy(); o.data.materials.clear(); o.data.materials.append(next(m for k, m in mats.items() if k in o.name)); o.data.transform(o.matrix_world); o.parent = g; o.matrix_world.identity()
    for o in new:
        if o.type != 'MESH': bpy.data.objects.remove(o, do_unlink=True)
    return g
def tag(f, w, h, col, par, y):                                   # a label lying on a part, facing the viewer (-Y)
    me = bpy.data.meshes.new(f); me.from_pydata([(-w/2, y, -h/2), (w/2, y, -h/2), (w/2, y, h/2), (-w/2, y, h/2)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(name='UVMap'); [setattr(u.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    me.materials.append(label_mat(f, col)); o = link(bpy.data.objects.new(f, me)); o.parent = par; o.visible_shadow = False; return o
def key(name, mat, back):
    piv = empty(name+' piv', TURN, (-K[0] if back else K[0], T/2 if back else -T/2, K[1])); piv.rotation_euler = (0, 0, pi if back else 0); mv = empty(name+' mv', piv); g = glb('key', {'key': mat}); g.parent = mv; g.rotation_euler = (pi/2, 0, 0)
    tag(f'{name}-{LANG}.png', min(1.8, .62*PART[f'{name}-{LANG}']), min(1.8, .62*PART[f'{name}-{LANG}'])/PART[f'{name}-{LANG}'], 'FFFFFF', mv, -.134); return mv
PAY = key('pay', plain('ochre', '8E5A10', .34, .4, glow=True), False); COPY = key('copy', plain('ochre done', '8E5A10', .34, .4, done=True), True)
i_red = lambda c: c == 'B5432B'
def pill(f, h, col, par, loc, dot=False):
    w = PART[f'{f}-{LANG}']*h; g = empty(f, par, loc); c = bpy.data.curves.new(f, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = .035; c.bevel_depth = .02; c.bevel_resolution = 3; s = c.splines.new('POLY'); r = h*.3
    pts = [(sx*(w/2-r-.02)+r*math.cos(a), sy*(h/2-r-.02)+r*math.sin(a)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in [math.radians(a0+90*i/8) for i in range(9)]]
    s.points.add(len(pts)-1); s.use_cyclic_u = True; [setattr(s.points[i], 'co', (*p, 0, 1)) for i, p in enumerate(pts)]; c.materials.append(plain(f+' body', 'A03420' if i_red(col) else col, .3, .3)); o = link(bpy.data.objects.new(f+' body', c)); o.parent = g; o.rotation_euler = (pi/2, 0, 0)
    tag(f'{f}-{LANG}.png', w, h, 'F6F4EF', g, -.06)
    if dot:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=h*.14, segments=32, ring_count=16); d = bpy.context.object; d.parent = g; d.location = (-M*(w/2-h*.46-h*.13), -.055, 0); d.scale = (1, .4, 1); d.data.materials.append(plain('dot', 'E2AE38', .3)); bpy.ops.object.shade_smooth()
    return g, w
def owner(x, y):
    def inside(o): 
        c = False
        for (x1, y1), (x2, y2) in zip(o, o[1:]+o[:1]):
            if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: c = not c
        return c
    return next(i for i, p in enumerate(G['pieces']) if inside(p['o']))
rx, ry = M*2.28, 1.55; ow = PC[owner(rx, ry)]; REC, _ = pill('rec', .30, '1D2024', ow[0], (rx-ow[1].x, -T/2-.05, ry-ow[1].y), True)
CH = []
for i, (p, h) in enumerate(zip(G['path'], (.5, .42, .42))):
    w = PART[f'chip{i}-{LANG}']*h; x, y = ((-M*2.95, 2.06), (p[0]+M*.75, p[1]+.42), (p[0]+M*.25, p[1]+.30))[i]; CH.append(pill(f'chip{i}', h, 'B5432B' if i == 0 else '1D2024', TURN, (x, -T/2-.26, y))[0])
PTR = glb('pointer', {'rim': plain('rim', 'F6F4EF', .35), 'core': plain('core', '1D2024', .25, .6)}); PTR.scale = (.62,)*3
TAB = glb('table', {'base': plain('basalt', '24282C', .55), 'disc': plain('basalt2', '2C3136', .42)}); TAB.location = (0, 0, 0)
# ---------- timing, one place
F = dict(press=14, crack=16, open=26, hold=58, back=84, home=126, side0=128, side1=146, tr0=142, tr1=190, chips=(144, 166, 189), off=214, t0=218, t1=254, copy=326, t2=335, t3=365)
ease = lambda t: 0 if t <= 0 else 1 if t >= 1 else t*t*t*(t*(6*t-15)+10); out = lambda t: 1 if t >= 1 else 0 if t <= 0 else 1-(1-t)**4; seg = lambda f, a, b: (f-a)/(b-a)
random.seed(5); WAY = []
for ob, c, k in PC:
    d = c-Vector(K); L = d.length; u = d.normalized() if L > .01 else Vector((0, 0)); far = L/5.4
    WAY.append((ob, k, far, Vector((u.x*(.28+.34*L)*.62, -(.15+random.random()*1.15), u.y*(.20+.26*L)*.72+.05)), Euler([random.uniform(-.55, .55), random.uniform(-.22, .22), random.uniform(-.6, .6)])))
def key1(o, path, v, f, i=-1): o.keyframe_insert(path, frame=f, index=i)
for f in range(END+1):
    q = f % END
    for ob, k, far, e, r in WAY:
        if k: continue
        a = out(seg(q, F['open']-6+far*9, F['hold']+4)); drift = 1+.20*max(0, min(1, seg(q, F['hold'], F['back']))); b = ease(seg(q, F['back']+(1-far)*10, F['home']-far*12)); s = a*drift*(1-b)
        base = ob.get('b') or [*ob.location]; ob['b'] = base; ob.location = Vector(base)+e*s; ob.rotation_euler = [x*s for x in r]
        if 14 <= f <= F['home']+2: ob.keyframe_insert('location', frame=f); ob.keyframe_insert('rotation_euler', frame=f)
    turn = pi*ease(seg(q, F['t0'], F['t1']))+pi*ease(seg(q, F['t2'], F['t3'])) if f < END else 2*pi
    jolt = math.exp(-(q-F['press'])/5)*math.sin((q-F['press'])*1.5) if q >= F['press'] and q < 60 else 0
    TURN.rotation_euler = (jolt*.016, 0, turn); TURN.location = (0, jolt*.05, Z0); TURN.keyframe_insert('rotation_euler', frame=f); TURN.keyframe_insert('location', frame=f)
    pr = lambda at: ease(seg(q, at-4, at))*(1-ease(seg(q, at+6, at+16)))
    PAY.location.y = .10*max(pr(F['press']), pr(F['tr1']+4)*.0); PAY.keyframe_insert('location', index=1, frame=f); COPY.location.y = .10*pr(F['copy']); COPY.keyframe_insert('location', index=1, frame=f)
    up = 1.08*out(seg(q, F['crack'], F['open']+10)); CTL['side'] = up*(1-ease(seg(q, F['side0'], F['side1']))); CTL['trace'] = up*(1-ease(seg(q, F['tr0'], F['tr1'])))
    CTL['glow'] = .9*ease(seg(q, F['tr1']-4, F['tr1']+3))*(1-ease(seg(q, F['tr1']+8, F['off']+4))); CTL['done'] = ease(seg(q, F['copy']+1, F['copy']+5))*(1-ease(seg(q, F['t3']-14, F['t3']-8)))
    for k in ('side', 'trace', 'glow', 'done'): CTL.keyframe_insert(f'["{k}"]', frame=f)
    for i, c in enumerate(CH):
        t = seg(q, F['chips'][i], F['chips'][i]+9); pop = 0 if t <= 0 else 1 if t >= 1 else 1+2.4*(t-1)**3+1.4*(t-1)**2; s = max(.0001, pop*(1-ease(seg(q, F['off']-4+2*i, F['off']+4+2*i)))); c.scale = (s,)*3; c.keyframe_insert('scale', frame=f)
        for h in [c]+list(c.children): h.hide_render = s < .01; h.keyframe_insert('hide_render', frame=f)
    kx, kz = K[0]+M*.30, K[1]+Z0-.06; near, rest, away = Vector((kx, -T/2-.17, kz)), Vector((kx+M*.10, -T/2-.42, kz-.10)), Vector((M*4.15, -1.5, .95))
    p = rest.copy()
    for at in (F['press'], F['copy']): p = p.lerp(near+Vector((0, .07, 0)), ease(seg(q, at-10, at))*(1-ease(seg(q, at+7, at+20))))
    go = max(ease(seg(q, 24, 50))*(1-ease(seg(q, 90, 132))), ease(seg(q, 208, 226))*(1-ease(seg(q, 280, 314))), ease(seg(q, 331, 342))*(1-ease(seg(q, 348, 366)))); PTR.location = p.lerp(away, go); PTR.rotation_euler = (pi/2+.10, 0, -M*.0-.10); PTR.keyframe_insert('location', frame=f)
# ---------- daylight
def area(name, loc, to, size, watt, col): l = bpy.data.lights.new(name, 'AREA'); l.shape = 'DISK'; l.size = size; l.energy = watt; l.color = srgb(col)[:3]; o = link(bpy.data.objects.new(name, l)); o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
area('sun', (-9*M, -8.5, 11), (0, 0, 1.6), 0.7, 3900, 'FFF6EA'); area('sky', (6*M, -12, 9), (0, 0, 2), 11, 430, 'DCE8F8'); area('back', (0, 5, 11), (0, 8, 2), 9, 560, 'FBF8F2')
wo = bpy.data.worlds.new('w'); S.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = srgb('E8EEF5'); wo.node_tree.nodes['Background'].inputs[1].default_value = .34
prof = [(-40, -.34)]+[(9+7*math.sin(a), -.34+7-7*math.cos(a)) for a in [pi/2*i/20 for i in range(21)]]+[(16, 40)]; me = bpy.data.meshes.new('sweep'); me.from_pydata([(x, y, z) for y, z in prof for x in (-60, 60)], [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)]); me.shade_smooth()
g = N('ground'); g.b.inputs['Base Color'].default_value = srgb('D0CDC6'); g.b.inputs['Roughness'].default_value = .9; me.materials.append(g.m); link(bpy.data.objects.new('sweep', me))
cd = bpy.data.cameras.new('cam'); cam = link(bpy.data.objects.new('cam', cd)); S.camera = cam; cd.lens = 72; cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.4; aim = Vector((0, 0, 1.98))
for f in range(0, END+1, 3):
    a = 2*pi*f/END; az, el, d = math.radians(-9*M+3.2*M*math.sin(a)), math.radians(8.5+1.2*math.cos(a)), 20.4-.4*math.sin(a+.6)+2.5*ease(seg(f, 18, 52))*(1-ease(seg(f, 88, 128))); cam.location = aim+Vector((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el)))*d
    cam.rotation_euler = (aim-cam.location).to_track_quat('-Z', 'Y').to_euler(); cd.dof.focus_distance = d-.3; cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
# ---------- render
S.frame_start, S.frame_end = 0, END-1; S.render.fps = 30; S.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices()
for d in p.devices: d.use = d.type == 'OPTIX'
c = S.cycles; c.device = 'GPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_use_gpu = True; c.max_bounces = 5; c.transparent_max_bounces = 8
S.render.use_persistent_data = True; S.render.use_motion_blur = True; S.render.motion_blur_shutter = .4; S.render.resolution_x, S.render.resolution_y = WID, WID//2; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.render.image_settings.file_format = 'JPEG' if WID < 1200 else 'PNG'; S.render.image_settings.quality = 92
ext = 'jpg' if WID < 1200 else 'png'; os.makedirs(OUT, exist_ok=True)
S.render.image_settings.color_mode = 'RGB'
if len(A) > 5: bpy.ops.wm.save_as_mainfile(filepath=A[5])
t = time.time(); L = [int(x) for x in FR.split(',')] if ',' in FR or '-' not in FR else range(int(FR.split('-')[0]), int(FR.split('-')[1])+1)
for f in L:
    fp = f'{OUT}/{f:04d}.{ext}'
    if '-' in FR and os.path.exists(fp): continue
    S.frame_set(f); S.render.filepath = fp; bpy.ops.render.render(write_still=True); print('FRAME', f, '%.1f' % (time.time()-t), flush=True)
print('RENDERED', flush=True)
