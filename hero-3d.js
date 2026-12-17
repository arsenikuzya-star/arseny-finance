import * as THREE from 'three';

const canvas = document.getElementById('hero-3d-canvas');
const shell = document.querySelector('[data-hero-3d]');
const reset = document.getElementById('hero-model-reset');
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
    renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' });
  } catch {
    shell.classList.add('no-webgl');
  }

  if (renderer) {
    renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.setClearColor(0x0a0a0a, 0);
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(40, 1, .1, 40);
    camera.position.set(.55, 1.6, 6.9);
    camera.lookAt(0, .1, 0);

    const rand = mulberry32(78251);
    const compact = () => shell.clientWidth < 440;
    const data = {
      pointCount: compact() ? 26000 : 40000,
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

    const variantParam = Number(new URLSearchParams(location.search).get('v'));
    const variant = variantParam >= 1 && variantParam <= 4 ? Math.round(variantParam) - 1 : 3;
    const uniforms = {
      uTime: { value: 0 },
      uSize: { value: compact() ? 2.0 : 2.2 },
      uAspect: { value: 1 },
      uFlow: { value: 1 },
      uPhase: { value: 0 },
      uVariant: { value: variant },
      uDpr: { value: renderer.getPixelRatio() },
    };

    const vertexShader = `
      uniform float uTime;
      uniform float uSize;
      uniform float uFlow;
      uniform float uPhase;
      uniform float uVariant;
      uniform float uDpr;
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
        return 2.28 * p + 0.447;
      }

      void main() {
        // The chart is an endless tape of candles. Every point is bound to its
        // own candle cell (fixed cell index, fixed local offsets); the entire
        // cell — body and wick together — glides along the time axis, so the
        // candles themselves move left/right through the fixed centre.
        // uPhase is accumulated in JS (flowVel integrated over time), so the
        // tape never jumps when the swipe changes speed or direction.
        float phase = uPhase;
        float p = aParams.y;
        vec3 pos;
        float candleIsWick = 0.0;

        // Discrete candlestick pitch across the tape.
        float cellsPerRow = 72.0;
        float cellF = aParams.x * cellsPerRow;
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

        // Local x/z offsets of the particle inside its candle. The wick is a
        // thin centre line; the body is a 3D form chosen by uVariant:
        // 0 = cylinder, 1 = elongated box, 2 = capsule, 3 = faceted prism.
        float bodyHalf = .40;
        float wickHalf = .09;
        float r2 = fract(sin(aSeed * 17.3) * 43758.5453);
        float side = fract(sin(aSeed * 9.7 + .3) * 43758.5453);
        float pitch = 14.0 / cellsPerRow;
        float bodyW = bodyHalf * 2.0 * pitch;
        float bodyR = bodyHalf * pitch;
        float boxD = bodyR * .62;

        // Vertical: the body covers open..close (minimum thickness so flat
        // candles stay readable); the wick covers hi..yHi / lo..yLo.
        float mid = (open + close) * .5;
        float halfH = max(abs(close - open) * .5, .022);
        float bodyY = mid + (p * 2.0 - 1.0) * halfH;
        float bodyX = 0.0;
        float bodyZ = 0.0;
        float bodyShade = 1.0;

        if (uVariant < .5) {
          // 1) Cylinder: points wrap the front half of a round tube; a soft
          // falloff and a highlight stripe make the volume read.
          float th = (frac - .5) * 3.14159265;
          float s = sin(th);
          float c = cos(th);
          float cap = sqrt(max(.10, 1.0 - pow(abs(p * 2.0 - 1.0), 8.0)));
          bodyX = bodyR * s * cap;
          bodyZ = bodyR * c * cap;
          float hl = pow(max(cos(th + .42), 0.0), 10.0);
          bodyShade = .26 + .76 * c + .95 * hl;
        } else if (uVariant < 1.5) {
          // 2) Elongated box: bright front face, lit top cap and a darker
          // right side face.
          float q = frac * 10.0;
          float band = min(.05, halfH * .7);
          float frontW = bodyW * .76;
          if (q < 6.0) {
            bodyX = -bodyR + (q / 6.0) * frontW;
            bodyY = mid - halfH + p * (2.0 * halfH - band);
            bodyShade = .95;
          } else if (q < 8.0) {
            float lq = (q - 6.0) / 2.0;
            bodyX = -bodyR + lq * frontW;
            bodyY = mid + halfH - band * p;
            bodyShade = 1.55;
          } else {
            bodyX = -bodyR + frontW + ((q - 8.0) / 2.0) * (bodyW - frontW);
            bodyShade = .50;
          }
        } else if (uVariant < 2.5) {
          // 3) Capsule: cylinder with rounded (ellipsoid) ends.
          float th = (frac - .5) * 3.14159265;
          float s = sin(th);
          float c = cos(th);
          float yN = abs(p * 2.0 - 1.0);
          float cap = sqrt(max(.06, 1.0 - pow(max(0.0, yN - .5) / .5, 2.0)));
          bodyX = bodyR * s * cap;
          bodyZ = bodyR * c * cap;
          float hl = pow(max(cos(th + .42), 0.0), 9.0);
          bodyShade = .26 + .74 * c + .85 * hl;
        } else {
          // 4) Faceted hexagonal prism: lit left facet, bright front facet,
          // shaded right facet and a lit top cap. Particles sit at slightly
          // different depths and twinkle/drift a little, so the volume reads
          // when the view tilts and the dots feel alive.
          float lf = (frac - .5) * 2.0;
          float capP = .90;
          if (p > capP) {
            float tc = (p - capP) / (1.0 - capP);   // 0..1 across the top cap
            bodyX = lf * bodyR;
            bodyY = mid + halfH;
            bodyZ = mix(-boxD * .5, boxD, tc);
            bodyShade = 1.45 + .25 * tc;
          } else {
            float pN = p / capP;                    // remap the main height
            bodyY = mid + (pN * 2.0 - 1.0) * halfH;
            bodyX = lf * bodyR;
            if (lf < -.42) {
              // left facet, sloped back toward the left edge (lit side)
              float t = (lf + 1.0) / .58;
              bodyZ = boxD * (.2 + .8 * t);
              bodyShade = .58 + .55 * t;
            } else if (lf < .42) {
              // front facet facing the viewer
              float t = (lf + .42) / .84;
              bodyZ = boxD;
              bodyShade = .98 + .26 * sin(t * 3.14159);
            } else {
              // right facet sloped back, in shadow
              float t = (lf - .42) / .58;
              bodyZ = boxD * (1.0 - .8 * t);
              bodyShade = .74 - .44 * t;
            }
            // Particle play: slight depth scatter + small drift + twinkle.
            bodyZ += (r2 - .5) * .07;
            bodyX += sin(uTime * 1.3 + aSeed * 41.0) * .006;
            bodyZ += cos(uTime * 1.0 + aSeed * 29.0) * .02;
            bodyShade *= .86 + .18 * sin(uTime * 1.8 + aSeed * 67.0 + cell);
          }
        }

        float wickX = (r2 - .5) * 2.0 * wickHalf * pitch;
        float wickZ = (r2 - .5) * .06;
        float yWick = mix(mix(lo, yLo, p), mix(hi, yHi, p), step(.5, side));
        float xOff = mix(wickX, bodyX, isBody);
        float yPos = mix(yWick, bodyY, isBody);
        float zOff = mix(wickZ, bodyZ, isBody);
        float uc = fract((cell + .5) / cellsPerRow + phase);
        pos.x = (uc - .5) * 14.0 + xOff;
        pos.y = yPos;
        pos.z = zOff;

        // Fresh candles (right edge) are bright and fade toward the left edge.
        float fresh = smoothstep(-3.0, 3.0, pos.x) * (1.0 - smoothstep(3.0, 4.4, pos.x));
        // Monochrome: rising candles are bright white, falling ones mid-grey;
        // wicks stay thin and a touch dimmer than the body. The variant's
        // 3D shading modulates the body tone.
        float bodyA = .56;
        float wickA = .50;
        float alpha = mix(wickA, bodyA, isBody);
        float tone = mix(.42, 1.0, bullish) * mix(.82, 1.0, isBody) * mix(1.0, bodyShade, isBody);
        vAlpha = min(.85, alpha * (.45 + .55 * fresh));
        vTone = tone;
        vAccent = aAccent;
        vBlue = vAccent * .6;
        vSpark = 0.0;

        // Seamless: fade at the tape wrap (off-screen on the hero block).
        float edge = smoothstep(0.0, .02, uc) * (1.0 - smoothstep(.98, 1.0, uc));
        vAlpha *= edge;
        vDepth = clamp(pos.x / 14.0 + 0.5, 0.0, 1.0);
        vAccent = mix(aAccent, 1.0, vSpark);
        vBlue = mix(aAccent * .6, .25, vSpark);

        vec4 mvPosition = modelViewMatrix * vec4(pos, 1.0);
        gl_Position = projectionMatrix * mvPosition;
        gl_PointSize = uSize * uDpr * (6.0 / -mvPosition.z) * mix(1.7, 1.15, candleIsWick);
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
        float core = exp(-d * d * 18.0);
        float halo = exp(-d * d * 4.0) * .16;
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
    let flowVel = -1; // signed tape speed: >0 flows right, <0 flows left (default: like a live terminal, new candles on the right, moving left)
    const minFlow = .9; // cruise speed so the chart visibly keeps moving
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
    reset?.addEventListener('click', () => { flowVel = -1; target.x = 0; });

    // Gyroscope: tilting the phone slightly tilts the chart, like looking at
    // the screen at an angle. iOS 13+ needs a permission request from a user
    // gesture, so we ask on the first touch/click; Android just fires events.
    const gyro = { x: 0, y: 0, tx: 0, ty: 0 };
    let gyroBase = null;
    let gyroBound = false;
    const onOrientation = event => {
      if (event.beta == null || event.gamma == null) return;
      if (!gyroBase) gyroBase = { beta: event.beta, gamma: event.gamma };
      gyro.tx = THREE.MathUtils.clamp((event.beta - gyroBase.beta) * .006, -.24, .24);
      gyro.ty = THREE.MathUtils.clamp((event.gamma - gyroBase.gamma) * .006, -.26, .26);
    };
    const enableGyro = () => {
      if (gyroBound) return;
      const DOE = window.DeviceOrientationEvent;
      if (!DOE) return;
      if (typeof DOE.requestPermission === 'function') {
        DOE.requestPermission().then(state => {
          if (state === 'granted') {
            gyroBound = true;
            window.addEventListener('deviceorientation', onOrientation, { passive: true });
          }
        }).catch(() => {});
      } else {
        gyroBound = true;
        window.addEventListener('deviceorientation', onOrientation, { passive: true });
      }
    };
    window.addEventListener('pointerdown', enableGyro, { passive: true });
    window.addEventListener('touchend', enableGyro, { passive: true });

    function resize() {
      const rect = shell.getBoundingClientRect();
      renderer.setSize(Math.max(1, rect.width), Math.max(1, rect.height), false);
      camera.aspect = rect.width / Math.max(1, rect.height);
      camera.fov = rect.width < 440 ? 52 : 40;
      camera.updateProjectionMatrix();
    }
    addEventListener('resize', resize, { passive: true });
    resize();

    const LOOP = 10.0; // seconds for one full tape cycle at flow = 1
    let elapsed = 0;
    let previous = performance.now();
    let flowPhase = 0;
    const frozenTime = new URLSearchParams(location.search).get('t');
    function renderAt(time) {
      uniforms.uTime.value = time;
      uniforms.uFlow.value = flowVel;
      uniforms.uPhase.value = flowPhase;
      points.rotation.x = current.x + gyro.x;
      points.rotation.y = gyro.y;
      renderer.render(scene, camera);
    }

    if (frozenTime !== null) {
      current.x = target.x;
      flowPhase = -(Number(frozenTime) || 0) / LOOP;
      renderAt(Number(frozenTime) || 0);
      shell.dataset.frozen = 'true';
    } else {
      renderer.setAnimationLoop(now => {
        const dt = Math.min(.04, (now - previous) / 1000);
        previous = now;
        elapsed += dt;
        flowPhase += flowVel * dt / LOOP;
        // After a swipe the tape eases smoothly: fast flow decays toward the
        // calm cruise speed (same direction) over ~3s, no jerks, never stops.
        if (!dragging) {
          const targetFlow = Math.sign(flowVel) * minFlow;
          const ease = Math.min(1, dt * .34);
          flowVel += (targetFlow - flowVel) * ease;
          target.x *= Math.pow(.06, dt);
        }
        current.x += (target.x - current.x) * Math.min(1, dt * 4);
        gyro.x += (gyro.tx - gyro.x) * Math.min(1, dt * 4);
        gyro.y += (gyro.ty - gyro.y) * Math.min(1, dt * 4);
        renderAt(elapsed);
      });
    }
    shell.classList.add('webgl-ready', 'asset-ready');
    shell.dataset.effect = 'particle-chart';
    window.__heroReady = true;
  }
}
