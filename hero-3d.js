import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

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
    camera.position.set(4.8, -6.8, 4.4);
    camera.lookAt(0, 0, .82);
    const controls = new OrbitControls(camera, canvas);
    controls.enableDamping = true;
    controls.dampingFactor = .07;
    controls.target.set(0, 0, .82);
    controls.minDistance = 4.2;
    controls.maxDistance = 11;
    controls.minPolarAngle = .05;
    controls.maxPolarAngle = Math.PI - .05;
    controls.enablePan = false;

    scene.add(new THREE.HemisphereLight(0xe8e5de, 0x080808, 2.1));
    const key = new THREE.DirectionalLight(0xffffff, 4.6);
    key.position.set(-3, 4, 5);
    scene.add(key);
    const blueLight = new THREE.PointLight(0x2589ff, 5, 8, 2);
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
      [-.75, -1.0, -.10], [-.25, -1.0, .07], [.25, -1.0, .24], [.75, -1.0, .41],
      [1.0, -.75, .58], [1.0, -.25, .75], [1.0, .25, .92], [1.0, .75, 1.09],
      [.75, 1.0, 1.26], [.25, 1.0, 1.43], [-.25, 1.0, 1.60], [-.75, 1.0, 1.77],
      [-1.0, .75, 1.94], [-1.0, .25, 2.11], [-1.0, -.25, 2.28], [-1.0, -.75, 2.45],
    ].map(([x, y, z]) => new THREE.Vector3(x, y, z));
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
      actor.rotation.set(0, 0, Math.atan2(next.y - point.y, next.x - point.x));
      if (stepIndex !== lastStep && local < .14) {
        lastStep = stepIndex;
        coinBursts.push({ age: 0, origin: actor.localToWorld(new THREE.Vector3(0, .25, 0)) });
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
        const worldCoin = new THREE.Vector3(
          burst.origin.x + Math.cos(angle) * age * .3,
          burst.origin.y + Math.sin(angle) * age * .22,
          burst.origin.z + age * (.35 + index * .025) - age * age * .65,
        );
        coin.position.copy(actor.worldToLocal(worldCoin));
        coin.rotation.z += delta * (index % 2 ? 5 : -4);
      });
    }

    function resize() {
      const rect = shell.getBoundingClientRect();
      const width = Math.max(1, rect.width);
      const height = Math.max(1, rect.height);
      renderer.setSize(width, height, false);
      camera.aspect = width / height;
      camera.updateProjectionMatrix();
    }

    resetButton?.addEventListener('click', () => controls.reset());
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
      controls.update(delta);
      renderer.render(scene, camera);
    });
  }
}
