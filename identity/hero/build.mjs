// One command rebuilds every picture of the hero:   node identity/hero/build.mjs [--stills]
// Needs: uv (numpy + Pillow for prep.py), ffmpeg on PATH, and playwright (extension/node_modules, or PLAYWRIGHT=<path to the package>).
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.join(HERE, '..', '..');
const OUT = path.join(REPO, 'site', 'assets');
const TMP = path.join(HERE, 'frames');
const STILLS = process.argv.includes('--stills');
const require = createRequire(path.join(REPO, 'extension', 'package.json'));
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const run = (cmd, args) => execFileSync(cmd, args, { stdio: ['ignore', 'ignore', 'inherit'] });
const ffmpeg = (...args) => run('ffmpeg', ['-y', '-v', 'error', ...args]);

run('uv', ['run', '--with', 'numpy', '--with', 'pillow', 'python', path.join(HERE, 'prep.py')]);

// The words are the page's own: lifted from site/index.html so a frame can never say something the page does not.
const page = fs.readFileSync(path.join(OUT, '..', 'index.html'), 'utf8');
const blocks = [...page.matchAll(/<div class="cloth-words">[\s\S]*?\n {4}<\/div>(?=\n {2}<\/figure>)/g)].map((m) => m[0]);
if (blocks.length !== 2) throw new Error(`expected the English and the Arabic words block, found ${blocks.length}`);
const words = { en: blocks[0], ar: blocks[1] };

const LOOP = 9, HOLD = 7.8;
const browser = await chromium.launch();
try {
  const tab = await browser.newPage();
  const open = async (opts) => {
    await tab.setViewportSize({ width: 1672, height: opts.banner ? 836 : 941 });
    await tab.goto(pathToFileURL(path.join(HERE, 'stage.html')).href);
    await tab.evaluate((o) => window.setup(o), opts);
  };
  const shot = async (t, file) => {
    await tab.evaluate((x) => window.render(x), t);
    await tab.screenshot({ path: file, ...(file.endsWith('.jpg') ? { quality: 95 } : {}) });
  };
  const frames = async (name, fps, opts) => {
    const dir = path.join(TMP, name);
    fs.mkdirSync(dir, { recursive: true });
    await open(opts);
    for (let i = 0; i < LOOP * fps; i++) await shot(i / fps, path.join(dir, `${String(i).padStart(4, '0')}.jpg`));
    return ['-framerate', String(fps), '-i', path.join(dir, '%04d.jpg')];
  };
  fs.mkdirSync(TMP, { recursive: true });

  if (STILLS) {
    for (const lang of ['en', 'ar']) {
      await open({ lang, words: words[lang], banner: true });
      await shot(HOLD, path.join(TMP, `still-banner-${lang}.png`));
    }
    await open({ lang: 'en', words: words.en });
    for (const t of [0, 1.6, 2.5, 3.4, 4.5, 5.6, HOLD, 8.6]) await shot(t, path.join(TMP, `still-${t}.png`));
  } else {
    // The page's loop: art only, the words are HTML on top of it.
    const art = await frames('art', 30, { lang: 'en' });
    // The loop the page plays is denoised first: moving grain in a still weave is what costs the bytes.
    const web = 'hqdn3d=4:3:9:9,scale=1120:630';
    const x264 = ['-an', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-movflags', '+faststart'];
    ffmpeg(...art, '-vf', web, ...x264, '-crf', '32', path.join(OUT, 'hero.mp4'));
    ffmpeg(...art, '-vf', web, '-an', '-pix_fmt', 'yuv420p', '-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '52', '-row-mt', '1', path.join(OUT, 'hero.webm'));
    ffmpeg('-i', path.join(TMP, 'art', `${String(HOLD * 30).padStart(4, '0')}.jpg`), '-vf', 'scale=1280:720', '-c:v', 'libwebp', '-quality', '32', path.join(OUT, 'hero-poster.webp'));

    for (const lang of ['en', 'ar']) {
      const s = lang === 'en' ? '' : '-ar';
      const banner = await frames(`banner-${lang}`, 30, { lang, words: words[lang], banner: true });
      const hold = path.join(TMP, `banner-${lang}`, `${String(HOLD * 30).padStart(4, '0')}.jpg`);
      ffmpeg(...banner, '-vf', 'scale=1280:640:flags=lanczos', ...x264, '-crf', '27', path.join(OUT, `banner${s}.mp4`));
      ffmpeg('-i', hold, '-vf', 'scale=1280:640:flags=lanczos', path.join(OUT, `social-preview${s}.png`));
      ffmpeg('-i', hold, '-vf', 'scale=640:320:flags=lanczos', '-c:v', 'libwebp', '-quality', '25', path.join(OUT, `banner-poster${s}.webp`));
      // The README gif opens on the finished report, so a reader who sees one frame sees the whole story.
      ffmpeg(...banner, '-filter_complex', `[0:v]split[h][t];[h]trim=start=${HOLD},setpts=PTS-STARTPTS[a];[t]trim=end=${HOLD},setpts=PTS-STARTPTS[b];[a][b]concat,fps=10,scale=960:480:flags=lanczos,split[x][y];[x]palettegen=max_colors=96:stats_mode=diff[p];[y][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle`, '-loop', '0', path.join(OUT, `banner${s}.gif`));
    }
    // Share cards under 700 KB: chat apps drop heavy previews.
    for (const f of ['social-preview.png', 'social-preview-ar.png']) run('uv', ['run', '--with', 'pillow', 'python', '-c', 'import sys; from PIL import Image; Image.open(sys.argv[1]).convert("RGB").quantize(256, method=Image.Quantize.MAXCOVERAGE).save(sys.argv[1], optimize=True)', path.join(OUT, f)]);
    fs.copyFileSync(path.join(OUT, 'social-preview.png'), path.join(OUT, 'banner.png'));
  }
} finally {
  await browser.close();
}
console.log(STILLS ? `stills in ${TMP}` : 'hero built into site/assets');
