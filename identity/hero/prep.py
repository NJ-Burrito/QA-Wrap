"""Cuts the three photographs in art/ into the layers stage.html draws. Run by build.mjs; output (layers/) is not tracked."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent
ART, OUT = HERE / 'art', HERE / 'layers'
OUT.mkdir(exist_ok=True)
load = lambda n: Image.open(ART / f'{n}.webp').convert('RGB')
cloth, snag, patch = load('cloth'), load('snag'), load('patch')
W, H = cloth.size

def mask(a, blur=0.8, grow=1):
    m = Image.fromarray((a * 255).astype(np.uint8))
    if grow > 1: m = m.filter(ImageFilter.MaxFilter(grow))
    return m.filter(ImageFilter.GaussianBlur(blur))

def rgba(rgb, alpha):
    out = rgb.copy(); out.putalpha(alpha); return out

def coral(im):
    a = np.asarray(im).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (r > 85) & (r - b > 40) & (r - g > 30)

yy, xx = np.mgrid[0:H, 0:W]
red = coral(snag) & (xx > 600)
KNOT = (1428, 362)
knot_zone = np.hypot(xx - KNOT[0], yy - KNOT[1]) < 92
rgba(snag, mask(red & ~knot_zone, grow=3)).save(OUT / 'thread.png')
rgba(snag, mask(red & knot_zone, grow=3)).save(OUT / 'knot.png')

# The puckered cloth without its thread: coral and its shadow are refilled from the flat cloth.
clean = Image.composite(cloth, snag, mask(red, blur=4, grow=17))
dist = np.hypot((xx - KNOT[0]) / 1.05, yy - KNOT[1])
rgba(clean, Image.fromarray((np.clip((430 - dist) / 210, 0, 1) * 255).astype(np.uint8))).save(OUT / 'pucker.png')

# Thread centreline (the S curve is a function of x) and a straightened strip of the real floss for the tail.
pts = []
for x in range(630, 1366, 8):
    ys = np.where(red[150:780, x])[0]
    if len(ys): pts.append([x, float(np.median(ys)) + 150])
ys_s = np.convolve(np.pad([p[1] for p in pts], 2, mode='edge'), np.ones(5) / 5, 'valid')
pts = [[p[0], round(float(y), 1)] for p, y in zip(pts, ys_s)]
(OUT / 'centre.js').write_text('window.CENTRE=' + json.dumps(pts) + ';', encoding='utf-8')

src = np.asarray(rgba(snag, mask(red, grow=3)))
P = np.array(pts, float)
seg = np.linalg.norm(np.diff(P, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
u = np.arange(s[int(len(s) * .08)], s[int(len(s) * .75)], 1.0)
cx, cy = np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])
tx, ty = np.gradient(cx), np.gradient(cy); n = np.hypot(tx, ty); tx, ty = tx / n, ty / n
v = np.arange(-26, 27)[:, None]
X = np.clip(np.rint(cx - ty * v).astype(int), 0, W - 1); Y = np.clip(np.rint(cy + tx * v).astype(int), 0, H - 1)
Image.fromarray(src[Y, X]).save(OUT / 'strip.png')

# The linen patch, turned to landscape. "plain" has its red stitches darned over so they can be sewn on screen.
whole = patch.copy()
# The needle lies over the lower right corner: cover it with the clean lower left corner, mirrored.
whole.paste(patch.crop((89, 1150, 389, 1333)).transpose(Image.FLIP_LEFT_RIGHT), (546, 1150))
box = whole.crop((89, 247, 846, 1333)).transpose(Image.ROTATE_90)
pred = coral(box)
plain = box.copy()
hole = mask(pred, blur=1.2, grow=9)
# fill each stitch from the linen 30 px further in
pw, ph = box.size
shifted = box.copy()
for dx, dy, region in [(0, 34, (0, 0, pw, 90)), (0, -34, (0, ph - 90, pw, ph)), (34, 0, (0, 90, 90, ph - 90)), (-34, 0, (pw - 90, 90, pw, ph - 90))]:
    l, t, r, b = region
    shifted.paste(box.crop((l + dx, t + dy, r + dx, b + dy)), (l, t))
plain = Image.composite(shifted, box, hole)
box.save(OUT / 'patch.png'); plain.save(OUT / 'patch-plain.png')

# The needle and its thread, keyed off the navy it was shot on.
nd = patch.crop((575, 1245, 865, 1470))
a = np.asarray(nd).astype(np.int16)
steel = (a.sum(axis=2) > 260) | (a[..., 0] - a[..., 2] > 45)
alpha = np.asarray(mask(steel, blur=0.7, grow=3)).copy()
keep = Image.new('L', nd.size, 0)
ImageDraw.Draw(keep).polygon([(0, 205), (30, 225), (290, 30), (290, 0), (255, 0)], fill=255)
rgba(nd, Image.fromarray(np.minimum(alpha, np.asarray(keep)))).save(OUT / 'needle.png')
cloth.save(OUT / 'cloth.png')
print('layers ok', pred.sum(), len(pts), box.size)

# Seamless weave tiles for the page: each crop is cross-faded with itself shifted by half (mirroring turns a twill into herringbone).
def tile(src, box, name, q):
    t = np.asarray(src.crop(box), float)
    n = t.shape[0]
    ramp = 1 - np.abs(np.linspace(-1, 1, n))
    wt = np.outer(ramp, ramp)[..., None]
    other = np.roll(t, (n // 2, n // 2), (0, 1))
    mean = t.mean((0, 1))
    wo = 1 - wt
    out = mean + ((t - mean) * wt + (other - mean) * wo) / np.sqrt(wt ** 2 + wo ** 2)
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(HERE.parents[1] / 'site' / 'assets' / name, quality=q, method=6)

tile(cloth, (880, 540, 1264, 924), 'cloth-tile.webp', 62)
tile(patch, (280, 580, 664, 964), 'linen-tile.webp', 62)

# "How it works": three close cuts of the same photographs, and the floss that joins them.
ASSETS = HERE.parents[1] / 'site' / 'assets'
cloth.crop((90, 145, 740, 805)).save(ASSETS / 'close-record.webp', quality=58, method=6)
snag.crop((1185, 178, 1671, 543)).resize((729, 548), Image.LANCZOS).save(ASSETS / 'close-knot.webp', quality=58, method=6)
box.resize((724, 505), Image.LANCZOS).save(ASSETS / 'close-patch.webp', quality=50, method=6)
floss = np.asarray(Image.open(OUT / 'strip.png').convert('RGBA'), float)[:, 40:360]
n = floss.shape[1]
wt = (1 - np.abs(np.linspace(-1, 1, n)))[None, :, None]
loop = Image.fromarray(np.clip(floss * wt + np.roll(floss, n // 2, 1) * (1 - wt), 0, 255).astype(np.uint8), 'RGBA')
loop.transpose(Image.ROTATE_90).save(ASSETS / 'thread-v.webp', quality=80, method=6)
loop.save(ASSETS / 'thread-h.webp', quality=80, method=6)
