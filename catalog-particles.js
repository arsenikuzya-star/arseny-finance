// Catalog background: a few glowing particles drifting chaotically behind
// the article cards. Lightweight 2D canvas, pauses when off-screen, draws a
// static frame when the user prefers reduced motion.
(() => {
  const canvas = document.getElementById('catalog-particles');
  const section = document.getElementById('materials');
  if (!canvas || !section || !canvas.getContext) return;
  const ctx = canvas.getContext('2d');
  if (!ctx) return;

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const pointer = { x: -9999, y: -9999 };
  let width = 0, height = 0, dpr = 1;
  let particles = [];
  let raf = 0, last = 0, visible = true, running = false;

  function makeSprite(r, g, b) {
    const c = document.createElement('canvas');
    c.width = c.height = 64;
    const x = c.getContext('2d');
    const grad = x.createRadialGradient(32, 32, 0, 32, 32, 32);
    grad.addColorStop(0, `rgba(${r},${g},${b},1)`);
    grad.addColorStop(.25, `rgba(${r},${g},${b},.55)`);
    grad.addColorStop(.6, `rgba(${r},${g},${b},.12)`);
    grad.addColorStop(1, `rgba(${r},${g},${b},0)`);
    x.fillStyle = grad;
    x.fillRect(0, 0, 64, 64);
    return c;
  }
  const sprites = [makeSprite(244, 242, 236), makeSprite(37, 137, 255)];

  function makeParticle() {
    return {
      x: Math.random() * width,
      y: Math.random() * height,
      speed: 5 + Math.random() * 14,
      angle: Math.random() * Math.PI * 2,
      turn: (Math.random() - .5) * 1.5,
      wobble: .4 + Math.random() * 1.2,
      freq: .2 + Math.random() * .5,
      phase: Math.random() * Math.PI * 2,
      size: 1.6 + Math.random() * 3.2,
      alpha: .25 + Math.random() * .55,
      twinkle: .5 + Math.random() * 1.4,
      accent: Math.random() < .2,
      depth: .5 + Math.random() * .7,
    };
  }

  function resize() {
    const rect = canvas.getBoundingClientRect();
    if (rect.width < 2 || rect.height < 2) return;
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    width = rect.width;
    height = rect.height;
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const count = Math.round(Math.min(44, Math.max(14, (width * height) / 30000)));
    if (particles.length !== count) {
      particles = Array.from({ length: count }, makeParticle);
      particles.forEach((p) => { p.x = Math.random() * width; p.y = Math.random() * height; });
    }
    if (reduced.matches) draw(0);
  }

  function step(dt, t) {
    for (const p of particles) {
      p.angle += (p.turn + Math.sin(t * p.freq + p.phase) * p.wobble) * dt;
      const px = p.x, py = p.y;
      p.x += Math.cos(p.angle) * p.speed * p.depth * dt;
      p.y += Math.sin(p.angle) * p.speed * p.depth * dt;
      // gentle push away from the cursor
      const dx = p.x - pointer.x, dy = p.y - pointer.y;
      const d2 = dx * dx + dy * dy;
      if (d2 < 150 * 150 && d2 > .01) {
        const d = Math.sqrt(d2);
        const push = (1 - d / 150) * 90 * dt;
        p.x += (dx / d) * push;
        p.y += (dy / d) * push;
      }
      const m = 30;
      if (p.x < -m) p.x = width + m; else if (p.x > width + m) p.x = -m;
      if (p.y < -m) p.y = height + m; else if (p.y > height + m) p.y = -m;
      void px; void py;
    }
  }

  function draw(t) {
    ctx.clearRect(0, 0, width, height);
    // faint links between close particles
    ctx.lineWidth = .7;
    for (let i = 0; i < particles.length; i++) {
      const a = particles[i];
      for (let j = i + 1; j < particles.length; j++) {
        const b = particles[j];
        const dx = a.x - b.x, dy = a.y - b.y;
        const d2 = dx * dx + dy * dy;
        if (d2 > 130 * 130) continue;
        const d = Math.sqrt(d2);
        const alpha = (1 - d / 130) * .14;
        ctx.strokeStyle = `rgba(244,242,236,${alpha.toFixed(3)})`;
        ctx.beginPath();
        ctx.moveTo(a.x, a.y);
        ctx.lineTo(b.x, b.y);
        ctx.stroke();
      }
    }
    for (const p of particles) {
      const tw = .65 + .35 * Math.sin(t * p.twinkle + p.phase);
      const s = p.size * (1 + .12 * Math.sin(t * .7 + p.phase));
      ctx.globalAlpha = Math.max(0, Math.min(1, p.alpha * tw));
      ctx.drawImage(p.accent ? sprites[1] : sprites[0], p.x - s * 2, p.y - s * 2, s * 4, s * 4);
    }
    ctx.globalAlpha = 1;
  }

  function frame(now) {
    if (!running) return;
    const dt = Math.min(.05, (now - last) / 1000) || 0;
    last = now;
    const t = now / 1000;
    step(dt, t);
    draw(t);
    raf = requestAnimationFrame(frame);
  }

  function start() {
    if (running || reduced.matches || !visible || document.hidden) return;
    running = true;
    last = performance.now();
    raf = requestAnimationFrame(frame);
  }
  function stop() {
    running = false;
    cancelAnimationFrame(raf);
  }

  if ('IntersectionObserver' in window) {
    new IntersectionObserver((entries) => {
      visible = entries[0].isIntersecting;
      if (visible) start(); else stop();
    }, { threshold: 0 }).observe(section);
  }
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); else start(); });
  section.addEventListener('pointermove', (e) => {
    const r = canvas.getBoundingClientRect();
    pointer.x = e.clientX - r.left;
    pointer.y = e.clientY - r.top;
  }, { passive: true });
  section.addEventListener('pointerleave', () => { pointer.x = pointer.y = -9999; });

  let resizeTimer = 0;
  const scheduleResize = () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => { resize(); if (reduced.matches) draw(0); }, 120);
  };
  window.addEventListener('resize', scheduleResize, { passive: true });
  if ('ResizeObserver' in window) new ResizeObserver(scheduleResize).observe(section);
  reduced.addEventListener?.('change', () => {
    if (reduced.matches) { stop(); draw(0); } else start();
  });

  resize();
  if (reduced.matches) draw(0);
  start();
})();
