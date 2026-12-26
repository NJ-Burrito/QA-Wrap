# The hero: The Pulled Thread

One command rebuilds the site loop, the banners, the GIFs and both share cards into `site/assets/`:

    node identity/hero/build.mjs            # needs uv, ffmpeg and playwright (PLAYWRIGHT=<path> to use another install)
    node identity/hero/build.mjs --stills   # a few frames into identity/hero/frames/, for checking

- `art/` three photographs (flat cloth, the pulled thread, the linen patch). No words in them.
- `prep.py` cuts them into layers. `stage.html` draws any moment with `render(t)`.
- The words are read from the `cloth-words` blocks of `site/index.html` and placed by `site/assets/hero.css`,
  so the film, the pictures and the page say the same thing. Change a word there, then rebuild.
