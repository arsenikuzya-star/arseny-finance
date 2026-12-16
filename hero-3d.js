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
    const camera = new THREE.PerspectiveCamera(44, 1, .1, 40);
    camera.position.set(.55, 1.6, 6.9);
    camera.lookAt(0, .1, 0);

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
      uFlow: { value: 1 },
    };

    const vertexShader = `
      uniform float uTime;
      uniform float uSize;
      uniform float uFlow;
      attribute float aSeed;
      attribute vec4 aParams;
      attribute float aAccent;
      varying float vAlpha;
      varying float vTone;
      varying float vAccent;
      varying float vCandle;
      varying float vBlue;
      varying float vSpark;
      varying float vDepth;

      float noise(float x) {
        float i = floor(x);
        float f = fract(x);
        f = f * f * (3.0 - 2.0 * f);
        return mix(fract(sin(i * 127.1) * 43758.5453), fract(sin((i + 1.0) * 127.1) * 43758.5453), f);
      }

      // Closing price of the chart at tape position u in [0,1]. Integer
      // harmonics only -> periodic, so the endless tape loops seamlessly.
      // Every candle opens exactly where the previous one closed.
      float priceAt(float u) {
        float t = 6.28318530718 * u;
        float p = 0.42 * sin(t * 1.0 + 0.9)
          + 0.32 * sin(t * 2.0 + 1.7)
          + 0.26 * sin(t * 3.0 + 3.8)
          + 0.20 * sin(t * 5.0 + 0.4)
          + 0.15 * sin(t * 8.0 + 2.6)
          + 0.11 * sin(t * 13.0 + 5.0)
          + 0.08 * sin(t * 21.0 + 1.2)
          + 0.05 * sin(t * 34.0 + 3.3);
        return 2.428 * p + 0.476;
      }

      void main() {
        float loop = 18.0;
        // The strip is an endless horizontal tape: x in [0,1] maps to the
        // visible window, and the whole sequence glides through it seamlessly.
        float flow = uFlow;
        float xRaw = fract(aParams.x + flow * uTime / loop);
        float p = aParams.y;
        vec3 pos;
        float candleIsWick = 0.0;

        // Discrete candlestick pitch across the tape.
        float cellsPerRow = 72.0;
        float cellF = xRaw * cellsPerRow;
        float cell = floor(cellF);
        float frac = fract(cellF);
        float open = priceAt(cell / cellsPerRow);
        float close = priceAt((cell + 1.0) / cellsPerRow);
        float lo = min(open, close);
        float hi = max(open, close);
        float bullish = step(open, close);

        // Body (thick) vs wick (thin shadow above/below the body).
        float bodyShare = .74;
        float isBody = step(aSeed, bodyShare);
        float isWick = 1.0 - isBody;
        candleIsWick = isWick;
        float wickUp = .06 + .22 * noise(cell * 3.1 + .4);
        float wickDown = .06 + .20 * noise(cell * 3.7 + .9);
        float yHi = hi + wickUp;
        float yLo = lo - wickDown;

        // Local x: body spans 80% of the candle pitch (thick body with a
        // clear gap to the next candle); the wick is a thin centre line.
        float bodyHalf = .40;
        float wickHalf = .09;
        float r2 = fract(sin(aSeed * 17.3) * 43758.5453);
        float xOff = mix((r2 - .5) * 2.0 * wickHalf, (frac - .5) * 2.0 * bodyHalf, isBody);

        // Vertical: the body covers open..close (minimum thickness so flat
        // candles stay readable); the wick covers hi..yHi / lo..yLo.
        float mid = (open + close) * .5;
        float halfH = max(abs(close - open) * .5, .022);
        float yBody = mid + (p * 2.0 - 1.0) * halfH;
        float side = fract(sin(aSeed * 9.7 + .3) * 43758.5453);
        float yWick = mix(mix(lo, yLo, p), mix(hi, yHi, p), step(.5, side));
        float yPos = mix(yWick, yBody, isBody);

        float pitch = 14.0 / cellsPerRow;
        pos.x = ((cell + .5) / cellsPerRow - .5) * 14.0 + xOff * pitch;
        pos.y = yPos;
        pos.z = (aSeed - .5) * 1.0 + .12 * sin(xRaw * 12.5663706 + 1.0);

        // Fresh candles (right edge) are bright and fade toward the left edge.
        float fresh = smoothstep(-3.0, 3.0, pos.x) * (1.0 - smoothstep(3.0, 4.4, pos.x));
        // Monochrome: rising candles are bright white, falling ones mid-grey;
        // wicks stay thin and a touch dimmer than the body.
        float bodyA = .56;
        float wickA = .50;
        float alpha = mix(wickA, bodyA, isBody);
        float tone = mix(.42, 1.0, bullish) * mix(.82, 1.0, isBody);
        vAlpha = min(.85, alpha * (.45 + .55 * fresh));
        vTone = tone;
        vAccent = aAccent;
        vBlue = vAccent * .6;
        vSpark = 0.0;

        // Seamless: fade out before the left edge, in after the right edge.
        float edge = smoothstep(0.0, .04, xRaw) * (1.0 - smoothstep(.96, 1.0, xRaw));
        vAlpha *= edge;
        vDepth = xRaw;
        vAccent = mix(aAccent, 1.0, vSpark);
        vBlue = mix(aAccent * .6, .25, vSpark);

        vec4 mvPosition = modelViewMatrix * vec4(pos, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        gl_PointSize = uSize * (6.0 / -mvPosition.z) * mix(2.2, 1.25, candleIsWick);
      }
    `;

    const fragmentShader = `
      varying float vAlpha;
      varying float vTone;
      varying float vAccent;
      varying float vCandle;
      varying float vBlue;
      varying float vSpark;
      varying float vDepth;
      void main() {
        vec2 p = gl_PointCoord - .5;
        float d = length(p);
        if (d > .5) discard;
        float core = exp(-d * d * 14.0);
        float halo = exp(-d * d * 4.0) * .22;
        vec3 monochrome = vec3(vTone);
        vec3 electric = vec3(.24, .64, 1.0);
        vec3 color = mix(monochrome, electric, vBlue);
        // Right-side light wash like the reference: a soft bright band near
        // the right edge, plus depth-of-field softness toward both sides.
        float wash = smoothstep(.55, .98, vDepth) * .42;
        float dof = smoothstep(.0, .12, vDepth) * (1.0 - smoothstep(.86, 1.0, vDepth));
        gl_FragColor = vec4(color * (1.0 + wash), vAlpha * (core + halo) * mix(.5, 1.0, dof));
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

    // Thin monochrome grid behind the tape (like the reference): large
    // rectangular cells with horizontal and vertical hairlines.
    const gridGeo = new THREE.BufferGeometry();
    const gridPts = [];
    const gridZ = -1.4;
    for (const y of [-1.65, -0.47, 0.71, 1.89]) {
      gridPts.push(-7.5, y, gridZ, 7.5, y, gridZ);
    }
    for (const x of [-3.6, 0, 3.6]) {
      gridPts.push(x, -2.75, gridZ, x, 2.75, gridZ);
    }
    gridGeo.setAttribute('position', new THREE.Float32BufferAttribute(gridPts, 3));
    const gridMat = new THREE.LineBasicMaterial({
      color: 0x343a42,
      transparent: true,
      opacity: .5,
    });
    const grid = new THREE.LineSegments(gridGeo, gridMat);
    scene.add(grid);

    // The tape flows continuously left-to-right. A horizontal swipe changes the
    // flow speed and direction: swipe right and the tape keeps flowing right;
    // swipe left and it flows left — forever. Vertical swipe only tilts the
    // camera a little for a subtle 3D feel.
    const target = { x: 0 };
    const current = { x: 0 };
    let dragging = false;
    let lastX = 0;
    let lastY = 0;
    let flowVel = 1; // signed tape speed: >0 flows right, <0 flows left
    const minFlow = .6; // calm cruise speed so it never stops
    const maxTilt = .18;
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
      // Horizontal swipe adjusts the tape flow speed and direction.
      flowVel += dx * .008;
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
      if (event.key === 'ArrowLeft') flowVel -= .8;
      if (event.key === 'ArrowRight') flowVel += .8;
      if (event.key === 'ArrowUp') target.x = Math.min(maxTilt, target.x + .03);
      if (event.key === 'ArrowDown') target.x = Math.max(-maxTilt, target.x - .03);
    });
    reset?.addEventListener('click', () => { flowVel = 1; target.x = 0; });

    function resize() {
      const rect = shell.getBoundingClientRect();
      renderer.setSize(Math.max(1, rect.width), Math.max(1, rect.height), false);
      camera.aspect = rect.width / Math.max(1, rect.height);
      camera.fov = rect.width < 440 ? 56 : 44;
      camera.updateProjectionMatrix();
    }
    addEventListener('resize', resize, { passive: true });
    resize();

    let elapsed = 0;
    let previous = performance.now();
    const frozenTime = new URLSearchParams(location.search).get('t');
    function renderAt(time) {
      uniforms.uTime.value = reduced ? 5 : time;
      uniforms.uFlow.value = flowVel;
      points.rotation.x = current.x;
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
        // After a swipe the tape eases smoothly: fast flow decays toward the
        // calm cruise speed (same direction) over ~3s, no jerks, never stops.
        if (!dragging) {
          const targetFlow = Math.sign(flowVel) * minFlow;
          const ease = Math.min(1, dt * .34);
          flowVel += (targetFlow - flowVel) * ease;
          target.x *= Math.pow(.06, dt);
        }
        current.x += (target.x - current.x) * Math.min(1, dt * 4);
        renderAt(elapsed);
      });
    }
    shell.classList.add('webgl-ready', 'asset-ready');
    shell.dataset.effect = 'particle-chart';
    window.__heroReady = true;
  }
}
