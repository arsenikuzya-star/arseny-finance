import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.module.js';

const canvas = document.getElementById('hero-3d-canvas');
const shell = document.querySelector('[data-hero-3d]');
const resetButton = document.getElementById('hero-model-reset');
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

if (canvas && shell && reduceMotion) shell.classList.add('no-webgl');

if (canvas && shell && !reduceMotion) {
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (error) {
    shell.classList.add('no-webgl');
  }

  if (renderer) {
    shell.classList.add('webgl-ready');
    canvas.addEventListener('webglcontextlost', event => {
      event.preventDefault();
      shell.classList.add('no-webgl');
      shell.classList.remove('webgl-ready');
      renderer.setAnimationLoop(null);
    }, { once: true });

    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.8));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.05;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(29, 1, .1, 100);
    camera.position.set(0, .15, 6.8);

    scene.add(new THREE.HemisphereLight(0xe8e5de, 0x080808, 2.2));
    const key = new THREE.DirectionalLight(0xffffff, 4.4);
    key.position.set(-3, 4, 5);
    scene.add(key);
    const lime = new THREE.PointLight(0xc9ff4d, 8, 8, 2);
    lime.position.set(2.4, 1.2, 3.2);
    scene.add(lime);

    const sculpture = new THREE.Group();
    sculpture.rotation.set(-.08, -.42, .06);
    scene.add(sculpture);

    const paper = new THREE.MeshStandardMaterial({ color: 0xe8e5de, roughness: .34, metalness: .06 });
    const dark = new THREE.MeshStandardMaterial({ color: 0x111111, roughness: .46, metalness: .18 });
    const limeMaterial = new THREE.MeshStandardMaterial({ color: 0xc9ff4d, emissive: 0x4b650e, emissiveIntensity: .18, roughness: .28, metalness: .12 });
    const lineMaterial = new THREE.MeshBasicMaterial({ color: 0x5e6649, transparent: true, opacity: .8 });

    const ring = new THREE.Mesh(new THREE.TorusGeometry(1.62, .012, 8, 96), lineMaterial);
    ring.rotation.set(Math.PI / 2.25, -.2, .2);
    sculpture.add(ring);
    const ringTwo = new THREE.Mesh(new THREE.TorusGeometry(1.35, .009, 8, 96), lineMaterial);
    ringTwo.rotation.set(Math.PI / 2.1, .35, -.2);
    sculpture.add(ringTwo);

    const coin = new THREE.Group();
    coin.rotation.set(.08, -.24, -.12);
    sculpture.add(coin);
    const coinBody = new THREE.Mesh(new THREE.CylinderGeometry(.94, .94, .22, 64), paper);
    coinBody.rotation.x = Math.PI / 2;
    coin.add(coinBody);
    const coinEdge = new THREE.Mesh(new THREE.TorusGeometry(.94, .035, 8, 64), limeMaterial);
    coinEdge.rotation.x = Math.PI / 2;
    coin.add(coinEdge);

    const ruble = new THREE.Group();
    ruble.position.z = .15;
    coin.add(ruble);
    const stem = new THREE.Mesh(new THREE.BoxGeometry(.09, 1.05, .075), dark);
    ruble.add(stem);
    const top = new THREE.Mesh(new THREE.BoxGeometry(.72, .09, .075), dark);
    top.position.y = .36;
    ruble.add(top);
    const middle = new THREE.Mesh(new THREE.BoxGeometry(.62, .09, .075), dark);
    middle.position.y = .22;
    ruble.add(middle);
    const arm = new THREE.Mesh(new THREE.BoxGeometry(.46, .09, .075), dark);
    arm.rotation.z = -.68;
    arm.position.set(.18, -.05, 0);
    ruble.add(arm);

    const graph = new THREE.Group();
    graph.position.set(.04, -.12, -.28);
    graph.rotation.set(0, .28, 0);
    sculpture.add(graph);
    const values = [.32, .54, .42, .8, 1.04, 1.32];
    values.forEach((height, index) => {
      const bar = new THREE.Mesh(new THREE.BoxGeometry(.16, height, .16), index === values.length - 1 ? limeMaterial : dark);
      bar.position.set(-.68 + index * .28, height / 2 - .76, .05);
      graph.add(bar);
    });
    const points = values.map((height, index) => new THREE.Vector3(-.68 + index * .28, height - .76, .18));
    const curve = new THREE.CatmullRomCurve3(points);
    const curveGeometry = new THREE.TubeGeometry(curve, 40, .018, 6, false);
    graph.add(new THREE.Mesh(curveGeometry, limeMaterial));

    const floor = new THREE.Mesh(new THREE.CircleGeometry(2.1, 64), new THREE.MeshBasicMaterial({ color: 0x0a0a0a, transparent: true, opacity: .01 }));
    floor.rotation.x = -Math.PI / 2;
    floor.position.y = -1.05;
    sculpture.add(floor);

    let targetX = sculpture.rotation.x;
    let targetY = sculpture.rotation.y;
    let currentX = targetX;
    let currentY = targetY;
    let velocityX = 0;
    let velocityY = 0;
    let dragging = false;
    let lastX = 0;
    let lastY = 0;
    let lastTime = 0;

    function resize() {
      const rect = shell.getBoundingClientRect();
      const width = Math.max(1, rect.width);
      const height = Math.max(1, rect.height);
      renderer.setSize(width, height, false);
      camera.aspect = width / height;
      camera.updateProjectionMatrix();
    }

    function pointerDown(event) {
      dragging = true;
      shell.classList.add('is-dragging');
      canvas.setPointerCapture?.(event.pointerId);
      lastX = event.clientX;
      lastY = event.clientY;
      lastTime = performance.now();
      velocityX = 0;
      velocityY = 0;
    }

    function pointerMove(event) {
      if (!dragging) return;
      const now = performance.now();
      const dt = Math.max(8, now - lastTime);
      const dx = event.clientX - lastX;
      const dy = event.clientY - lastY;
      targetY += dx * .009;
      targetX += dy * .006;
      targetX = THREE.MathUtils.clamp(targetX, -.75, .75);
      velocityY = dx * .009 / (dt / 16);
      velocityX = dy * .006 / (dt / 16);
      lastX = event.clientX;
      lastY = event.clientY;
      lastTime = now;
    }

    function pointerUp(event) {
      if (!dragging) return;
      dragging = false;
      shell.classList.remove('is-dragging');
      canvas.releasePointerCapture?.(event.pointerId);
    }

    canvas.addEventListener('pointerdown', pointerDown);
    canvas.addEventListener('pointermove', pointerMove);
    canvas.addEventListener('pointerup', pointerUp);
    canvas.addEventListener('pointercancel', pointerUp);
    canvas.addEventListener('keydown', event => {
      if (event.key === 'ArrowLeft') targetY -= .14;
      if (event.key === 'ArrowRight') targetY += .14;
      if (event.key === 'ArrowUp') targetX -= .1;
      if (event.key === 'ArrowDown') targetX += .1;
    });
    resetButton?.addEventListener('click', () => {
      targetX = -.08;
      targetY = -.42;
    });
    window.addEventListener('resize', resize, { passive: true });
    resize();

    const clock = new THREE.Clock();
    renderer.setAnimationLoop(() => {
      const delta = Math.min(.04, clock.getDelta());
      if (!dragging) {
        targetY += velocityY * delta;
        targetX += velocityX * delta;
        velocityX *= Math.pow(.04, delta);
        velocityY *= Math.pow(.04, delta);
      }
      currentX += (targetX - currentX) * Math.min(1, delta * 8);
      currentY += (targetY - currentY) * Math.min(1, delta * 8);
      sculpture.rotation.x = currentX;
      sculpture.rotation.y = currentY;
      sculpture.rotation.z += delta * .025;
      ring.rotation.z -= delta * .12;
      ringTwo.rotation.z += delta * .08;
      renderer.render(scene, camera);
    });
  }
}
