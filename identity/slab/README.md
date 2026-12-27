# One slab, two sides

The source of the hero film, the website theme and the README animation. The idea is in [PROPOSAL.md](PROPOSAL.md).

| Step | File | Makes |
|---|---|---|
| 1 | `node faces.mjs <maps>` | the two carved faces and every label, in English and Arabic |
| 2 | `python fracture.py <maps>` | the cracks and the sixteen pieces; copy `crack.json` here, the website draws the same crack |
| 3 | `python parts.py <maps>` | the pointer, the keys and the turntable, as sources for Sculta, a 3D modeller written in Rust: `sculta eval --scene --out x.glb x.sculta` |
| 4 | `blender -b --factory-startup -P pc/scene.py -- <en or ar> <frames> 1600 32 0-365` | 366 frames. A stopped render goes on where it was |
| 5 | `python pc/grade.py <out>` | contrast, vibrance and sharpness, in EffectCraft (ArtCraft), opened with `--control 9887` |
| 6 | `node finish.mjs <frames> <en or ar>` | the site film, the README animation, the still and the share picture |
| 7 | `python site_build.py`, then `node extension/tools/test-site-csp.mjs --write` | `site/index.html` |

`pc/scene.py` reads its maps from a `maps` folder beside it. All timing is in one line of it: `F = dict(...)`.

Rules: the slab is limestone, red is only ever a failure, ochre is only ever something to press, and the sun is at the top left.
