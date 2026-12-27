<div dir="rtl">

<p align="center"><a href="https://nj-burrito.github.io/QA-Wrap/?lang=ar"><img src="site/assets/banner-ar.webp" width="960" alt="صفحة دفع منحوتة في الحجر. يُضغط «ادفع الآن» فينكسر اللوح، ثم يعود الزمن ويرجع الشق الأحمر إلى الزر، ويدور اللوح ليظهر تقرير الخلل جاهزا."></a></p>

<p align="center"><a href="https://nj-burrito.github.io/ar/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/signature/nj-signature-dark.gif"><img src="docs/signature/nj-signature-light.gif" width="220" alt="توقيع نادر الزغول"></picture></a></p>

# QA Wrap

**تعطلت الصفحة. وهذه هي النقرة.**

إضافة متصفح مجانية لمن يختبر بيده. اضغط البدء واستخدم الموقع كعادتك. يسجل QA Wrap ما يحدث، ويجد النقرة التي سببت كل عطل، ويكتب تقرير خلل فيه الخطوات والطلب وأخطاء وحدة التحكم وصورة.

[الموقع](https://nj-burrito.github.io/QA-Wrap/?lang=ar) · [التنزيل](https://github.com/NJ-Burrito/QA-Wrap/releases/latest) · [عطل صفحة وشاهد](https://nj-burrito.github.io/QA-Wrap/?lang=ar#break) · [English](README.md)

## ما الذي تستلمه

| ما نقرته | ما أرسلته الصفحة | رد الخادم |
|---|---|---|
| **ادفع الآن** | `POST /api/orders` | **500**، خطأ |

> **خطوات إعادة الإنتاج**
> 1. كتبت «لينا حداد» في الاسم
> 2. كتبت «<bdi dir="ltr">•••• 4242</bdi>» في البطاقة
> 3. **نقرت «ادفع الآن»**

ويمكنك أيضا إعادة عرض الصفحة كما كانت. انسخ التقرير أو احفظه أو أرسله.

## احصل عليها

| المتصفح | الطريقة |
|---|---|
| Chrome | [نزل الملف المضغوط](https://github.com/NJ-Burrito/QA-Wrap/releases/latest)، فك ضغطه، افتح `chrome://extensions`، فعل وضع المطور، ثم اضغط **تحميل إضافة غير معبأة** |
| Edge | [متجر إضافات Microsoft Edge](https://microsoftedge.microsoft.com/addons/detail/nidbfaeniiaagkecgkiapcebojbjfbha) |
| Firefox | [إضافات Firefox](https://addons.mozilla.org/firefox/addon/qa-wrap/)، من دون تسجيل الشاشة |

قد تتأخر المتاجر عن آخر إصدار. والمتصفحان المختبران هما Chrome وEdge. وإدراج Opera قيد المراجعة. **لا توجد حزمة لمتصفح Safari.**

## تقريرك الأول

1. افتح الموقع الذي تختبره وأيقظ QA Wrap من شريط الأدوات.
2. اضغط **اختبر هذا الموقع**، أو <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>Q</kbd>.
3. اختبر. يعد شريط صغير المشكلات لحظة وقوعها.
4. اضغط **أوقف**، ثم **انسخ التقرير**.

ليس لديك موقع الآن؟ اضغط **افتح التجربة** في النافذة نفسها: لعبة من خمس مراحل قصيرة فيها أعطال تصطادها.

## تسع عشرة أداة لبقية العمل

ومن النافذة الصغيرة نفسها تفحص السرعة والروابط وإمكانية الوصول، وتملأ النماذج، وتجرب القيم الصعبة، وتعطل الطلبات عمدا.

| التقاط | الفحص | التصميم | الإخلال |
|---|---|---|---|
| التقط صورة | افحص إمكانية الوصول | صمم القيم | عطل طلبا |
| سجل الشاشة | افحص سرعة الصفحة | جرب قيما خبيثة | اختبر التخطيط تحت الضغط |
| جرب مقاسا آخر | افحص الروابط | املأ النموذج | |
| أخف البيانات الحقيقية | قس تغطية الشيفرة | ارسم خريطة الصفحة | |
| | افحص الشروط الدقيقة | انسخ محدد عنصر | |
| | | ارسم مخطط سير العمل | |
| | | استخرج المواصفة | |
| | | أرسل طلبا | |

## أين يذهب التقرير

- **أدوات التتبع:** <bdi dir="ltr">Jira, GitHub, GitLab, Azure DevOps, Linear, YouTrack, Trello, Asana, ClickUp, Shortcut</bdi>
- **الملفات:** Markdown وHTML وExcel واختبار Playwright وHAR وJUnit وCSV وغيرها. ويمكن أن تُحفظ ملاحظاتك في Word.
- **وكلاء البرمجة:** يتيح [`qa-wrap-bridge`](https://www.npmjs.com/package/qa-wrap-bridge)، وهو جسر MCP للقراءة فقط، لوكيلك أن يقرأ جلساتك. انظر [helper/](helper/).

## ماذا تفعل ببياناتك

تبقى الجلسة في متصفحك. لا خادم لـ QA Wrap ولا حساب ولا تتبع للاستخدام. لا شيء يغادر جهازك حتى ترسله إلى Jira أو أداة تتبع أو ويب هوك. الطلب التلقائي الوحيد يسأل GitHub عن آخر إصدار، ويمكنك إيقافه.

وتبقى الإضافة نائمة حتى توقظها على موقع. [الخصوصية](https://nj-burrito.github.io/QA-Wrap/privacy.html?lang=ar) · [تحقق بنفسك](https://nj-burrito.github.io/QA-Wrap/trust.html?lang=ar) · [أبلغ عن مشكلة أمنية](SECURITY.md)

## اعمل عليها

<div dir="ltr">

```sh
cd extension
npm ci --ignore-scripts
npm test          # the suites that need no browser window
npm run build     # dist/chrome and dist/edge, ready to load unpacked
```

</div>

| المجلد | ما فيه |
|---|---|
| [`extension/`](extension/) | الأداة، وابدأ من [ARCHITECTURE.md](extension/ARCHITECTURE.md) |
| [`helper/`](helper/) | جسر MCP |
| [`site/`](site/) | الموقع |
| [`identity/`](identity/) | الشعار والألوان ومصدر الفيلم في الأعلى |

[كيف تساهم](CONTRIBUTING.md) · [ما الذي تغير](extension/CHANGELOG.md) · [المساعدة](https://nj-burrito.github.io/QA-Wrap/support.html?lang=ar)

---

من تطوير [نادر الزغول](https://nj-burrito.github.io/ar/). [رخصة MIT](LICENSE)، وتحتفظ أجزاء الآخرين [برخصها](THIRD-PARTY-NOTICES.md).

</div>
