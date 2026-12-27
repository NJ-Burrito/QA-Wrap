"""site_build.py: writes site/index.html (both languages from one list) and the stone tile. Run it again after any wording change, then
node extension/tools/test-site-csp.mjs --write"""
import json, pathlib, re, html
import numpy as np
from PIL import Image, ImageFilter
R = pathlib.Path(__file__).resolve().parents[2]; S = R/'site'; HERE = pathlib.Path(__file__).parent; E = lambda s: html.escape(s, quote=True)
V = json.loads((R/'extension/manifest.json').read_text('utf8'))['version']; C = json.loads(re.sub(r'-\d+\.\d+\.\d+\.png', f'-{V}.png', (HERE/'cards.json').read_text('utf8'))); K = json.loads((HERE/'crack.json').read_text('utf8'))
rng = np.random.default_rng(27); f = np.fft.fftfreq(512); q = np.hypot(*np.meshgrid(f, f)); n = np.zeros((512, 512))   # a tile that repeats without a seam
for e, a in ((1.7, 1.0), (.55, .9)): z = np.fft.ifft2(np.fft.fft2(rng.normal(size=(512, 512)))/np.maximum(q, 1/512)**e).real; n += a*(z-z.mean())/z.std()
pore = np.fft.ifft2(np.fft.fft2(rng.normal(size=(512, 512)))*np.exp(-(q*3.2)**2)).real; pore = (pore > np.quantile(pore, .9925))
t = 247+n*1.9-pore*11; Image.fromarray(np.clip(np.stack([t+1, t, t-3], -1), 0, 255).astype('uint8')).save(S/'assets/stone.webp', quality=82, method=6)
def both(fn, cls='', tag='div'): return ''.join(f'<{tag} class="{cls}" data-lang-block="{l}" lang="{l}" dir="{"ltr" if l == "en" else "rtl"}">{fn(i, l)}</{tag}>\n' for i, l in enumerate(('en', 'ar')))
REL, EDGE, FF, GH = 'https://github.com/NJ-Burrito/QA-Wrap/releases/latest', 'https://microsoftedge.microsoft.com/addons/detail/nidbfaeniiaagkecgkiapcebojbjfbha', 'https://addons.mozilla.org/firefox/addon/qa-wrap/', 'https://github.com/NJ-Burrito/QA-Wrap'
t_ = lambda i, *p: p[i]
def hero(i, l):
    h = t_(i, 'h1', 'p class="h1"'); return f'''<{h}>{t_(i, '<em>It broke.</em> Here’s the click.', '<em>تعطلت الصفحة.</em> وهذه هي النقرة.')}</{h.split()[0]}><div><p>{t_(i, 'QA Wrap is a free browser extension for people who test by hand. It records the test, finds the click behind each failure, and writes the bug report.', 'QA Wrap إضافة متصفح مجانية لمن يختبر بيده. تسجل الاختبار، وتجد النقرة وراء كل عطل، وتكتب تقرير الخلل.')}</p>
<p class="actions"><a class="key" href="#store">{t_(i, 'Get QA Wrap, free', 'احصل على QA Wrap مجانا')}</a><a class="key plain" href="#break">{t_(i, 'Break this page', 'عطل هذه الصفحة')}</a></p></div>'''
def film(i, l):
    a = t_(i, 'A checkout page carved in stone. Pay now is pressed, the slab cracks and breaks, time runs back, and the red crack returns to the key. The slab turns round: its back is the finished bug report.', 'صفحة دفع منحوتة في الحجر. يُضغط «ادفع الآن» فيتشقق اللوح وينكسر، ثم يعود الزمن ويرجع الشق الأحمر إلى الزر. يدور اللوح، وعلى ظهره تقرير الخلل جاهزا.')
    return f'''<video muted loop playsinline preload="none" poster="assets/slab-{l}.webp" data-still="assets/slab-{l}-report.webp" width="1600" height="800" aria-label="{a}"><source src="assets/slab-{l}.webm" type="video/webm"><source src="assets/slab-{l}.mp4" type="video/mp4"></video>
<button type="button" aria-pressed="true" aria-label="{t_(i, 'Play or pause the film', 'تشغيل الفيلم أو إيقافه')}"><svg class="pa" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg><svg class="pl" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 4l13 8-13 8z"/></svg></button>'''
CR = '<svg class="crack" viewBox="0 0 640 400" preserveAspectRatio="none" aria-hidden="true">'+''.join(f'<path class="sd" pathLength="1" d="{p}"/>' for p in K['side'])+f'<path class="tr" pathLength="1" d="{K["trace"]}"/></svg>'
def demo(i, l):
    return f'''<h2>{t_(i, 'Go on, break it.', 'هيا، عطلها.')}</h2><p class="lead">{t_(i, 'Type something, then press Pay now. The report on the other side is made from what you really did.', 'اكتب شيئا ثم اضغط «ادفع الآن». التقرير في الجهة الأخرى مكتوب مما فعلته أنت.')}</p>
<div class="bench"><div class="slab page"><span class="rec"><i></i><b>00:00</b></span><h3 data-n="{t_(i, 'Checkout', 'الدفع')}">{t_(i, 'Checkout', 'الدفع')}</h3><form autocomplete="off"><label for="n-{l}">{t_(i, 'Name', 'الاسم')}</label><input class="field" id="n-{l}" name="name" dir="auto" maxlength="40" value="{t_(i, 'Lina Haddad', 'لينا حداد')}"><label for="c-{l}">{t_(i, 'Card (use a made-up number)', 'البطاقة (استخدم رقما وهميا)')}</label><input class="field" id="c-{l}" name="card" inputmode="numeric" maxlength="19" dir="ltr" value="0000 0000 0000 4242">
<div class="pay"><span class="sum" data-n="{t_(i, 'Total', 'المجموع')}">{t_(i, 'Total', 'المجموع')}<b>24.00</b></span><button class="key go" type="submit">{t_(i, 'Pay now', 'ادفع الآن')}</button></div><p class="oops" role="status"></p></form>{CR}</div>
<div class="slab rep" tabindex="-1" aria-live="polite"><div class="wait"><h3>{t_(i, 'The report', 'التقرير')}</h3><p>{t_(i, 'Nothing has failed yet.', 'لم يتعطل شيء بعد.')}</p></div><div class="body" hidden><h3 class="ti"></h3><div class="pair"><div><small>{t_(i, 'You did', 'ما فعلته')}</small><b class="d"></b></div><span class="ms" dir="ltr"></span><div class="then"><small>{t_(i, 'Then', 'ثم')}</small><b dir="ltr">POST /api/orders › 500</b></div></div>
<strong>{t_(i, 'Steps to reproduce', 'خطوات إعادة الإنتاج')}</strong><ol></ol><p class="actions"><button type="button" class="key copy">{t_(i, 'Copy report', 'انسخ التقرير')}</button><button type="button" class="key plain again">{t_(i, 'Mend it', 'أصلحها')}</button></p></div></div></div>
<p class="note">{t_(i, 'A model of the tool, running only in this tab: the shop and its error are not real, and nothing you type is sent or stored. For the real extension, use the <a href="try/">practice page</a>.', 'نموذج عن الأداة يعمل في هذا التبويب فقط: المتجر وخطؤه ليسا حقيقيين، ولا يُرسل ما تكتبه ولا يُحفظ. لتجربة الإضافة نفسها استخدم <a href="try/">صفحة التدريب</a>.')}</p>'''
def shots(i, l):
    F = ''.join(f'<figure class="slab"><img src="{s["src"]}" width="{s["w"]}" height="{s["h"]}" loading="lazy" decoding="async" alt="{s["alt"]}"><figcaption>{c}</figcaption></figure>' for s, c in zip(C['shots'][l], t_(i, ('The failure, next to the click before it.', 'One switch, one Stop button, nineteen tools.', 'A live count while you test.', 'Values worth trying, for this exact field.', 'The ticket, filled in and ready to send.'), ('العطل، وبجانبه النقرة التي سبقته.', 'مفتاح واحد وزر إيقاف واحد وتسع عشرة أداة.', 'عداد حي أثناء الاختبار.', 'قيم تستحق التجربة، لهذا الحقل تحديدا.', 'التذكرة معبأة وجاهزة للإرسال.'))))
    return f'<h2>{t_(i, "This is the real thing.", "وهذه هي الأداة نفسها.")}</h2><div class="shots">{F}</div>'
