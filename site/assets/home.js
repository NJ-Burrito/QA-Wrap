/* QA-Wrap home page: the film's pause button, the tiles that turn, and "break it yourself".
   Break it yourself is a model, and the page says so: the shop is fake and so is the server's answer. The steps, the clock and the report are
   the visitor's own, made in this tab. No request is sent and nothing is stored. */
(function () {
  'use strict';
  var d = document, still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  d.querySelectorAll('.film-hero').forEach(function (h) {
    var v = h.querySelector('video'), b = h.querySelector('button'), held = still, end = v.getAttribute('data-still');
    if (still && end) v.poster = end; /* no motion: the picture is the finished report, the whole idea in one frame */
    function paint() { b.setAttribute('aria-pressed', String(v.paused)); }
    if (!('IntersectionObserver' in window)) { v.controls = true; b.hidden = true; return; }
    v.addEventListener('play', paint); v.addEventListener('pause', paint); paint();
    b.addEventListener('click', function () { held = !v.paused; if (held) v.pause(); else v.play().catch(function () {}); });
    new IntersectionObserver(function (e) { if (e[0].isIntersecting) { if (!held) { v.preload = 'auto'; v.play().catch(function () {}); } } else v.pause(); }, { threshold: 0.15 }).observe(h);
  });
  d.querySelectorAll('.tile').forEach(function (t) { t.addEventListener('click', function () { t.setAttribute('aria-pressed', String(t.getAttribute('aria-pressed') !== 'true')); }); });

  var W = {
    en: { typed: function (v, f) { return 'Typed “' + v + '” into ' + f; }, clear: function (f) { return 'Cleared ' + f; }, clicked: function (t) { return 'Clicked ' + t; }, oops: 'Something went wrong.', title: function (p) { return p + ' returns 500'; }, copied: 'Copied', copy: 'Copy report', name: 'Name', card: 'Card', steps: 'Steps to reproduce', did: 'You did', then: 'Then', demo: 'From the demo on the QA-Wrap site. The shop and its server are not real.' },
    ar: { typed: function (v, f) { return 'كتبت «' + v + '» في ' + f; }, clear: function (f) { return 'مسحت ' + f; }, clicked: function (t) { return 'نقرت «' + t + '»'; }, oops: 'حدث خطأ ما.', title: function (p) { return '«' + p + '» يعيد الخطأ 500'; }, copied: 'نُسخ', copy: 'انسخ التقرير', name: 'الاسم', card: 'البطاقة', steps: 'خطوات إعادة الإنتاج', did: 'ما فعلته', then: 'ثم', demo: 'من التجربة في موقع QA-Wrap. المتجر وخادمه ليسا حقيقيين.' } };
  d.querySelectorAll('.bench').forEach(function (B) {
    var T = W[B.closest('[lang]').lang === 'ar' ? 'ar' : 'en'], page = B.querySelector('.page'), rep = B.querySelector('.rep'), form = B.querySelector('form'), pay = B.querySelector('.go'), oops = B.querySelector('.oops'), clock = B.querySelector('.rec b');
    var wait = B.querySelector('.wait'), body = B.querySelector('.body'), steps = [], t0 = 0, tick = 0, busy = false, was = {};
    function start() { if (t0) return; t0 = performance.now(); tick = setInterval(function () { var s = Math.floor((performance.now() - t0) / 1000); clock.textContent = ('0' + Math.floor(s / 60) % 60).slice(-2) + ':' + ('0' + s % 60).slice(-2); }, 500); }
    function mask(el) { var v = el.value.trim(); return '\u2068' + (el.name === 'card' ? '•••• ' + v.replace(/\D/g, '').slice(-4) : v.slice(0, 40)) + '\u2069'; } /* isolates keep a Latin name whole inside an Arabic line */
    form.querySelectorAll('input').forEach(function (i) {
      was[i.name] = i.value;
      i.addEventListener('input', start);
      i.addEventListener('change', function () { if (i.value === was[i.name]) return; was[i.name] = i.value; steps.push(i.value.trim() ? T.typed(mask(i), T[i.name]) : T.clear(T[i.name])); });
    });
    page.addEventListener('click', function (e) { var h = e.target.closest('h3,.sum'); if (h && !busy) { start(); steps.push(T.clicked(h.getAttribute('data-n') || h.textContent.trim())); } });
    form.addEventListener('submit', function (e) {
      e.preventDefault(); if (busy) return; busy = true; start();
      var at = performance.now(), name = pay.textContent.trim(); steps.push(T.clicked(name)); if (steps.length > 6) steps = steps.slice(-6);
      setTimeout(function () {
        var ms = Math.round(performance.now() - at); clearInterval(tick);
        page.classList.add('broke'); oops.textContent = T.oops; pay.disabled = true;
        setTimeout(function () { page.classList.add('traced'); show(name, ms); }, still ? 0 : 1050);
      }, 30);
    });
    function show(name, ms) {
      B.querySelector('.ti').textContent = T.title(name); B.querySelector('.d').textContent = steps[steps.length - 1]; B.querySelector('.ms').textContent = ms + ' ms';
      var ol = B.querySelector('ol'); ol.textContent = ''; steps.forEach(function (s, k) { var li = d.createElement('li'), x = d.createElement('span'); x.textContent = s; x.dir = 'auto'; li.appendChild(x); if (k === steps.length - 1) li.className = 'hit'; ol.appendChild(li); });
      wait.hidden = true; body.hidden = false; body.classList.add('on');
      if (rep.getBoundingClientRect().top > innerHeight - 160) rep.scrollIntoView({ behavior: still ? 'auto' : 'smooth', block: 'center' });
      rep.focus({ preventScroll: true });
    }
    B.querySelector('.copy').addEventListener('click', function (e) {
      var b = e.currentTarget, md = '# ' + B.querySelector('.ti').textContent + '\n\n- ' + T.did + ': ' + steps[steps.length - 1] + '\n- ' + T.then + ': POST /api/orders › 500 (' + B.querySelector('.ms').textContent + ')\n\n## ' + T.steps + '\n\n' + steps.map(function (s, i) { return (i + 1) + '. ' + s; }).join('\n') + '\n\n_' + T.demo + '_\n';
      function ok() { b.textContent = T.copied; b.classList.add('did'); setTimeout(function () { b.textContent = T.copy; b.classList.remove('did'); }, 1800); }
      if (navigator.clipboard) navigator.clipboard.writeText(md.replace(/[\u2068\u2069]/g, '')).then(ok, function () {});
    });
    B.querySelector('.again').addEventListener('click', function () {
      page.classList.remove('broke', 'traced'); oops.textContent = ''; pay.disabled = false; steps = []; t0 = 0; busy = false; clock.textContent = '00:00'; body.hidden = true; body.classList.remove('on'); wait.hidden = false; form.reset(); form.querySelectorAll('input').forEach(function (i) { was[i.name] = i.value; }); form.querySelector('input').focus();
    });
  });
})();
