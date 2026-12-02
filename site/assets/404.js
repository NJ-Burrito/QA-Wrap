/* QA-Wrap 404: fills the report with the missing address. textContent only, no network.
   Arabic when the missing path is under /ar/ (or #ar), English otherwise; the header link switches. */
(function () {
  var d = document, r = d.documentElement, loc = location, path = loc.pathname;
  var url = loc.origin + path + loc.search;
  var ua = navigator.userAgent;

  function each(sel, fn) { var n = d.querySelectorAll(sel); for (var i = 0; i < n.length; i++) fn(n[i]); }
  function pick(list) {
    for (var i = 0; i < list.length; i++) { var m = new RegExp(list[i][0] + '[/ ]?([\\d_.]*)').exec(ua); if (m) return list[i][1] + (m[1] ? ' ' + m[1].split(/[._]/)[0] : ''); }
    return '';
  }
  var env = [pick([['Edg', 'Edge'], ['Firefox', 'Firefox'], ['Chrome', 'Chrome'], ['Version', 'Safari']]),
             pick([['Windows', 'Windows'], ['Android', 'Android'], ['iPhone', 'iOS'], ['Mac OS X', 'macOS'], ['Linux', 'Linux']])]
    .filter(Boolean).join(' · ') || ua.slice(0, 60);

  each('.p', function (e) { e.textContent = path; });
  each('.url', function (e) { e.textContent = url; });
  each('.host', function (e) { e.textContent = loc.host; });
  each('.env', function (e) { e.textContent = env; });
  each('.rl', function (e) {
    e.href = 'https://github.com/NJ-Burrito/QA-Wrap/issues/new?template=bug.yml&title=' + encodeURIComponent('Broken link: ' + path) +
      '&steps=' + encodeURIComponent('1. Open ' + url) + '&expected=' + encodeURIComponent('A page') + '&actual=' + encodeURIComponent('404 page');
  });

  function render() {
    var ar = loc.hash === '#ar' || (loc.hash !== '#en' && /\/ar\//.test(path));
    var l = ar ? 'ar' : 'en';
    r.lang = l; r.dir = ar ? 'rtl' : 'ltr';
    d.getElementById('en').hidden = ar;
    d.getElementById('ar').hidden = !ar;
    each('.when', function (e) { e.textContent = new Date().toLocaleString(l === 'ar' ? 'ar-JO' : 'en-GB', { dateStyle: 'medium', timeStyle: 'short' }); });
    var sw = d.getElementById('sw');
    sw.href = ar ? '#en' : '#ar'; sw.lang = ar ? 'en' : 'ar'; sw.hreflang = sw.lang; sw.textContent = ar ? 'English' : 'العربية';
    d.getElementById('draft').textContent = ar ? 'مسودة بلاغ' : 'Report draft';
    d.title = ar ? 'الصفحة غير موجودة | QA-Wrap' : 'Page not found | QA-Wrap';
  }
  render();
  addEventListener('hashchange', render);
})();