TOOLS = [(('Capture', 'التقاط'), [('Take a screenshot', 'Kept with the session, marked up if you like.', 'التقط صورة', 'تُحفظ مع الجلسة، ويمكنك التأشير عليها.'), ('Record the screen', 'This tab or the whole screen, as a video.', 'سجل الشاشة', 'هذا التبويب أو الشاشة كلها، مقطع فيديو.'), ('Check another size', 'The same page in a real phone, tablet or laptop window.', 'جرب مقاسا آخر', 'الصفحة نفسها في نافذة بمقاس هاتف أو لوحي أو حاسوب.'), ('Mask real data', 'Cover anything before it reaches a picture or the report.', 'أخف البيانات الحقيقية', 'غط أي شيء قبل أن يصل إلى صورة أو إلى التقرير.')]),
 (('Check', 'الفحص'), [('Check accessibility', 'What would stop somebody using a keyboard or a screen reader.', 'افحص إمكانية الوصول', 'ما قد يمنع من يستخدم لوحة المفاتيح أو قارئ الشاشة.'), ('Check page speed', 'How fast this page really drew and answered.', 'افحص سرعة الصفحة', 'السرعة الفعلية لرسم الصفحة واستجابتها.'), ('Check the links', 'Asks every link whether it still answers.', 'افحص الروابط', 'يسأل كل رابط إن كان لا يزال يستجيب.'), ('Measure code coverage', 'Which of the page’s own code ran while you used it.', 'قس تغطية الشيفرة', 'أي جزء من شيفرة الصفحة عمل أثناء استخدامك.'), ('Check the fine print', 'Policies, consent, trackers, and who is behind the page.', 'افحص الشروط الدقيقة', 'السياسات والموافقة وأدوات التتبع ومن يقف خلف الصفحة.')]),
 (('Design', 'التصميم'), [('Design the values', 'Point at a field, get the values worth testing and why.', 'صمم القيم', 'أشر إلى حقل وخذ القيم الجديرة بالاختبار ولماذا.'), ('Try nasty values', 'Awkward values built for that exact field.', 'جرب قيما خبيثة', 'قيم صعبة مصممة لذلك الحقل تحديدا.'), ('Fill the form', 'Every field at once, with values a tester would pick.', 'املأ النموذج', 'كل الحقول دفعة واحدة، بقيم يختارها مختبر.'), ('Map the page', 'Every control, as a page object for your test suite.', 'ارسم خريطة الصفحة', 'كل عنصر تحكم، في كائن صفحة لاختباراتك.'), ('Copy a locator', 'The one line of code a test needs to find it again.', 'انسخ محدد عنصر', 'سطر الشيفرة الذي يحتاجه الاختبار ليجده مجددا.'), ('Draw the flow', 'What you just did, as a one-page diagram.', 'ارسم مخطط سير العمل', 'ما فعلته للتو، في مخطط من صفحة واحدة.'), ('Reverse-engineer the spec', 'The page read back as a draft specification.', 'استخرج المواصفة', 'الصفحة مقروءة من جديد كمسودة مواصفة.'), ('Send a request', 'Call the site’s own API as the signed-in user.', 'أرسل طلبا', 'ناد واجهة الموقع نفسه بصفتك المستخدم المسجل.')]),
 (('Break', 'الإخلال'), [('Break a request', 'Make the site fail on purpose, then let it work again.', 'عطل طلبا', 'اجعل الموقع يفشل عمدا، ثم دعه يعمل من جديد.'), ('Stress the layout', 'Flip it right to left and stretch every label.', 'اختبر التخطيط تحت الضغط', 'اقلب الاتجاه وأطل كل تسمية.')])]
