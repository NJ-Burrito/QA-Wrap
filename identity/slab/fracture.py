"""fracture.py <out>: cuts the slab. Every crack starts at the pressed key. Writes pieces-<lang>.json (outlines) and crack-<lang>.png
(R = side cracks, G = the traced path, B = distance from the key). Units: slab 6.4 x 4.0, centre 0,0, y up. Arabic is the mirror."""
import sys, json, random, math, pathlib
from shapely.geometry import LineString, Polygon, box, Point
from shapely.ops import unary_union, polygonize
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
out = pathlib.Path(sys.argv[1]); W, H, K = 6.4, 4.0, (1.775, -1.2); KW, KH = 2.06, .84
def jag(a, b, amp, rnd, step=.035):
    p = [a, b]
    while max(math.dist(p[i], p[i+1]) for i in range(len(p)-1)) > step:
        q = [p[0]]
        for u, v in zip(p, p[1:]):
            d = math.dist(u, v); o = rnd.gauss(0, amp)*d; q += [((u[0]+v[0])/2-(v[1]-u[1])/d*o, (u[1]+v[1])/2+(v[0]-u[0])/d*o), v]
        p = q
    return p
def poly(pts, amp, rnd): 
    r = [pts[0]]
    for a, b in zip(pts, pts[1:]): r += jag(a, b, amp, rnd)[1:]
    return r
rnd = random.Random(27)
slab = box(-W/2+.14, -H/2+.14, W/2-.14, H/2-.14).buffer(.14, quad_segs=6); key = box(K[0]-KW/2, K[1]-KH/2, K[0]+KW/2, K[1]+KH/2)
edge = lambda dx, dy: (K[0]+dx*KW/2, K[1]+dy*KH/2)
main = poly([edge(-.55, 1), (.75, -.22), (.1, .12), (-.95, .62), (-1.7, 1.02), (-2.45, 1.3), (-3.5, 1.9)], .11, rnd)      # the traced path: key -> top left
rad = [main] + [poly(p, .12, rnd) for p in (
    [edge(-1, -.1), (.1, -1.0), (-1.1, -.78), (-2.2, -1.02), (-3.5, -.85)], [edge(-.8, -1), (.5, -1.85), (.35, -2.3)], [edge(.75, -1), (2.7, -1.8), (2.85, -2.3)],
    [edge(1, .2), (3.0, -.9), (3.5, -.8)], [edge(.7, 1), (2.45, -.1), (2.6, .7), (3.5, 1.05)], [edge(.1, 1), (1.75, .1), (1.45, 1.05), (1.7, 1.6), (1.55, 2.3)])]
at = lambda i, f: LineString(rad[i]).interpolate(f, normalized=True).coords[0]
links = [(0, .3, 1, .34), (0, .56, 1, .62), (0, .5, 6, .66), (6, .4, 5, .42), (6, .72, 5, .62), (0, .8, 1, .86), (1, .3, 2, .55), (5, .4, 4, .5)]
spur = [((-1.7, 1.02), (-1.2, 2.3)), ((-1.1, -.78), (-1.35, -2.3)), ((-.95, .62), (-.35, 1.35), (-.1, 2.3)), ((-2.2, -1.02), (-2.5, -2.3))]
L = [LineString(r) for r in rad]+[LineString(poly([at(a, f), at(b, g)], .14, rnd)) for a, f, b, g in links]
for s in spur: L.append(LineString(poly([min(rad[0]+rad[1], key=lambda q: math.dist(q, s[0]))]+list(s[1:]), .13, rnd)))
cells = [c for c in polygonize(unary_union([slab.exterior, key.exterior]+[l.intersection(slab) for l in L])) if c.area > 1e-4 and slab.contains(c.representative_point())]
big = [c for c in cells if c.area > .05]; small = [c for c in cells if c.area <= .05]
for s in small:                                             # crumbs join the neighbour they touch most, so nothing is lost
    j = max(range(len(big)), key=lambda i: big[i].buffer(1e-6).intersection(s).area); big[j] = big[j].union(s).buffer(1e-7).buffer(-1e-7)
assert abs(sum(c.area for c in big)-slab.area) < .01, 'the pieces do not add up to the slab'
S = 400; X = lambda p, m: ((m*p[0]+W/2)*S, (H/2-p[1])*S)
total = max(Point(K).distance(Point(p)) for l in L for p in l.coords)
for lang, m in (('en', 1), ('ar', -1)):
    P = []
    for c in big:
        assert c.geom_type == 'Polygon', c.geom_type
        P.append({'o': [(round(m*x, 4), round(y, 4)) for x, y in list(c.exterior.coords)[:-1]], 'key': bool(c.contains(Point(K)))})
    masks = []
    for kind in (0, 1):
        im = Image.new('L', (2560, 1600)); d = ImageDraw.Draw(im)
        for i, l in enumerate(L):
            if (i == 0) == (kind == 1): d.line([X(p, m) for p in l.coords], fill=255, width=13 if kind else 5, joint='curve')
        masks.append(im.filter(ImageFilter.GaussianBlur(1.2)))
    dist = Image.new('L', (2560, 1600)); d = ImageDraw.Draw(dist)
    for i, l in list(enumerate(L))[::-1]:
        c = list(l.coords); ln = l.length
        for k in range(len(c)-1):
            v = (k/len(c)) if i == 0 else Point(K).distance(Point(c[k]))/total
            d.line([X(c[k], m), X(c[k+1], m)], fill=int(8+240*min(1, v)), width=34 if i == 0 else 20)
    Image.merge('RGB', (*masks, dist)).save(out/f'crack-{lang}.png')
    path = LineString(rad[0]).intersection(slab); path = max(path.geoms, key=lambda g: g.length) if path.geom_type != 'LineString' else path
    json.dump({'pieces': P, 'path': [(m*path.interpolate(f, normalized=True).x, path.interpolate(f, normalized=True).y) for f in (.93, .5, .0)], 'key': (m*K[0], K[1]), 'm': m}, open(out/f'pieces-{lang}.json', 'w'))
simp = lambda l: LineString(l).simplify(.02).coords
json.dump({'side': ['M'+'L'.join(f'{(x+W/2)*100:.0f} {(H/2-y)*100:.0f}' for x, y in simp(l.intersection(slab)) ) for i, l in enumerate(L) if i and l.intersection(slab).geom_type == 'LineString'], 'trace': 'M'+'L'.join(f'{(x+W/2)*100:.0f} {(H/2-y)*100:.0f}' for x, y in simp(LineString(rad[0]).intersection(slab)))}, open(out/'crack.json', 'w'))
print(len(big), 'pieces', len(small), 'crumbs merged')
