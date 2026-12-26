/* The hero loop: plays only on screen and never for a reader who asked for less motion, who keeps the poster
   (the finished report). The words follow the film's clock. */
(function () {
  'use strict';
  if (!('IntersectionObserver' in window) || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
  document.querySelectorAll('.stage').forEach(function (stage) {
    var v = stage.querySelector('video');
    var words = stage.querySelectorAll('[data-at]');
    var raf = 0, onScreen = false, held = false;
    // The poster is the finished report: the film starts there too, so nothing flashes empty on arrival.
    v.currentTime = 7.8;
    var ar = !!stage.closest('[dir="rtl"]');
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'stage-pause';
    function label() {
      b.textContent = held ? '\u25B6' : '\u275A\u275A';
      b.setAttribute('aria-label', held ? (ar ? 'شغّل الحركة' : 'Play the animation') : (ar ? 'أوقف الحركة' : 'Pause the animation'));
    }
    function play() { if (onScreen && !held) { var p = v.play(); if (p && p.catch) p.catch(function () { /* autoplay refused: the poster and the words stay */ }); } else v.pause(); }
    b.addEventListener('click', function () { held = !held; label(); play(); });
    label(); stage.appendChild(b);
    function tick() {
      var t = v.currentTime;
      words.forEach(function (w) { w.classList.toggle('on', t >= Number(w.getAttribute('data-at')) && t < 8.4); });
      raf = v.paused ? 0 : requestAnimationFrame(tick);
    }
    v.addEventListener('playing', function () { stage.classList.add('playing'); if (!raf) tick(); });
    new IntersectionObserver(function (es) {
      onScreen = es[0].isIntersecting; play();
    }, { threshold: 0.15 }).observe(stage);
  });
})();