def tools(i, l):
    L = ''.join(f'<li><button type="button" class="tile" aria-pressed="false"><span class="fr slab"><small class="grp">{g[i]}</small><b>{E(x[2*i])}</b></span><span class="bk slab">{E(x[2*i+1])}</span></button></li>' for g, T in TOOLS for x in T)
    assert L.count('<li>') == 19; L += f'<li><a class="tile end" href="#store">{t_(i, "All nineteen, free", "كلها مجانا")}</a></li>'; return f'<h2>{t_(i, "Nineteen tools. Turn one over.", "تسع عشرة أداة. اقلب واحدة.")}</h2><ul class="tiles">{L}</ul>'
def goes(i, l):
    T = ''.join(f'<li class="slab" dir="ltr">{x}</li>' for x in ('Jira', 'GitHub', 'GitLab', 'Azure DevOps', 'Linear', 'YouTrack', 'Trello', 'Asana', 'ClickUp', 'Shortcut'))
    return f'''<h2>{t_(i, 'Then hand it over.', 'ثم سلمه.')}</h2><p class="lead">{t_(i, 'File it, copy it, or save it: Markdown, HTML, Excel, a Playwright test and more, with your notes in Word. Coding agents can read it too, through a <a href="https://www.npmjs.com/package/qa-wrap-bridge">read-only MCP bridge</a>.', 'أرسله أو انسخه أو احفظه: Markdown وHTML وExcel واختبار Playwright وغيرها، وملاحظاتك في Word. ويستطيع وكيل البرمجة قراءته أيضا عبر <a href="https://www.npmjs.com/package/qa-wrap-bridge">جسر MCP للقراءة فقط</a>.')}</p><ul class="goes">{T}</ul>'''
