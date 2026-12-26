/* The hero loop: plays only on screen and never for a reader who asked for less motion, who keeps the poster
   (the finished report). The words follow the film's clock. */
(function () {
  'use strict';
  if (!('IntersectionObserver' in window) || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
  document.querySelectorAll('.stage').forEach(function (stage) {
    var v = stage.querySelector('video');
    var words = stage.querySelectorAll('[data-at]');
    var raf = 0;
    function tick() {
      var t = v.currentTime;
      words.forEach(function (w) { w.classList.toggle('on', t >= Number(w.getAttribute('data-at')) && t < 8.4); });
      raf = v.paused ? 0 : requestAnimationFrame(tick);
    }
    v.addEventListener('playing', function () { stage.classList.add('playing'); if (!raf) tick(); });
    new IntersectionObserver(function (es) {
      if (es[0].isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () { /* autoplay refused: the poster and the words stay */ }); }
      else v.pause();
    }, { threshold: 0.15 }).observe(stage);
  });
})();
