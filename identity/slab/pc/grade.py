"""grade.py <frames root>: the last touch, in EffectCraft (ArtCraft suite), driven through its control port 9887. Run on the PC beside craft.py."""
import json, os, sys, time
from craft import App
a = App(9887, os.path.expandvars(r'%LOCALAPPDATA%\ArtCraft\Nightly\effectcraft\control\9887.token')) if len(sys.argv) < 3 else App(9887, sys.argv[2]); D = sys.argv[1]
GRADE = {'ec.color.brightnesscontrast': {'contrast': 14.0, 'brightness': -2.0}, 'ec.color.vibrance': {'vibrance': 14.0}, 'ec.blur.unsharp': {'amount': 55.0, 'radius': 1.1}}
for l in ('en', 'ar'):
    out = os.path.join(D, 'graded-'+l); os.makedirs(out, exist_ok=True)
    a('file.import', paths=[os.path.join(D, 'final-'+l, '0000.png')], sequence=True); comp = a('file.newCompFromSelection')['comps'][0]; a('comp.open', comp=comp)
    layer = a('comp.info')['layers'][0]['id']
    for e, P in GRADE.items():
        r = a('effect.apply', effect=e, layers=[layer])
        for k, v in P.items():
            for path in (f'effects.{e}.{k}', f'Effects/{e}/{k}', f'effects/{e}/{k}'):
                try: a('prop.set', layer=layer, path=path, value=v); break
                except Exception as x: last = x
            else: print('apply said', json.dumps(r)[:300]); raise last
    a('renderQueue.add', comp=comp, format='png', output=os.path.join(out, '[####].png'))
print(a('render.backend')); t = time.time(); print(json.dumps(a('renderQueue.render', wait=True))[:300]); print('%.0f s' % (time.time()-t), [len(os.listdir(os.path.join(D, 'graded-'+l))) for l in ('en', 'ar')])