def private(i, l):
    Z = ''.join(f'<li><b>0</b>{x}</li>' for x in t_(i, ('QA Wrap servers', 'accounts', 'usage reports sent'), ('خوادم لـ QA Wrap', 'حسابات', 'تقارير استخدام مرسلة')))
    return f'''<h2>{t_(i, 'It stays with you.', 'يبقى عندك.')}</h2><ul class="zeros">{Z}</ul><p class="lead">{t_(i, 'Nothing leaves your computer until you send it to Jira, a tracker or a webhook. Once a day it can ask GitHub whether there is a new version. <a href="trust.html">Check it yourself</a>.', 'لا شيء يغادر جهازك حتى ترسله إلى Jira أو أداة تتبع أو ويب هوك. ويمكنه مرة في اليوم أن يسأل GitHub عن إصدار جديد. <a href="trust.html">تحقق بنفسك</a>.')}</p>'''
def watch(i, l):
    card = lambda c: f'<li class="slab"><a href="{c["src"]}"><img src="{c["img"]}" width="1280" height="720" loading="lazy" decoding="async" alt=""></a><h3>{c["t"]}<small>{c["time"]}</small></h3><p>{c["d"]}</p></li>'
    s = t_(i, '', '-ar'); com = dict(src=f'media/qa-wrap-commercial-40s{s}.mp4', img=f'media/qa-wrap-commercial-40s{s}-1280.jpg', t=t_(i, 'QA Wrap in 40 seconds', 'QA Wrap في 40 ثانية'), d=t_(i, 'One bug, from the click to the ticket.', 'خلل واحد، من النقرة إلى التذكرة.'), time=t_(i, '40 s', '40 ث'))
    return f'''<h2>{t_(i, 'Learn it in a minute.', 'تعلمها في دقيقة.')}</h2><ul class="reel" id="tutorials-{l}">{''.join(map(card, C['tutorials'][l]))}</ul><p class="reel-h">{t_(i, 'Seven films about what it does', 'سبعة أفلام عما تفعله')}</p><ul class="reel">{card(com)}{''.join(map(card, C['films'][l]))}</ul>'''
