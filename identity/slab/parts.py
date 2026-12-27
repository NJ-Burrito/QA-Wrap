"""parts.py <out>: the Sculta sources (3D modelling in Rust) for the pointer, the two keys, the chips and the turntable."""
import sys, math, pathlib
D = pathlib.Path(sys.argv[1]); P = lambda pts: '['+','.join(f'({x:.4f},{y:.4f})' for x, y in pts)+']'
def rrect(w, h, r, n=12):
    return [(cx+r*math.cos(math.radians(a+90*i/n)), cy+r*math.sin(math.radians(a+90*i/n))) for cx, cy, a in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)) for i in range(n+1)]
def off(p, d):                                              # move every side of the arrow outward by d
    n = len(p); r = []
    for i in range(n):
        a, b, c = p[i-1], p[i], p[(i+1) % n]; u = (b[0]-a[0], b[1]-a[1]); v = (c[0]-b[0], c[1]-b[1]); lu, lv = math.hypot(*u), math.hypot(*v)
        nu, nv = (u[1]/lu, -u[0]/lu), (v[1]/lv, -v[0]/lv); k = d/(1+nu[0]*nv[0]+nu[1]*nv[1]); r.append((b[0]+(nu[0]+nv[0])*k, b[1]+(nu[1]+nv[1])*k))
    return r
arrow = [(0, 0), (.78, -.80), (.41, -.80), (.63, -1.30), (.42, -1.39), (.20, -.88), (0, -1.10)][::-1]   # a plain pointer, tip at 0,0
w = lambda n, *l: (D/f'{n}.sculta').write_text('units("m")\n'+'\n'.join(l)+'\n', encoding='utf-8')
w('pointer', f'rim = extrude2d({P(off(arrow, .062))},-0.10,0.06) | bevel(top_rim,0.03,segs=4) | mat("rim",color=(0.95,0.94,0.91),metallic=0,roughness=0.35) | smooth(35)',
  f'core = extrude2d({P(arrow)},0.0,0.115) | bevel(top_rim,0.035,segs=5) | mat("core",color=(0.11,0.125,0.14),metallic=0,roughness=0.28) | smooth(35)')
for n, W, H in (('key', 1.96, .74), ('chip', 1, .34)):
    if n == 'key': w(n, f'key = extrude2d({P(rrect(W, H, .13))},-0.2,0.13) | bevel(top_rim,0.045,segs=6) | mat("key",color=(0.557,0.353,0.063),metallic=0,roughness=0.3) | smooth(35)')
circ = lambda r, n=192: [(r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n)) for i in range(n)]
w('table', f'base = extrude2d({P(circ(3.72))},-0.34,-0.06) | bevel(top_rim,0.05,segs=5) | mat("basalt",color=(0.11,0.125,0.14),metallic=0,roughness=0.5) | smooth(30)',
  f'disc = extrude2d({P(circ(3.5))},-0.06,0.0) | bevel(top_rim,0.02,segs=3) | mat("basalt2",color=(0.14,0.155,0.17),metallic=0,roughness=0.38) | smooth(30)')
print('sources written')
