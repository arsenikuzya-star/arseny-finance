import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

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
    renderer.toneMappingExposure = 1.12;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(28, 1, .1, 100);
    camera.position.set(0, -7.2, .35);
    camera.lookAt(0, 0, .82);

    scene.add(new THREE.HemisphereLight(0xe8e5de, 0x080808, 2.1));
    const key = new THREE.DirectionalLight(0xffffff, 4.6);
    key.position.set(-3, 4, 5);
    scene.add(key);
    const blueLight = new THREE.PointLight(0x2589ff, 7, 8, 2);
    blueLight.position.set(2.4, 1.2, 3.2);
    scene.add(blueLight);

    const paper = new THREE.MeshStandardMaterial({ color: 0xe8e5de, roughness: .42, metalness: .02 });
    const bagMaterial = new THREE.MeshStandardMaterial({ color: 0x17191f, roughness: .68, metalness: .08 });
    const blueMaterial = new THREE.MeshStandardMaterial({ color: 0x2589ff, emissive: 0x092d6b, emissiveIntensity: .42, roughness: .2, metalness: .18 });

    const sculpture = new THREE.Group();
    sculpture.rotation.set(.08, .16, -.04);
    sculpture.scale.setScalar(1.18);
    scene.add(sculpture);

    const actor = new THREE.Group();
    const bag = new THREE.Mesh(new THREE.SphereGeometry(.24, 24, 16), bagMaterial);
    bag.scale.set(.88, .7, 1.05);
    actor.add(bag);
    const bagTop = new THREE.Mesh(new THREE.TorusGeometry(.14, .025, 8, 20), blueMaterial);
    bagTop.rotation.x = Math.PI / 2;
    bagTop.position.y = .18;
    actor.add(bagTop);
    const tie = new THREE.Mesh(new THREE.BoxGeometry(.035, .14, .035), blueMaterial);
    tie.position.y = .27;
    tie.rotation.z = .3;
    actor.add(tie);
    const billMaterial = new THREE.MeshStandardMaterial({ color: 0xe8e5de, roughness: .3, metalness: .02 });
    const billStripe = new THREE.MeshStandardMaterial({ color: 0x2589ff, emissive: 0x092d6b, emissiveIntensity: .22, roughness: .24 });
    [-1, 1].forEach(side => {
      const bill = new THREE.Group();
      const paper = new THREE.Mesh(new THREE.BoxGeometry(.16, .035, .09), billMaterial);
      paper.rotation.z = side * .18;
      bill.add(paper);
      const stripe = new THREE.Mesh(new THREE.BoxGeometry(.022, .039, .095), billStripe);
      stripe.position.x = side * .035;
      stripe.rotation.z = side * .18;
      bill.add(stripe);
      bill.position.set(side * .09, .19, .02);
      bill.rotation.z = side * .15;
      actor.add(bill);
    });
    const coinGeometry = new THREE.CylinderGeometry(.065, .065, .022, 20);
    const coinGroup = new THREE.Group();
    for (let index = 0; index < 8; index += 1) {
      const coin = new THREE.Mesh(coinGeometry, paper);
      coin.rotation.x = Math.PI / 2;
      coinGroup.add(coin);
    }
    actor.add(coinGroup);
    sculpture.add(actor);
    actor.visible = false;

    const routePoints = [
      new THREE.Vector3(-.75, -1.45, -.18), new THREE.Vector3(-.25, -1.45, -.01),
      new THREE.Vector3(.25, -1.45, .16), new THREE.Vector3(.75, -1.45, .33),
      new THREE.Vector3(1.45, -1.45, .50), new THREE.Vector3(1.45, -.75, .67),
      new THREE.Vector3(1.45, -.25, .84), new THREE.Vector3(1.45, .25, 1.01),
      new THREE.Vector3(1.45, .75, 1.18), new THREE.Vector3(1.45, 1.45, 1.35),
      new THREE.Vector3(.75, 1.45, 1.52), new THREE.Vector3(.25, 1.45, 1.69),
      new THREE.Vector3(-.25, 1.45, 1.86), new THREE.Vector3(-.75, 1.45, 2.03),
      new THREE.Vector3(-1.45, 1.45, 2.20), new THREE.Vector3(-1.45, .75, 2.37),
      new THREE.Vector3(-1.45, .25, 2.54), new THREE.Vector3(-1.45, -.25, 2.71),
      new THREE.Vector3(-1.45, -.75, 2.88), new THREE.Vector3(-1.45, -1.45, 3.05),
    ];
    let routeDistance = 0;
    const routeLengths = routePoints.map((point, index) => {
      const next = routePoints[(index + 1) % routePoints.length];
      routeDistance += point.distanceTo(next);
      return routeDistance;
    });
    let coinBursts = [];
    let lastStep = -1;
    const bagPath = new THREE.Vector3();

    function placeActor(progress, delta) {
      const distance = ((progress % 1) + 1) % 1 * routeDistance;
      let segment = routeLengths.findIndex(length => distance <= length);
      if (segment < 0) segment = routePoints.length - 1;
      const previousLength = segment ? routeLengths[segment - 1] : 0;
      const next = routePoints[(segment + 1) % routePoints.length];
      const point = routePoints[segment];
      const ratio = (distance - previousLength) / Math.max(.001, routeLengths[segment] - previousLength);
      bagPath.lerpVectors(point, next, ratio);
      const stepIndex = Math.floor(progress * routePoints.length);
      const local = progress * routePoints.length - stepIndex;
      const hop = Math.sin(local * Math.PI) ** 2 * .22;
      actor.position.copy(bagPath);
      actor.position.z += hop;
      actor.lookAt(next.x, next.y, next.z + hop);
      actor.rotateX(Math.PI / 2);
      actor.rotation.z += Math.sin(progress * Math.PI * 12) * .08;
      if (stepIndex !== lastStep && local < .14) {
        lastStep = stepIndex;
        coinBursts.push({ age: 0, origin: actor.position.clone() });
      }
      coinBursts = coinBursts.filter(burst => {
        burst.age += delta;
        return burst.age < 1.1;
      });
      coinGroup.children.forEach((coin, index) => {
        const burst = coinBursts[coinBursts.length - 1];
        if (!burst || index >= 6) {
          coin.visible = false;
          return;
        }
        coin.visible = true;
        const age = Math.min(1, burst.age * 1.7);
        const angle = index * 2.4;
        coin.position.set(
          burst.origin.x - actor.position.x + Math.cos(angle) * age * .3,
          burst.origin.y - actor.position.y + Math.sin(angle) * age * .22,
          burst.origin.z - actor.position.z + age * (.35 + index * .025) - age * age * .65,
        );
        coin.rotation.z += delta * (index % 2 ? 5 : -4);
      });
    }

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
      targetX = THREE.MathUtils.clamp(targetX, -1.45, 1.45);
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
      targetX = .08;
      targetY = .16;
    });
    window.addEventListener('resize', resize, { passive: true });
    resize();

    let gltfReady = false;
    new GLTFLoader().load('assets/hero-penrose.glb', gltf => {
      gltf.scene.traverse(object => {
        if (!object.isMesh) return;
        object.castShadow = true;
        object.receiveShadow = true;
        object.material.envMapIntensity = 1.2;
      });
      sculpture.add(gltf.scene);
      actor.visible = true;
      gltfReady = true;
    }, undefined, () => {
      shell.classList.add('no-webgl');
      shell.classList.remove('webgl-ready');
    });

    const clock = new THREE.Clock();
    let actorProgress = .04;
    renderer.setAnimationLoop(() => {
      const delta = Math.min(.04, clock.getDelta());
      actorProgress = (actorProgress + delta * .055) % 1;
      if (gltfReady) placeActor(actorProgress, delta);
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
      sculpture.rotation.z += delta * .018;
      renderer.render(scene, camera);
    });
  }
}