def get(i, l):
    B = [('Chrome', REL, t_(i, 'Download the zip from the latest release and load it once. It then checks for new versions itself.', 'نزل الملف المضغوط من آخر إصدار وحمله مرة واحدة، ثم يفحص بنفسه الإصدارات الجديدة.'), t_(i, 'Download', 'نزل')), ('Edge', EDGE, t_(i, 'One press from Microsoft Edge Add-ons.', 'بضغطة واحدة من متجر إضافات Microsoft Edge.'), t_(i, 'Add to Edge', 'أضف إلى Edge')), ('Firefox', FF, t_(i, 'One press from Firefox Add-ons. No screen recording there.', 'بضغطة واحدة من إضافات Firefox. تسجيل الشاشة غير متاح فيه.'), t_(i, 'Add to Firefox', 'أضف إلى Firefox'))]
    return f'''<h2>{t_(i, 'Free. Open source. Yours.', 'مجانية. مفتوحة المصدر. لك.')}</h2><div class="get">{''.join(f'<div class="slab"><h3 dir="ltr">{n}</h3><p>{p}</p><a class="key" href="{u}">{b}</a></div>' for n, u, p, b in B)}</div>
<details class="fold steps-f"><summary>{t_(i, 'Chrome, step by step', 'Chrome خطوة بخطوة')}</summary><ol class="steps">{t_(i, '<li>Unzip the file into a folder you will keep.</li><li>Open <code>chrome://extensions</code> and turn on Developer mode.</li><li>Press Load unpacked and choose the folder.</li>', '<li>فك ضغط الملف في مجلد تحتفظ به.</li><li>افتح <code dir="ltr">chrome://extensions</code> وفعل وضع المطور.</li><li>اضغط «تحميل إضافة غير معبأة» واختر المجلد.</li>')}</ol></details>
<p class="note">{t_(i, f'The latest release is {V}. The Edge and Firefox stores can be a version behind. QA Wrap is not on the Chrome Web Store, and the Opera listing is in review.', f'آخر إصدار هو {V}، وقد يتأخر عنه متجرا Edge وFirefox. لا يوجد QA Wrap في متجر Chrome الإلكتروني، وإدراج Opera قيد المراجعة.')}</p>'''
QA = [(('Is it really free?', 'Yes. No paid plan and no account. The licence is MIT and the source is on GitHub.'), ('هل هي مجانية فعلا؟', 'نعم. لا خطة مدفوعة ولا حساب. الرخصة MIT والمصدر على GitHub.')),
 (('Can it file the bug in Jira?', 'Yes. It drafts the ticket, shows what will be sent and what will not, and you press Send. Nine other trackers work too.'), ('هل ترسل الخلل إلى Jira؟', 'نعم. تكتب مسودة التذكرة وتعرض ما سيُرسل وما لن يُرسل، ثم تضغط إرسال. وتعمل معها تسع أدوات تتبع أخرى.')),
 (('Does it record all the time?', 'No. It sleeps until you wake it on a site, and records when you press start.'), ('هل تسجل طوال الوقت؟', 'لا. تبقى نائمة حتى توقظها على موقع، وتسجل حين تضغط البدء.')),
 (('Does it speak Arabic?', 'Yes. The whole tool and its reports work in Arabic and English.'), ('هل تعمل بالعربية؟', 'نعم. الأداة كلها وتقاريرها بالعربية والإنجليزية.')),
 (('How is it different from Jam, Marker.io or BugHerd?', 'Those share reports through their own cloud. QA Wrap has no server. <a href="alternatives.html">Compare them</a>.'), ('ما الفرق بينها وبين Jam وMarker.io وBugHerd؟', 'تلك تشارك التقارير عبر سحابتها. أما QA Wrap فبلا خادم. <a href="alternatives.html">قارن بينها</a>.'))]
