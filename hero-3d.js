import * as THREE from 'three';

const canvas = document.getElementById('hero-3d-canvas');
const shell = document.querySelector('[data-hero-3d]');
const reset = document.getElementById('hero-model-reset');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const TAU = Math.PI * 2;

function mulberry32(seed) {
  return () => {
    let t = seed += 0x6D2B79F5;
    t = Math.imul(t ^ t >>> 15, t | 1);
    t ^= t + Math.imul(t ^ t >>> 7, t | 61);
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

if (canvas && shell) {
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: false, powerPreference: 'high-performance' });
  } catch {
    shell.classList.add('no-webgl');
  }

  if (renderer) {
    renderer.setPixelRatio(Math.min(devicePixelRatio, 1.75));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.setClearColor(0x0a0a0a, 0);
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(42, 1, .1, 40);
    camera.position.set(0, .72, 6.6);
    camera.lookAt(0, .2, 1.0);

    const rand = mulberry32(78251);
    const compact = () => shell.clientWidth < 440;
    const data = {
      pointCount: compact() ? 13000 : 20000,
      positions: null,
      seeds: null,
      params: null,
      accents: null,
    };
    data.positions = new Float32Array(data.pointCount * 3);
    data.seeds = new Float32Array(data.pointCount);
    data.params = new Float32Array(data.pointCount * 4);
    data.accents = new Float32Array(data.pointCount);

    for (let i = 0; i < data.pointCount; i++) {
      const family = rand();
      const kind = family < .12 ? 0 : family < .92 ? 1 : 2;
      const j = i * 4;
      data.seeds[i] = rand();
      data.params[j] = rand(); // longitudinal distribution
      data.params[j + 1] = rand(); // transverse offset
      data.params[j + 2] = rand(); // stochastic seed
      data.params[j + 3] = kind;
      data.accents[i] = kind === 0 && rand() < .026 ? 1 : 0;
    }

    const geometry = new THREE.BufferGeometry();
    geometry.setAttribute('position', new THREE.BufferAttribute(data.positions, 3));
    geometry.setAttribute('aSeed', new THREE.BufferAttribute(data.seeds, 1));
    geometry.setAttribute('aParams', new THREE.BufferAttribute(data.params, 4));
    geometry.setAttribute('aAccent', new THREE.BufferAttribute(data.accents, 1));

    const uniforms = {
      uTime: { value: reduced ? 5 : 0 },
      uSize: { value: compact() ? 2.0 : 2.2 },
      uAspect: { value: 1 },
    };

    const vertexShader = `
      uniform float uTime;
      uniform float uSize;
      attribute float aSeed;
      attribute vec4 aParams;
      attribute float aAccent;
      varying float vAlpha;
      varying float vTone;
      varying float vAccent;
      varying float vCandle;
      varying float vBlue;
      varying float vSpark;

      float noise(float x) {
        float i = floor(x);
        float f = fract(x);
        f = f * f * (3.0 - 2.0 * f);
        return mix(fract(sin(i * 127.1) * 43758.5453), fract(sin((i + 1.0) * 127.1) * 43758.5453), f);
      }

      void main() {
        float loop = 18.0;
        float cycle = uTime / loop;
        float x = fract(aParams.x - cycle);
        float kind = aParams.w;

        // All noise is periodic in x, including the loop seam at x = 0 / 1.
        float phase = x * 6.28318530718;
        float signal = .55 * sin(phase * 2.0 + .3) + .28 * sin(phase * 3.0 + 1.1) + .12 * sin(phase * 7.0);
        float p = aParams.y;
        vec3 pos;
        float candleIsWick = 0.0;

        // Ring layout: the candle strip is wound onto a circle in the XZ plane.
        // x in [0,1] maps to a full revolution; the camera sees only a sector,
        // so candles enter on one edge of the window and leave on the other.
        float ang = x * 6.28318530718;
        const float RING_R = 3.4;

        if (kind < .5) {
          // The chart stream follows the ring: a thin ribbon at ring radius.
          float braid = aSeed * 6.28318530718 + phase * 4.0;
          float radius = .035 + pow(p, 2.7) * .55;
          float r0 = RING_R + (p - .5) * .12;
          pos.x = cos(ang) * r0;
          pos.y = signal + sin(braid) * radius + .09 * sin(phase * 8.0 + aSeed * 20.0);
          pos.z = sin(ang) * r0 + cos(braid) * radius * .72 + .22 * sin(phase * 2.0);
          // Ambient ribbon is hidden; only candles show.
          vAlpha = 0.0;
          vTone = .38;
        } else if (kind < 1.5) {
          // Dynamic candles on the ring: each cell breathes over time (height
          // changes); candles enter at the right edge of the visible sector
          // and dissolve at the left, looking like a live market window.
          float cellsPerRow = 64.0;
          float cell = floor(x * cellsPerRow);
          float cellPhase = fract(x * cellsPerRow);
          float char = noise(cell * 1.7);
          float breathe = .5 + .5 * sin(uTime * .7 + cell * 2.1 + char * 6.28318530718);
          float surge = .55 * sin(uTime * 1.1 + cell * .8) * smoothstep(.7, 1.0, breathe);
          float drift = noise(cell * .73) - .5;
          float open = signal + drift * (.22 + .4 * breathe);
          float close = open + (char - .5) * 1.35 * breathe + surge * .7;
          float bodyHeight = max(.14, abs(close - open) * 2.4);
          float bottom = min(open, close) - bodyHeight * .5;
          float top = max(open, close) + bodyHeight * .5;
          // Real Japanese candles: a solid body plus thin upper/lower wicks.
          // Wick lengths differ per candle: some long, some short, some none.
          float wickUp = mix(.12, .72, noise(cell * 3.1 + .4));
          float wickDown = mix(.10, .66, noise(cell * 3.7 + .9));
          float hasUp = step(.08, wickUp);
          float hasDown = step(.06, wickDown);
          float yHi = top + wickUp * hasUp;
          float yLo = bottom - wickDown * hasDown;
          // Chart motion: each candle appears near the right edge and grows
          // smoothly from its open to its full height, like on a live chart.
          float grow = smoothstep(0.0, .34, cellPhase);
          float growUp = smoothstep(0.0, .5, cellPhase);
          yHi = mix(bottom, yHi, growUp);
          yLo = mix(bottom, yLo, grow);
          // p runs along the full candle height: lower wick, body, upper wick.
          float full = max(.02, yHi - yLo);
          float yPos = yLo + p * full;
          // Zone: 0 = lower wick, 1 = body, 2 = upper wick.
          float zone = step(bottom, yPos) + step(top, yPos);
          float isWick = step(.5, zone);
          candleIsWick = isWick;
          float bodyY = yPos;
          float wickY = yPos;
          // Column centered at the ring angle; radial jitter makes the bar wide.
          float bodyX = (floor(x * cellsPerRow) + .5) / cellsPerRow;
          float a = bodyX * 6.28318530718;
          float rJ = (aSeed - .5) * .3;
          pos.x = cos(a) * (RING_R + rJ);
          pos.y = mix(bodyY, wickY, isWick);
          pos.z = sin(a) * RING_R;
          // Fresh candles (right edge of the window, larger angle) are bright;
          // they fade as the ring scrolls them toward the left edge.
          float fresh = smoothstep(-1.4, 1.9, sin(a) * RING_R);
          // Dense body with crisp edges; thin, dim wicks with clear contrast.
          float isWickF = smoothstep(.5, .5, isWick);
          // Body gets denser toward its core; wicks stay faint and thin.
          float bodyA = .98 + .02 * sin(3.14159265359 * p);
          float wickA = .28 + .22 * (1.0 - p);
          float alpha = mix(bodyA, wickA, isWick);
          float bodyT = .55 + .45 * step(open, close);
          float wickT = .3 + .25 * step(open, close);
          float tone = mix(bodyT, wickT, isWick);
          vAlpha = alpha * (.45 + .55 * fresh);
          vTone = tone;
          vAccent = aAccent;
          vBlue = vAccent * .6;
          vSpark = 0.0;
        } else {
          // Sparse, soft peripheral ribbons on a wider ring for depth.
          float angle = aSeed * 6.28318530718 + phase * 2.0 + uTime * .055;
          float rP = RING_R + .9 + (p - .5) * .2;
          pos.x = cos(ang) * rP;
          pos.y = sin(angle) * (1.1 + p * .45) + signal * .12;
          pos.z = sin(ang) * rP + cos(angle) * .8 - .15;
          vAlpha = 0.0;
          vTone = .38;
        }

        // Birth and death are hidden in a seamless stream; no jump on loop reset.
        // The visible sector: candles emerge near x=.7 (right edge), travel the
        // arc and dissolve near x=0 (left edge) — a seamless live window.
        float edge = smoothstep(0.0, .03, x) * (1.0 - smoothstep(.94, .99, x));
        vAlpha *= edge;
        // Sparks keep a subtle cool tint; everything else stays neutral.
        vAccent = mix(aAccent, 1.0, vSpark);
        vBlue = mix(aAccent * .6, .25, vSpark);

        vec4 mvPosition = modelViewMatrix * vec4(pos, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        gl_PointSize = uSize * (6.0 / -mvPosition.z) * (kind < .5 ? 0.0 : kind < 1.5 ? mix(4.0, 1.3, candleIsWick) : 0.0);
      }
    `;

    const fragmentShader = `
      varying float vAlpha;
      varying float vTone;
      varying float vAccent;
      varying float vCandle;
      varying float vBlue;
      varying float vSpark;
      void main() {
        vec2 p = gl_PointCoord - .5;
        float d = length(p);
        if (d > .5) discard;
        float core = exp(-d * d * 14.0);
        float halo = exp(-d * d * 4.0) * .22;
        vec3 monochrome = vec3(vTone);
        vec3 electric = vec3(.24, .64, 1.0);
        vec3 color = mix(monochrome, electric, vBlue);
        gl_FragColor = vec4(color, vAlpha * (core + halo));
      }
    `;

    const material = new THREE.ShaderMaterial({
      uniforms,
      vertexShader,
      fragmentShader,
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
    });
    const points = new THREE.Points(geometry, material);
    scene.add(points);

    // The ring rotates continuously. A horizontal swipe changes both the speed
    // and the direction of that rotation: swipe left and it keeps spinning
    // left; swipe right and it spins right — forever, until the next swipe.
    const target = { x: 0 };
    const current = { x: 0 };
    let dragging = false;
    let lastX = 0;
    let lastY = 0;
    let spinVel = .55; // signed rad/s: >0 spins right, <0 spins left
    const minSpin = .35; // calm cruise speed so it never stops
    const maxTilt = .14;
    const pointerDown = event => {
      dragging = true;
      shell.classList.add('is-dragging');
      canvas.setPointerCapture?.(event.pointerId);
      lastX = event.clientX; lastY = event.clientY;
    };
    const pointerMove = event => {
      if (!dragging) return;
      const dx = event.clientX - lastX;
      const dy = event.clientY - lastY;
      // Horizontal swipe adjusts rotation speed and direction.
      spinVel += dx * .008;
      // Vertical swipe only tilts the camera a little, clamped.
      target.x = THREE.MathUtils.clamp(target.x + dy * .002, -maxTilt, maxTilt);
      lastX = event.clientX; lastY = event.clientY;
    };
    const pointerUp = event => {
      dragging = false;
      shell.classList.remove('is-dragging');
      canvas.releasePointerCapture?.(event.pointerId);
    };
    canvas.addEventListener('pointerdown', pointerDown);
    canvas.addEventListener('pointermove', pointerMove);
    canvas.addEventListener('pointerup', pointerUp);
    canvas.addEventListener('pointercancel', pointerUp);
    canvas.addEventListener('keydown', event => {
      if (event.key === 'ArrowLeft') spinVel -= .6;
      if (event.key === 'ArrowRight') spinVel += .6;
      if (event.key === 'ArrowUp') target.x = Math.min(maxTilt, target.x + .03);
      if (event.key === 'ArrowDown') target.x = Math.max(-maxTilt, target.x - .03);
    });
    reset?.addEventListener('click', () => { spinVel = .55; target.x = 0; });

    function resize() {
      const rect = shell.getBoundingClientRect();
      renderer.setSize(Math.max(1, rect.width), Math.max(1, rect.height), false);
      camera.aspect = rect.width / Math.max(1, rect.height);
      camera.fov = rect.width < 440 ? 54 : 42;
      camera.updateProjectionMatrix();
    }
    addEventListener('resize', resize, { passive: true });
    resize();

    let elapsed = 0;
    let previous = performance.now();
    let spinAngle = 0;
    const frozenTime = new URLSearchParams(location.search).get('t');
    function renderAt(time) {
      uniforms.uTime.value = reduced ? 5 : time;
      points.rotation.x = current.x;
      points.rotation.y = spinAngle;
      renderer.render(scene, camera);
    }

    if (frozenTime !== null) {
      current.x = target.x;
      renderAt(Number(frozenTime) || 0);
      shell.dataset.frozen = 'true';
    } else {
      if (reduced) renderAt(5);
      else renderer.setAnimationLoop(now => {
        const dt = Math.min(.04, (now - previous) / 1000);
        previous = now;
        elapsed += dt;
        // After a swipe the ring eases smoothly: fast spin decays toward the
        // calm minimum speed (same direction) over ~3s, no jerks, never stops.
        if (!dragging) {
          const targetSpin = Math.sign(spinVel) * minSpin;
          const ease = Math.min(1, dt * .34);
          spinVel += (targetSpin - spinVel) * ease;
          target.x *= Math.pow(.06, dt);
        }
        current.x += (target.x - current.x) * Math.min(1, dt * 4);
        spinAngle += spinVel * dt;
        renderAt(elapsed);
      });
    }
    shell.classList.add('webgl-ready', 'asset-ready');
    shell.dataset.effect = 'particle-chart';
    window.__heroReady = true;
  }
}
