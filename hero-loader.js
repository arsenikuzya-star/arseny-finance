(function () {
  var shell = document.querySelector('[data-hero-3d]');
  if (!shell) return;
  var reduce = false;
  try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
  var conn = navigator.connection || navigator.mozConnection || navigator.webkitConnection || {};
  var small = false;
  try { small = window.matchMedia('(max-width: 760px)').matches; } catch (e) {}
  // На мобильных, при экономии трафика и при отключённой анимации оставляем статичный график.
  if (reduce || conn.saveData || small) {
    shell.dataset.mode = 'static';
    return;
  }
  var loaded = false;
  function start() {
    if (loaded) return;
    loaded = true;
    import('./hero-3d.js?v=particle-chart-2').catch(function () {});
  }
  function idle() {
    if ('requestIdleCallback' in window) window.requestIdleCallback(start, { timeout: 1800 });
    else setTimeout(start, 400);
  }
  if (document.readyState === 'complete') setTimeout(idle, 150);
  else window.addEventListener('load', function () { setTimeout(idle, 150); }, { once: true });
})();
