import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const canvas = document.getElementById('hero-3d-canvas');
const shell = document.querySelector('[data-hero-3d]');
const resetButton = document.getElementById('hero-model-reset');
const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

if (canvas && shell && !reduced) {
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); }
  catch { shell.classList.add('no-webgl'); }

  if (renderer) {
    shell.classList.add('webgl-ready');
    renderer.setPixelRatio(Math.min(devicePixelRatio, 1.8));
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.08;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(30, 1, .1, 100);
    camera.position.set(5.4, -6.6, 4.5);
    camera.lookAt(0, 0, 1.05);
    const controls = new OrbitControls(camera, canvas);
    controls.enableDamping = true;
    controls.dampingFactor = .075;
    controls.target.set(0, 0, 1.05);
    controls.minDistance = 0;
    controls.maxDistance = Infinity;
    controls.minPolarAngle = 0;
    controls.maxPolarAngle = Math.PI;
    controls.enablePan = false;
    controls.saveState();
    resetButton?.addEventListener('click', () => controls.reset());

    scene.add(new THREE.HemisphereLight(0xf4f2ec, 0x06070b, 2.3));
    const key = new THREE.DirectionalLight(0xffffff, 4.2);
    key.position.set(-4, -5, 8);
    key.castShadow = true;
    key.shadow.mapSize.set(1024, 1024);
    key.shadow.camera.left = -6;
    key.shadow.camera.right = 6;
    key.shadow.camera.top = 6;
    key.shadow.camera.bottom = -6;
    scene.add(key);
    const rim = new THREE.PointLight(0x2589ff, 3.2, 9, 2);
    rim.position.set(3, 1, 4);
    scene.add(rim);

    const black = new THREE.MeshStandardMaterial({ color: 0x111317, roughness: .32, metalness: .72 });
    const blackSoft = new THREE.MeshStandardMaterial({ color: 0x25282d, roughness: .45, metalness: .55 });
    const paper = new THREE.MeshStandardMaterial({ color: 0xe8e5de, roughness: .48, metalness: .02 });
    const blue = new THREE.MeshStandardMaterial({ color: 0x2589ff, emissive: 0x08265b, emissiveIntensity: .35, roughness: .24, metalness: .2 });

    const sculpture = new THREE.Group();
    sculpture.rotation.set(.02, -.18, -.02);
    scene.add(sculpture);

    const shadowFloor = new THREE.Mesh(
      new THREE.PlaneGeometry(14, 14),
      new THREE.ShadowMaterial({ color: 0x000000, opacity: .18 }),
    );
    shadowFloor.position.z = -.68;
    shadowFloor.receiveShadow = true;
    sculpture.add(shadowFloor);

    // Rounded rectangular path: a closed architectural loop with a controlled rise.
    const route = [];
    const count = 40;
    const width = 2.35;
    const depth = 1.8;
    const radius = .42;
    const corners = [
      { x: -width, y: -depth + radius, a0: Math.PI, a1: Math.PI * 1.5 },
      { x: width - radius, y: -depth + radius, a0: Math.PI * 1.5, a1: Math.PI * 2 },
      { x: width - radius, y: depth - radius, a0: 0, a1: Math.PI * .5 },
      { x: -width + radius, y: depth - radius, a0: Math.PI * .5, a1: Math.PI },
    ];
    const perimeter = 2 * (width * 2 + depth * 2 - radius * 4) + Math.PI * radius * 2;
    for (let i = 0; i < count; i++) {
      const t = i / count;
      const distance = t * perimeter;
      let p;
      let tangent;
      const straightX = width * 2 - radius * 2;
      const straightY = depth * 2 - radius * 2;
      const arc = Math.PI * radius / 2;
      const sections = [straightX, arc, straightY, arc, straightX, arc, straightY, arc];
      let d = distance;
      let section = 0;
      while (d > sections[section] && section < 7) { d -= sections[section]; section++; }
      const q = d / sections[section];
      if (section === 0) { p = new THREE.Vector2(-width + radius + q * straightX, -depth); tangent = new THREE.Vector2(1, 0); }
      if (section === 1) { const a = Math.PI * 1.5 + q * arc / radius; p = new THREE.Vector2(width - radius + Math.cos(a) * radius, -depth + radius + Math.sin(a) * radius); tangent = new THREE.Vector2(-Math.sin(a), Math.cos(a)); }
      if (section === 2) { p = new THREE.Vector2(width, -depth + radius + q * straightY); tangent = new THREE.Vector2(0, 1); }
      if (section === 3) { const a = q * arc / radius; p = new THREE.Vector2(width - radius + Math.cos(a) * radius, depth - radius + Math.sin(a) * radius); tangent = new THREE.Vector2(-Math.sin(a), Math.cos(a)); }
      if (section === 4) { p = new THREE.Vector2(width - radius - q * straightX, depth); tangent = new THREE.Vector2(-1, 0); }
      if (section === 5) { const a = Math.PI * .5 + q * arc / radius; p = new THREE.Vector2(-width + radius + Math.cos(a) * radius, depth - radius + Math.sin(a) * radius); tangent = new THREE.Vector2(-Math.sin(a), Math.cos(a)); }
      if (section === 6) { p = new THREE.Vector2(-width, depth - radius - q * straightY); tangent = new THREE.Vector2(0, -1); }
      if (section === 7) { const a = Math.PI + q * arc / radius; p = new THREE.Vector2(-width + radius + Math.cos(a) * radius, -depth + radius + Math.sin(a) * radius); tangent = new THREE.Vector2(-Math.sin(a), Math.cos(a)); }
      route.push({ p, tangent, z: -.35 + t * 2.85 });
    }

    const stairs = new THREE.Group();
    const stepGeo = new THREE.BoxGeometry(.72, .42, .16);
    route.forEach((point, i) => {
      const step = new THREE.Mesh(stepGeo, paper);
      step.position.set(point.p.x, point.p.y, point.z);
      step.rotation.z = Math.atan2(point.tangent.y, point.tangent.x) - Math.PI / 2;
      step.castShadow = step.receiveShadow = true;
      stairs.add(step);
      const edge = new THREE.Mesh(new THREE.BoxGeometry(.68, .025, .026), blackSoft);
      edge.position.set(point.p.x, point.p.y, point.z + .085);
      edge.rotation.z = step.rotation.z;
      stairs.add(edge);
    });
    sculpture.add(stairs);

    const curve = new THREE.CatmullRomCurve3(route.map(r => new THREE.Vector3(r.p.x, r.p.y, r.z)), false, 'centripetal');
    const kosour = new THREE.Mesh(new THREE.TubeGeometry(curve, 220, .13, 12, false), black);
    kosour.position.z = -.18;
    sculpture.add(kosour);

    // Architectural railings: continuous handrail plus a post on every other step.
    const railPath = route.map(r => new THREE.Vector3(r.p.x, r.p.y, r.z + .76));
    const handrail = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(railPath, false, 'centripetal'), 240, .035, 8, false), blackSoft);
    sculpture.add(handrail);
    route.forEach((r, i) => {
      if (i % 2) return;
      const post = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, .72, 8), blackSoft);
      post.position.set(r.p.x, r.p.y, r.z + .4);
      sculpture.add(post);
    });

    // Bag, bills and coin emitter. The actor follows real step centers.
    const actor = new THREE.Group();
    const bag = new THREE.Mesh(new THREE.SphereGeometry(.22, 24, 18), blackSoft);
    bag.scale.set(.92, .72, 1.15);
    actor.add(bag);
    const mouth = new THREE.Mesh(new THREE.TorusGeometry(.13, .022, 8, 20), blue);
    mouth.rotation.x = Math.PI / 2;
    mouth.position.z = .18;
    actor.add(mouth);
    [-1, 1].forEach(side => {
      const bill = new THREE.Mesh(new THREE.BoxGeometry(.18, .055, .1), paper);
      bill.position.set(side * .1, 0, .18);
      bill.rotation.y = side * .22;
      actor.add(bill);
    });
    sculpture.add(actor);

    const coinGeometry = new THREE.CylinderGeometry(.055, .055, .018, 16);
    const coinMaterial = new THREE.MeshStandardMaterial({ color: 0xe8e5de, roughness: .26, metalness: .82 });
    const coins = Array.from({ length: 24 }, () => {
      const coin = new THREE.Mesh(coinGeometry, coinMaterial);
      coin.visible = false;
      coin.castShadow = true;
      sculpture.add(coin);
      return { mesh: coin, life: 0, position: new THREE.Vector3(), velocity: new THREE.Vector3() };
    });
    const particleGeometry = new THREE.BufferGeometry();
    const particlePositions = new Float32Array(180 * 3);
    const particleColors = new Float32Array(180 * 3);
    const particleLife = new Float32Array(180);
    particleGeometry.setAttribute('position', new THREE.BufferAttribute(particlePositions, 3));
    particleGeometry.setAttribute('color', new THREE.BufferAttribute(particleColors, 3));
    const particleMaterial = new THREE.PointsMaterial({ size: .045, vertexColors: true, transparent: true, opacity: .68, sizeAttenuation: true, depthWrite: false });
    const particles = new THREE.Points(particleGeometry, particleMaterial);
    sculpture.add(particles);
    for (let i = 0; i < 180; i++) {
      particleLife[i] = -1;
      particlePositions[i * 3] = 999;
      particlePositions[i * 3 + 1] = 999;
      particlePositions[i * 3 + 2] = 999;
    }

    const rng = (() => { let seed = 81429; return () => ((seed = seed * 1664525 + 1013904223) >>> 0) / 4294967296; })();
    let progress = .02;
    let lastStep = -1;
    let particleCursor = 0;
    let coinCursor = 0;
    function emitCoins(origin, tangent) {
      for (let i = 0; i < 2; i++) {
        const coin = coins[coinCursor++ % coins.length];
        coin.life = 1.6 + rng() * .45;
        coin.position.copy(origin).add(new THREE.Vector3(0, 0, .16));
        coin.velocity.set(tangent.x * (.18 + rng() * .18), tangent.y * (.18 + rng() * .18), .48 + rng() * .22);
        coin.mesh.visible = true;
        coin.mesh.rotation.set(rng() * 2, rng() * 2, rng() * 2);
      }
      for (let i = 0; i < 9; i++) {
        const index = particleCursor++ % 180;
        const j = index * 3;
        particlePositions[j] = origin.x;
        particlePositions[j + 1] = origin.y;
        particlePositions[j + 2] = origin.z + .15;
        particleColors[j] = particleColors[j + 1] = particleColors[j + 2] = .62 + rng() * .38;
        particleLife[index] = 1;
      }
      particleGeometry.attributes.position.needsUpdate = true;
      particleGeometry.attributes.color.needsUpdate = true;
    }
    function updateCoins(delta) {
      coins.forEach(coin => {
        if (coin.life <= 0) return;
        coin.life -= delta;
        coin.velocity.z -= 1.05 * delta;
        coin.velocity.multiplyScalar(Math.pow(.26, delta));
        coin.position.addScaledVector(coin.velocity, delta);
        coin.mesh.position.copy(coin.position);
        coin.mesh.rotation.x += delta * 5.5;
        coin.mesh.rotation.z += delta * 3.4;
        coin.mesh.visible = coin.life > 0;
      });
    }
    function updateParticles(delta) {
      for (let i = 0; i < 180; i++) {
        if (particleLife[i] < 0) continue;
        particleLife[i] -= delta * 1.25;
        const j = i * 3;
        if (particleLife[i] <= 0) {
          particlePositions[j] = particlePositions[j + 1] = particlePositions[j + 2] = 999;
          continue;
        }
        const intensity = .25 + Math.min(1, particleLife[i]) * .75;
        particleColors[j] = particleColors[j + 1] = particleColors[j + 2] = intensity;
        particlePositions[j + 2] -= delta * (.32 + (i % 5) * .025);
        particlePositions[j] += Math.sin(i * 1.7 + particleLife[i] * 4) * delta * .015;
        particlePositions[j + 1] += Math.cos(i * 1.1 + particleLife[i] * 3) * delta * .012;
      }
      particleGeometry.attributes.position.needsUpdate = true;
      particleGeometry.attributes.color.needsUpdate = true;
      particleMaterial.opacity = reduced ? .4 : .7;
    }

    const clock = new THREE.Clock();
    function resize() {
      const rect = shell.getBoundingClientRect();
      renderer.setSize(Math.max(1, rect.width), Math.max(1, rect.height), false);
      camera.aspect = rect.width / Math.max(1, rect.height);
      camera.updateProjectionMatrix();
    }
    window.addEventListener('resize', resize, { passive: true });
    resize();
    renderer.setAnimationLoop(() => {
      const delta = Math.min(.04, clock.getDelta());
      progress = (progress + delta * .06) % 1;
      const exact = progress * route.length;
      const stepIndex = Math.floor(exact) % route.length;
      const local = exact - Math.floor(exact);
      const current = route[stepIndex];
      const next = route[(stepIndex + 1) % route.length];
      actor.position.set(current.p.x + (next.p.x - current.p.x) * local, current.p.y + (next.p.y - current.p.y) * local, current.z + Math.sin(local * Math.PI) ** 2 * .18 + .36);
      actor.rotation.z = Math.atan2(next.p.y - current.p.y, next.p.x - current.p.x);
      if (stepIndex !== lastStep && local < .12) { lastStep = stepIndex; emitCoins(actor.position, next.p.clone().sub(current.p).normalize()); }
      updateCoins(delta);
      updateParticles(delta);
      controls.update(delta);
      renderer.render(scene, camera);
    });
  }
}