def faq(i, l): return f'<h2>{t_(i, "Asked often.", "أسئلة متكررة.")}</h2><div class="faq">{"".join(f"<details class=fold><summary>{q[i][0]}</summary><p>{q[i][1]}</p></details>" for q in QA)}</div>'
sup = (S/'support.html').read_text('utf8'); head = sup[sup.index('<header class="masthead">'):sup.index('</header>')+9]; foot = sup[sup.index('<section class="more"'):sup.index('</body>')]
nav = lambda l, d, L: ''.join(f'<li data-lang-block="{l}" lang="{l}" dir="{d}"><a href="{u}">{n}</a></li>' for u, n in L)
head = re.sub(r'<ul>[\s\S]*?</ul>', '<ul>'+nav('en', 'ltr', (('#break', 'Try it'), ('#tools', 'Tools'), ('#watch', 'Films'), ('trust.html', 'Trust'), ('support.html', 'Support'), ('#store', 'Get it')))+nav('ar', 'rtl', (('#break', 'جربها'), ('#tools', 'الأدوات'), ('#watch', 'أفلام'), ('trust.html', 'الثقة'), ('support.html', 'الدعم'), ('#store', 'احصل عليها')))+'</ul>', head, count=1)
sec = lambda id_, fn, cls='band': f'<section class="{cls}" id="{id_}">\n{both(fn, "wrap")}</section>\n'
TI, DE, U = 'QA Wrap: it broke, here’s the click', 'Free browser extension for manual testers: it records your test, links every failure to the click behind it, and writes the bug report. Arabic and English.', 'https://nj-burrito.github.io/QA-Wrap/'
DAY = '2026-12-27'; strip = lambda s: re.sub(r'<[^>]+>', '', s)
LD = json.dumps({'@context': 'https://schema.org', '@graph': [{'@type': 'SoftwareApplication', 'name': 'QA Wrap', 'alternateName': 'QA-Wrap', 'url': U, 'applicationCategory': 'BrowserApplication', 'operatingSystem': 'Chrome, Edge, Firefox', 'softwareVersion': V, 'description': DE, 'inLanguage': ['en', 'ar'], 'license': 'https://opensource.org/license/mit', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'dateModified': DAY, 'downloadUrl': REL, 'installUrl': EDGE, 'sameAs': [GH, FF, EDGE], 'author': {'@type': 'Person', '@id': 'https://nj-burrito.github.io/#person', 'name': 'Nader Alzghoul', 'url': 'https://nj-burrito.github.io/', 'sameAs': ['https://github.com/NJ-Burrito', 'https://www.linkedin.com/in/nader-alzghoul']}, 'image': U+'assets/social-preview.png'},
 {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q[0][0], 'acceptedAnswer': {'@type': 'Answer', 'text': strip(q[0][1])}} for q in QA]}]}, ensure_ascii=False)
theme = re.search(r'<script>\(function\(\)\{try.*?</script>', sup).group(0); csp = re.search(r'<meta http-equiv="Content-Security-Policy"[^>]*>', sup).group(0)
page = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
{csp}
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TI}</title>
<meta name="description" content="{DE}">
<meta name="author" content="Nader Alzghoul (NJ-Burrito)">
<link rel="canonical" href="{U}">
<meta name="theme-color" content="#D2CBBE">
<meta property="og:type" content="website"><meta property="og:site_name" content="NJ-Burrito"><meta property="og:title" content="{TI}"><meta property="og:description" content="{DE}"><meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/social-preview.png"><meta property="og:image:width" content="1280"><meta property="og:image:height" content="640"><meta property="og:image:alt" content="A checkout page carved in stone, cracked from the Pay now key">
<meta property="og:locale" content="en_US"><meta property="og:locale:alternate" content="ar_JO"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{TI}"><meta name="twitter:description" content="{DE}"><meta name="twitter:image" content="{U}assets/social-preview.png"><meta name="twitter:image:alt" content="A checkout page carved in stone, cracked from the Pay now key">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
{theme}
<link rel="preload" href="assets/fonts/nj-sans.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/nj-serif-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/nj-font.css"><link rel="stylesheet" href="assets/site.css"><link rel="stylesheet" href="assets/home.css">
<script type="application/ld+json">{LD}</script>
</head>
<body data-lang="en">
<a class="skip" href="#main">Skip to content · انتقل إلى المحتوى</a>
{head}
<main id="main">
<section class="stage">
{both(hero, 'wrap')}{both(film, 'film-hero')}</section>
{sec('break', demo)}{sec('screens', shots)}{sec('tools', tools)}{sec('send', goes)}{sec('trust', private, 'band basalt')}{sec('watch', watch)}{sec('store', get)}{sec('faq', faq)}</main>
{foot}<script src="assets/home.js" defer></script>
</body>
</html>
'''
(S/'index.html').write_text(page, 'utf8', newline='\n'); print(len(page), 'bytes')
