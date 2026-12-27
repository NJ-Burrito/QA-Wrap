// faces.mjs <out>: the two carved faces and the small parts, as maps. R = cut depth, G = dark ink in the cut, B = red ink in the cut.
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)), repo = path.resolve(here, '../..'), out = path.resolve(process.argv[2]); fs.mkdirSync(out, { recursive: true });
const { chromium } = createRequire(path.join(repo, 'extension/package.json'))('playwright');
const font = (f) => `data:font/woff2;base64,${fs.readFileSync(path.join(repo, 'site/assets/fonts', f)).toString('base64')}`;
export const T = {
  en: { dir: 'ltr', title: 'Checkout', f1: 'Name', v1: 'Lina Haddad', f2: 'Card', v2: '•••• •••• •••• 4242', total: 'Total', sum: '24.00', pay: 'Pay now',
    broke: 'Pay now returns 500', did: 'You did', didv: 'Clicked Pay now', then: 'Then', thenv: 'POST /api/orders › 500', ms: '12 ms', steps: 'Steps to reproduce',
    s: ['Typed “Lina Haddad” into Name', 'Typed “•••• 4242” into Card', 'Clicked Pay now'], copy: 'Copy report', chips: ['500', 'POST /api/orders', 'Clicked Pay now'], rec: 'Recording' },
  ar: { dir: 'rtl', title: 'الدفع', f1: 'الاسم', v1: 'لينا حداد', f2: 'البطاقة', v2: '•••• •••• •••• 4242', total: 'المجموع', sum: '24.00', pay: 'ادفع الآن',
    broke: '«ادفع الآن» يعيد الخطأ 500', did: 'ما فعلته', didv: 'نقرت «ادفع الآن»', then: 'ثم', thenv: 'POST /api/orders › 500', ms: '12 ms', steps: 'خطوات إعادة الإنتاج',
    s: ['كتبت «لينا حداد» في الاسم', 'كتبت «<b class=x style="font-weight:400">•••• 4242</b>» في البطاقة', 'نقرت «ادفع الآن»'], copy: 'انسخ التقرير', chips: ['500', 'POST /api/orders', 'نقرت «ادفع الآن»'], rec: 'تسجيل' } };
// colours on black: cut without ink = #800000 (depth only); dark ink = #ffff00; red ink = #ff00ff
const css = `@font-face{font-family:S;src:url(${font('nj-sans.woff2')});font-weight:100 900}@font-face{font-family:D;src:url(${font('nj-serif-display.woff2')});font-weight:100 900}
*{box-sizing:border-box;margin:0}body{background:#000;font-family:S;color:#ff0}.f{width:2560px;height:1600px;position:relative;padding:150px 190px}
h1{font:400 190px/1 D}.l{font-size:58px;font-weight:600}.box{border-radius:30px;background:#700000;height:170px;display:flex;align-items:center;padding:0 54px;font-size:80px;margin-top:22px}
.row{margin-top:58px}.r{color:#f0f}.x{unicode-bidi:isolate;direction:ltr}`;
const front = (t) => `<div class=f><h1>${t.title}</h1><div class=row style="margin-top:80px"><div class=l>${t.f1}</div><div class=box>${t.v1}</div></div><div class=row><div class=l>${t.f2}</div><div class=box><span class=x>${t.v2}</span></div></div>
<div style="position:absolute;bottom:170px;inset-inline-start:190px"><div class=l>${t.total}</div><div style="font:400 140px/1.1 D">${t.sum}</div></div><div style="position:absolute;inset-inline-end:158px;top:1112px;width:824px;height:336px;border-radius:66px;background:#a00000"></div></div>`;
const back = (t) => `<div class=f style="padding-top:130px"><div style="position:absolute;${t.dir === 'rtl' ? 'left' : 'right'}:190px;top:140px;display:flex;align-items:center;gap:26px;font:400 84px/1 D" dir=ltr><svg width="124" height="124" viewBox="6 6 52 52" fill="none" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(-2 1)"><path stroke="#ff0" d="M45.01 37.98 A17 17 0 1 0 34.97 46.26"/><path stroke="#f0f" d="M36 36L42.5 44L55 20"/></g></svg>QA Wrap</div><h1 style="font-size:146px">${t.broke}</h1>
<div style="display:flex;gap:190px;margin-top:70px;position:relative"><div class=box style="height:250px;flex:1;display:block;padding:36px 50px;margin:0"><div class=l>${t.did}</div><div style="font-size:78px;font-weight:700;margin-top:14px">${t.didv}</div></div>
<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-size:52px;font-weight:700" class=x>${t.ms}</div>
<div class="box r" style="height:250px;flex:1;display:block;padding:36px 50px;margin:0"><div class=l>${t.then}</div><div style="font-size:${t.dir === 'rtl' ? 70 : 70}px;font-weight:700;margin-top:18px;white-space:nowrap"><span class=x>${t.thenv}</span></div></div></div>
<div class=l style="margin-top:84px">${t.steps}</div>${t.s.map((s, i) => `<div style="display:flex;gap:40px;font-size:78px;margin-top:34px;${i === 2 ? 'font-weight:800' : ''}" class="${i === 2 ? 'r' : ''}"><span>${i + 1}</span><span>${s}</span></div>`).join('')}<div style="position:absolute;inset-inline-end:158px;top:1112px;width:824px;height:336px;border-radius:66px;background:#a00000"></div></div>`;
const b = await chromium.launch(); const meta = {};
for (const [lang, t] of Object.entries(T)) {
  const shot = async (name, html, w, h) => { const p = await b.newPage({ viewport: { width: w, height: h } }); await p.setContent(`<html dir=${t.dir} lang=${lang}><style>${css}</style><body>${html}`); await p.evaluate(() => document.fonts.ready);
    const over = await p.evaluate(() => [...document.querySelectorAll('.f *')].some((e) => { const r = e.getBoundingClientRect(); return r.right > innerWidth - 60 || r.left < 60 || r.bottom > innerHeight - 40; })); if (over) throw new Error(`${lang} ${name}: text runs off the slab`);
    await p.screenshot({ path: path.join(out, `${name}-${lang}.png`) }); await p.close(); };
  await shot('front', front(t), 2560, 1600); await shot('back', back(t), 2560, 1600);
  const label = async (name, s, size, h, dot) => { const p = await b.newPage({ viewport: { width: 1600, height: h } }); await p.setContent(`<html dir=${t.dir} lang=${lang}><style>${css}</style><body><div id=a style="display:inline-flex;align-items:center;gap:26px;height:${h}px;padding:0 60px;font-size:${size}px;font-weight:700;white-space:nowrap">${dot ? '<i style="width:34px;height:34px"></i>' : ''}<span ${/^[A-Z0-9]/.test(s) ? 'class=x' : ''}>${s}</span></div>`);
    await p.evaluate(() => document.fonts.ready); const e = p.locator('#a'); const r = await e.boundingBox(); await e.screenshot({ path: path.join(out, `${name}-${lang}.png`) }); meta[`${name}-${lang}`] = r.width / r.height; await p.close(); };
  await label('pay', t.pay, 118, 250); await label('copy', t.copy, 100, 220); await label('rec', t.rec, 70, 130, 1); for (const i of [0, 1, 2]) await label(`chip${i}`, t.chips[i], 78, 150);
}
fs.writeFileSync(path.join(out, 'parts.json'), JSON.stringify(meta)); await b.close(); console.log(meta);
