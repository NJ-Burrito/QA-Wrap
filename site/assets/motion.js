/* QA-Wrap site motion: as the three "how it works" steps scroll in, the thread between them draws.
   site.js loads this after the page has loaded and only when the reader has not asked for reduced motion (html.motion).
   GSAP 3 and ScrollTrigger are served from assets/vendor, so the page makes no third-party request. */
(function () {
  'use strict';
  var gsap = window.gsap;
  if (!gsap || !document.documentElement.classList.contains('motion')) return;

  var ST = window.ScrollTrigger;
  if (!ST) return;
  gsap.registerPlugin(ST);
  document.querySelectorAll('.steps').forEach(function (ol) {
    var items = Array.prototype.filter.call(ol.children, function (li) { return li.tagName === 'LI'; });
    if (!items.length) return;
    gsap.set(items, { '--trace': 0 });
    var tl = gsap.timeline({ scrollTrigger: { trigger: ol, start: 'top 78%', once: true } });
    items.forEach(function (li, i) {
      var ico = li.querySelector('.step-ico');
      if (ico) tl.fromTo(ico, { scale: 0.82 }, { scale: 1, duration: 0.5, ease: 'back.out(2)', clearProps: 'transform' }, i * 0.45);
      tl.to(li, { '--trace': 1, duration: 0.55, ease: 'power2.inOut' }, i * 0.45 + 0.2);
    });
  });
  // The language toggle swaps which block is visible; re-measure so the other block's trigger is right.
  var lt = document.getElementById('lang-toggle');
  if (lt) lt.addEventListener('click', function () { window.requestAnimationFrame(function () { ST.refresh(); }); });
})();
