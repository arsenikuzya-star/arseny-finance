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
    camera.lookAt(0, -.01, 0);

    const rand = mulberry32(78251);
    const compact = () => shell.clientWidth < 440;
    const data = {
      pointCount: compact() ? 52000 : 80000,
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

    // 144 real daily IMOEX candles (open, close, high, low), 2015-06-26..2016-01-20.
    const priceData = new Float32Array(144 * 4);
    const rawPrices = [
        [-1.2483, -1.0746, -1.0281, -1.3183], [-1.0746, -1.2066, -1.0746, -1.3343], [-1.2066, -0.9347, -0.9250, -1.3300], [-0.9344, -1.1405, -0.8596, -1.1579], [-1.1394, -1.1218, -1.0398, -1.2237], [-1.1223, -1.2520, -1.1058, -1.3384],
        [-1.3066, -1.3959, -1.3066, -1.5006], [-1.3948, -1.4947, -1.2806, -1.6036], [-1.4947, -1.7599, -1.4606, -2.0516], [-1.7588, -1.4884, -1.4848, -1.7596], [-1.4812, -1.3582, -1.3360, -1.4837], [-1.4380, -1.0951, -1.0951, -1.4527],
        [-1.0947, -1.0392, -1.0392, -1.3291], [-1.1599, -1.1194, -1.0807, -1.3280], [-1.1251, -0.9618, -0.9566, -1.1780], [-0.9628, -0.9966, -0.8591, -1.0480], [-0.9965, -1.3198, -0.9693, -1.4212], [-1.3138, -1.1960, -1.1374, -1.4331],
        [-1.2071, -1.1969, -1.1969, -1.4070], [-1.2085, -1.4670, -1.2070, -1.4832], [-1.4732, -1.7515, -1.3816, -1.7867], [-1.7530, -1.8996, -1.7010, -2.1000], [-1.8996, -1.6283, -1.5423, -1.9956], [-1.6274, -1.3813, -1.3492, -1.6863],
        [-1.3762, -1.1818, -1.1570, -1.4101], [-1.1818, -0.7344, -0.7344, -1.2724], [-0.7465, -0.8073, -0.6338, -0.9361], [-0.8133, -0.6587, -0.6294, -0.8708], [-0.6564, -0.4008, -0.3492, -0.7882], [-0.4008, -0.6414, -0.3284, -0.7127],
        [-0.6270, -0.4373, -0.3687, -0.6270], [-0.4369, -0.2768, -0.2674, -0.6603], [-0.2768, -0.3343, -0.0094, -0.3795], [-0.3339, -0.3374, -0.2551, -0.5362], [-0.3382, -0.2479, -0.1212, -0.4435], [-0.2474, -0.1320, 0.0184, -0.3142],
        [-0.1319, -0.1946, -0.0978, -0.3805], [-0.1946, -0.4262, -0.1946, -0.5012], [-0.4255, -0.6671, -0.2851, -0.7813], [-0.6657, -0.3662, -0.3367, -0.7391], [-0.3674, -0.8133, -0.3674, -0.8133], [-0.8687, -1.2175, -0.8687, -1.6391],
        [-1.2146, -0.8851, -0.6876, -1.2146], [-0.8824, -0.8460, -0.6503, -1.2271], [-0.8453, -0.3711, -0.3433, -0.8453], [-0.3709, -0.0393, 0.0164, -0.4390], [-0.0545, 0.1549, 0.1549, -0.2084], [0.1511, -0.3327, 0.1619, -0.4539],
        [-0.3328, -0.4320, -0.0696, -0.4837], [-0.4319, -0.1583, -0.0671, -0.4319], [-0.1582, -0.3303, -0.1283, -0.4200], [-0.3303, -0.2885, -0.1859, -0.3655], [-0.2796, -0.1083, 0.1474, -0.2796], [-0.0868, 0.0060, 0.1919, -0.0868],
        [0.0008, -0.0429, 0.1123, -0.1599], [-0.0432, -0.0545, 0.0817, -0.1242], [-0.0609, 0.1075, 0.2526, -0.0814], [0.1097, -0.0795, 0.1316, -0.1876], [-0.0793, 0.1360, 0.1671, -0.0798], [0.1360, 0.0998, 0.1872, 0.0062],
        [0.1130, -0.1546, 0.2433, -0.2602], [-0.1542, -0.3087, -0.0390, -0.3422], [-0.3059, -0.8002, -0.2706, -0.9121], [-0.8000, -1.1266, -0.7617, -1.1615], [-1.1266, -1.3936, -1.1118, -1.5259], [-1.3935, -1.1413, -1.0213, -1.3936],
        [-1.1413, -1.4639, -1.0817, -1.4918], [-1.4639, -1.2678, -1.1992, -1.5960], [-1.2675, -1.0951, -0.9370, -1.2675], [-1.0737, -1.3169, -1.0037, -1.4571], [-1.3155, -1.5166, -1.2642, -1.6427], [-1.5145, -0.9635, -0.9322, -1.5145],
        [-0.9632, -0.7110, -0.7110, -1.0052], [-0.7111, -0.5890, -0.5890, -0.9093], [-0.5908, -0.4528, -0.4164, -0.8540], [-0.4342, 0.0893, 0.1768, -0.4348], [0.0892, -0.1579, 0.2397, -0.3084], [-0.1579, -0.0164, -0.0164, -0.3389],
        [-0.0166, 0.0141, 0.1327, -0.2463], [0.0117, 0.1374, 0.3420, 0.0095], [0.1373, -0.0692, 0.3336, -0.0968], [-0.0680, -0.0820, 0.0069, -0.2716], [-0.0810, 0.0087, 0.0087, -0.2713], [0.0098, -0.1671, 0.0125, -0.2752],
        [-0.1672, -0.1371, -0.0440, -0.2681], [-0.1156, 0.0479, 0.1799, -0.1612], [0.0487, -0.1367, 0.1331, -0.3496], [-0.1353, 0.0540, 0.0540, -0.4118], [0.0543, 0.0640, 0.0748, -0.1887], [0.0541, -0.1856, 0.0735, -0.2061],
        [-0.1869, -0.1450, 0.0145, -0.3152], [-0.1538, 0.1906, 0.2104, -0.2875], [0.1908, 0.5766, 0.6216, 0.1694], [0.5951, 0.6137, 0.8651, 0.5545], [0.6123, 0.4485, 0.7786, 0.3350], [0.4462, 0.4081, 0.5755, 0.2822],
        [0.4082, 0.3457, 0.4520, 0.1711], [0.3468, 0.2573, 0.4725, 0.1610], [0.2397, 0.2490, 0.3979, 0.1456], [0.2473, 0.0856, 0.3066, 0.0197], [0.0849, 0.2467, 0.4112, 0.0598], [0.2631, 0.9040, 0.9823, 0.2609],
        [0.9024, 1.2262, 1.3634, 0.8745], [1.2458, 1.2362, 1.6650, 1.1560], [1.2200, 1.4513, 1.5213, 1.0523], [1.4534, 2.0243, 2.0325, 1.2452], [2.0245, 1.2203, 2.1000, 1.0634], [1.2199, 1.5457, 1.5946, 1.2041],
        [1.5518, 1.4732, 1.7793, 1.3108], [1.4735, 1.0214, 1.4735, 0.9518], [1.0013, 0.6798, 1.1859, 0.6798], [0.6798, 0.7064, 0.8772, 0.5689], [0.7136, 0.6671, 0.9877, 0.5337], [0.6666, 0.9040, 0.9754, 0.5940],
        [0.8946, 0.4604, 1.0659, 0.2717], [0.4728, 0.2653, 0.6284, 0.1804], [0.2584, -0.0447, 0.2743, -0.1265], [-0.0299, 0.1538, 0.2560, -0.0354], [0.1477, 0.1510, 0.3543, 0.0181], [0.1511, -0.0234, 0.1513, -0.1411],
        [-0.0225, -0.1842, -0.0071, -0.3201], [-0.1816, 0.2836, 0.3814, -0.1816], [0.2915, 0.4534, 0.5141, 0.2915], [0.4538, 0.8173, 0.8895, 0.4538], [0.7958, -0.0393, 0.7958, -0.0393], [-0.0354, -0.0705, 0.2096, -0.1618],
        [-0.0703, 0.0188, 0.0982, -0.0969], [-0.0464, 0.3583, 0.3583, -0.0464], [0.3584, 0.2871, 0.4920, 0.2318], [0.3018, 0.1693, 0.3321, 0.0870], [0.1693, 0.1276, 0.1967, 0.0125], [0.0864, 0.5735, 0.5735, 0.0701],
        [0.5781, 0.5455, 0.6762, 0.4071], [0.5464, 0.1741, 0.5652, 0.1303], [0.1740, 0.4453, 0.4481, 0.1335], [0.4401, 0.3683, 0.5095, 0.2334], [0.3609, -0.5468, 0.3612, -0.5601], [-0.5443, -0.4392, -0.2323, -0.8571],
        [-0.4090, -0.5157, -0.1790, -0.5501], [-0.5159, -0.5713, -0.5040, -0.8758], [-0.5707, -1.5748, -0.4870, -1.7236], [-1.5814, -1.3798, -1.2530, -1.9259], [-1.3784, -1.0593, -0.6511, -1.3784], [-1.1139, -1.2695, -1.1139, -1.6679],
    ];
    for (let i = 0; i < rawPrices.length; i++) {
      priceData[i * 4] = rawPrices[i][0];
      priceData[i * 4 + 1] = rawPrices[i][1];
      priceData[i * 4 + 2] = rawPrices[i][2];
      priceData[i * 4 + 3] = rawPrices[i][3];
    }
    const priceN = 144;
    const priceTex = new THREE.DataTexture(priceData, priceN, 1, THREE.RGBAFormat, THREE.FloatType);
    priceTex.wrapS = THREE.RepeatWrapping;
    priceTex.minFilter = THREE.NearestFilter;
    priceTex.magFilter = THREE.NearestFilter;
    priceTex.generateMipmaps = false;
    priceTex.needsUpdate = true;

    const variantParam = Number(new URLSearchParams(location.search).get('v'));
    const variant = variantParam >= 1 && variantParam <= 4 ? Math.round(variantParam) - 1 : 3;
    const uniforms = {
      uTime: { value: 0 },
      uSize: { value: compact() ? 2.2 : 2.5 },
      uAspect: { value: 1 },
      uFlow: { value: 1 },
      uPhase: { value: 0 },
      uVariant: { value: variant },
      uDpr: { value: renderer.getPixelRatio() },
      uPrice: { value: priceTex },
    };

    const vertexShader = `
      uniform float uTime;
      uniform float uSize;
      uniform float uFlow;
      uniform float uPhase;
      uniform float uVariant;
      uniform float uDpr;
      uniform highp sampler2D uPrice;
      attribute float aSeed;
      attribute vec4 aParams;
      attribute float aAccent;
      varying float vAlpha;
      varying float vTone;
      varying float vDark;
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

      // OHLC of the candle at index idx on the price tape: real daily IMOEX
      // candles, 144 sessions, stored in a 144x1 float texture
      // (R = open, G = close, B = high, A = low). Sampling wraps around, so
      // the endless tape loops seamlessly.
      vec4 candleAt(float idx) {
        float u = (mod(idx, 144.0) + .5) / 144.0;
        return texture2D(uPrice, vec2(u, .5));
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

        // Discrete candlestick pitch across the tape. More candles per loop
        // (144) with the same on-screen candle pitch -> the pattern is twice
        // as long and repeats every 20 s instead of 10 s.
        float cellsPerRow = 144.0;
        float cellF = aParams.x * cellsPerRow;
        float cell = floor(cellF);
        float frac = fract(cellF);
        vec4 ohlc = candleAt(cell);
        // Stretch every candle ~1.4x around its own midpoint: the bodies and
        // wicks get taller while the overall price path stays where it was.
        float stretch = 1.4;
        float midStretch = (ohlc.r + ohlc.g) * .5;
        float open = midStretch + (ohlc.r - midStretch) * stretch;
        float close = midStretch + (ohlc.g - midStretch) * stretch;
        float lo = min(open, close);
        float hi = max(open, close);
        float bullish = step(open, close);
        // Real shadows of the session: the wick tips are the actual high/low.
        float yHi = max(hi, midStretch + (ohlc.b - midStretch) * stretch);
        float yLo = min(lo, midStretch + (ohlc.a - midStretch) * stretch);

        // Body (thick) vs wick (thin shadow above/below the body).
        float bodyShare = .74;
        float isBody = step(aSeed, bodyShare);
        float isWick = 1.0 - isBody;
        candleIsWick = isWick;

        // Local x/z offsets of the particle inside its candle. The wick is a
        // thin centre line; the body is a 3D form chosen by uVariant:
        // 0 = cylinder, 1 = elongated box, 2 = capsule, 3 = faceted prism.
        float bodyHalf = .40;
        float wickHalf = .09;
        float r2 = fract(sin(aSeed * 17.3) * 43758.5453);
        float side = fract(sin(aSeed * 9.7 + .3) * 43758.5453);
        float pitch = 14.0 / 72.0;              // constant on-screen candle pitch
        float span = pitch * cellsPerRow;       // 28 world units for 144 candles
        float bodyW = bodyHalf * 2.0 * pitch;
        float bodyR = bodyHalf * pitch;
        float boxD = bodyR * .95;               // prism depth for the volume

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
          // shaded right facet and a lit top face. Strong depth between
          // facets, a vertical light falloff, a ridge highlight and drifting
          // twinkling particles make the volume read.
          float lf = (frac - .5) * 2.0;
          float capP = .86;
          if (p > capP) {
            float tc = (p - capP) / (1.0 - capP);   // 0..1 across the top face
            bodyX = lf * bodyR;
            bodyY = mid + halfH + (.5 - tc) * .045;
            bodyZ = mix(-boxD * .55, boxD, tc);
            bodyShade = 1.42 + .32 * tc;
          } else {
            float pN = p / capP;                    // remap the main height
            float yN = pN * 2.0 - 1.0;              // -1 bottom .. 1 top
            bodyY = mid + yN * halfH;
            bodyX = lf * bodyR;
            if (lf < -.42) {
              // left facet, sloped back toward the left edge (lit side)
              float t = (lf + 1.0) / .58;
              bodyZ = boxD * (-.55 + 1.55 * t);
              bodyShade = .52 + .68 * t;
            } else if (lf < .42) {
              // front facet facing the viewer
              float t = (lf + .42) / .84;
              bodyZ = boxD * (1.0 - .18 * abs(lf));
              bodyShade = .94 + .30 * sin(t * 3.14159);
            } else {
              // right facet sloped back, in shadow
              float t = (lf - .42) / .58;
              bodyZ = boxD * (1.0 - 1.55 * t);
              bodyShade = .72 - .50 * t;
            }
            // vertical falloff: lit from above, dimmer toward the bottom
            bodyShade *= .86 + .22 * (yN * .5 + .5);
            // bright ridge where the left facet meets the front facet
            bodyShade += .38 * exp(-pow((lf + .42) / .09, 2.0)) * (.55 + .45 * yN);
            // Particle play: depth scatter, drift and twinkle.
            bodyZ += (r2 - .5) * .16;
            bodyX += sin(uTime * 1.3 + aSeed * 41.0) * .008;
            bodyY += sin(uTime * 1.1 + aSeed * 23.0) * .004;
            bodyZ += cos(uTime * 1.0 + aSeed * 29.0) * .03;
            bodyShade *= .84 + .20 * sin(uTime * 1.8 + aSeed * 67.0 + cell);
          }
        }

        float wickX = (r2 - .5) * 2.0 * wickHalf * pitch;
        float wickZ = (r2 - .5) * .06;
        float yWick = mix(mix(lo, yLo, p), mix(hi, yHi, p), step(.5, side));
        float xOff = mix(wickX, bodyX, isBody);
        float yPos = mix(yWick, bodyY, isBody);
        float zOff = mix(wickZ, bodyZ, isBody);
        float uc = fract((cell + .5) / cellsPerRow + phase);
        pos.x = (uc - .5) * span + xOff;
        pos.y = yPos;
        pos.z = zOff;

        // Fresh candles (right edge) are bright and fade toward the left edge.
        float fresh = smoothstep(-3.0, 3.0, pos.x) * (1.0 - smoothstep(3.0, 4.4, pos.x));
        // Rising candles are white with white particles. Falling candles are
        // black with black particles; on the dark hero a pure black shape
        // would vanish, so the silhouette rim of a falling candle gets a lit
        // outline (a thin white edge) while its fill stays black.
        float lfx = (frac - .5) * 2.0;
        float rim = smoothstep(.80, .96, abs(lfx));
        if (uVariant > 2.5) {
          float pN = min(p / .86, 1.0);
          rim = max(rim, max(1.0 - smoothstep(0.0, .07, pN), smoothstep(.93, 1.0, pN) * .65));
        }
        float bodyA = mix(.78, .56, bullish);
        float wickA = mix(.55, .50, bullish);
        float alpha = mix(wickA, bodyA, isBody);
        float whiteTone = mix(.82, 1.0, isBody) * mix(1.0, bodyShade, isBody);
        float bodyToneDown = mix(.03, .80, rim);
        float wickToneDown = .40;
        float downTone = mix(wickToneDown, bodyToneDown, isBody);
        float tone = mix(downTone, whiteTone, bullish);
        vAlpha = min(.9, alpha * (.45 + .55 * fresh));
        vTone = tone;
        vDark = 1.0 - bullish;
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
      varying float vDark;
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
        float halo = exp(-d * d * 4.0) * mix(.16, .05, vDark);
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

    function resize() {
      const rect = shell.getBoundingClientRect();
      renderer.setSize(Math.max(1, rect.width), Math.max(1, rect.height), false);
      camera.aspect = rect.width / Math.max(1, rect.height);
      camera.fov = rect.width < 440 ? 52 : 40;
      camera.updateProjectionMatrix();
    }
    addEventListener('resize', resize, { passive: true });
    resize();

    const LOOP = 20.0; // seconds for one full tape cycle (144 candles, same speed)
    let elapsed = 0;
    let previous = performance.now();
    let flowPhase = 0;
    const frozenTime = new URLSearchParams(location.search).get('t');
    function renderAt(time) {
      uniforms.uTime.value = time;
      uniforms.uFlow.value = flowVel;
      uniforms.uPhase.value = flowPhase;
      points.rotation.x = current.x;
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
        renderAt(elapsed);
      });
    }
    shell.classList.add('webgl-ready', 'asset-ready');
    shell.dataset.effect = 'particle-chart';
    window.__heroReady = true;
  }
}
