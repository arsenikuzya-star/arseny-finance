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
    camera.position.set(0, 2.15, 7.3);
    camera.lookAt(0, -.15, -.3);

    const rand = mulberry32(78251);
    const compact = () => shell.clientWidth < 440;
    const data = {
      pointCount: compact() ? 10500 : 16500,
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
      const kind = family < .73 ? 0 : family < .9 ? 1 : 2;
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

      float noise(float x) {
        float i = floor(x);
        float f = fract(x);
        f = f * f * (3.0 - 2.0 * f);
        return mix(fract(sin(i * 127.1) * 43758.5453), fract(sin((i + 1.0) * 127.1) * 43758.5453), f);
      }

      void main() {
        float cycle = uTime / 22.0;
        float x = fract(aParams.x - cycle);
        float kind = aParams.w;

        // All noise is periodic in x, including the loop seam at x = 0 / 1.
        float phase = x * 6.28318530718;
        float signal = .55 * sin(phase * 2.0 + .3) + .28 * sin(phase * 3.0 + 1.1) + .12 * sin(phase * 7.0);
        float p = aParams.y;
        vec3 pos;

        if (kind < .5) {
          // Two staggered filaments are the readable, organic chart silhouette.
          pos.x = (x - .5) * 7.6;
          float braid = aSeed * 6.28318530718 + phase * 4.0;
          float radius = .035 + pow(p, 2.7) * .55;
          pos.y = signal + sin(braid) * radius + .09 * sin(phase * 8.0 + aSeed * 20.0);
          pos.z = -x * 1.3 + cos(braid) * radius * .72;
          pos.z += .22 * sin(phase * 2.0);
          // A short, stretched streak follows the flow instead of random ambient noise.
          pos.x += .065 * (p - .5);
          vAlpha = .13 + .44 * pow(1.0 - p, 1.7);
          vTone = .38 + .57 * (1.0 - p);
        } else if (kind < 1.5) {
          // Particle-only OHLC candles: a wick and an actual body, not a flat bar.
          float localCandle = fract(x * 12.0);
          float cell = floor((x - cycle) * 12.0);
          float drift = noise(cell * .73) - .5;
          float open = signal + drift * .55;
          float close = signal + (noise(cell * .73 + .4) - .5) * .55;
          float bodyHeight = max(.12, abs(close - open));
          float bottom = min(open, close) - bodyHeight * .5;
          float top = max(open, close) + bodyHeight * .5;
          float isWick = step(.76, aSeed);
          float bodyY = mix(bottom, top, p);
          float wickY = mix(bottom - .17, top + .17, p);
          // Separate x and y sampling: a real candle body occupies one time cell.
          pos.x = (x - .5) * 7.6;
          pos.y = mix(bodyY, wickY, isWick);
          pos.z = -x * 1.3 + (aSeed - .5) * .14;
          if (isWick < .5) {
            float bodyX = (floor(x * 12.0) + .5) / 12.0;
            pos.x = (bodyX - .5) * 7.6 + (aSeed - .5) * .17;
            pos.z = -bodyX * 1.3 + sin(aSeed * 30.0) * .08;
          }
          vAlpha = mix(.48 + .36 * (1.0 - p), .24, isWick);
          vTone = mix(.52, .95, step(open, close));
        } else {
          // Sparse, soft peripheral ribbons like the Pinterest reference.
          float angle = aSeed * 6.28318530718 + phase * 2.0 + uTime * .055;
          pos.x = (x - .5) * 8.2 + (p - .5) * .08;
          pos.y = sin(angle) * (1.1 + p * .45) + signal * .12;
          pos.z = -x * 1.3 + cos(angle) * .8 - .15;
          vAlpha = .07 + .16 * (1.0 - p);
          vTone = .38 + .42 * (1.0 - p);
        }

        // Birth and death are hidden in a seamless stream; no jump on loop reset.
        float edge = smoothstep(0.0, .09, x) * (1.0 - smoothstep(.83, 1.0, x));
        vAlpha *= edge;
        vAccent = aAccent;
        vBlue = aAccent * .6;

        vec4 mvPosition = modelViewMatrix * vec4(pos, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        gl_PointSize = uSize * (6.0 / -mvPosition.z) * (kind < .5 ? 1.0 : .85);
      }
    `;

    const fragmentShader = `
      varying float vAlpha;
      varying float vTone;
      varying float vAccent;
      varying float vCandle;
      varying float vBlue;
      void main() {
        vec2 p = gl_PointCoord - .5;
        float d = length(p);
        if (d > .5) discard;
        float core = exp(-d * d * 14.0);
        float halo = exp(-d * d * 4.0) * .24;
        vec3 monochrome = vec3(vTone);
        vec3 electric = vec3(.145, .537, 1.0);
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

    // Keep the graphic calm; only a tiny user-controlled orbit correction.
    const target = { x: 0, y: 0 };
    const current = { x: 0, y: 0 };
    let dragging = false;
    let lastX = 0;
    let lastY = 0;
    const maxX = .12;
    const maxY = .18;
    const pointerDown = event => {
      dragging = true;
      shell.classList.add('is-dragging');
      canvas.setPointerCapture?.(event.pointerId);
      lastX = event.clientX; lastY = event.clientY;
    };
    const pointerMove = event => {
      if (!dragging) return;
      target.y = THREE.MathUtils.clamp(target.y + (event.clientX - lastX) * .0012, -maxY, maxY);
      target.x = THREE.MathUtils.clamp(target.x + (event.clientY - lastY) * .001, -maxX, maxX);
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
      if (event.key === 'ArrowLeft') target.y = Math.max(-maxY, target.y - .03);
      if (event.key === 'ArrowRight') target.y = Math.min(maxY, target.y + .03);
      if (event.key === 'ArrowUp') target.x = Math.max(-maxX, target.x - .025);
      if (event.key === 'ArrowDown') target.x = Math.min(maxX, target.x + .025);
    });
    reset?.addEventListener('click', () => { target.x = 0; target.y = 0; });

    function resize() {
      const rect = shell.getBoundingClientRect();
      renderer.setSize(Math.max(1, rect.width), Math.max(1, rect.height), false);
      camera.aspect = rect.width / Math.max(1, rect.height);
      camera.fov = rect.width < 440 ? 53 : 42;
      camera.updateProjectionMatrix();
    }
    addEventListener('resize', resize, { passive: true });
    resize();

    let elapsed = 0;
    let previous = performance.now();
    const frozenTime = new URLSearchParams(location.search).get('t');
    function renderAt(time) {
      uniforms.uTime.value = reduced ? 5 : time;
      points.rotation.x = current.x - .08;
      points.rotation.y = current.y - .24;
      renderer.render(scene, camera);
    }

    if (frozenTime !== null) {
      current.x = target.x; current.y = target.y;
      renderAt(Number(frozenTime) || 0);
      shell.dataset.frozen = 'true';
    } else {
      if (reduced) renderAt(5);
      else renderer.setAnimationLoop(now => {
        const dt = Math.min(.04, (now - previous) / 1000);
        previous = now;
        elapsed += dt;
        if (!dragging) {
          target.x *= Math.pow(.07, dt);
          target.y *= Math.pow(.07, dt);
        }
        current.x += (target.x - current.x) * Math.min(1, dt * 5);
        current.y += (target.y - current.y) * Math.min(1, dt * 5);
        renderAt(elapsed);
      });
    }
    shell.classList.add('webgl-ready', 'asset-ready');
    shell.dataset.effect = 'particle-chart';
    window.__heroReady = true;
  }
}
