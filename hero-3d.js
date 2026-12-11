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
    camera.lookAt(0, 0, 0);

    scene.add(new THREE.HemisphereLight(0xe8e5de, 0x080808, 2.1));
    const key = new THREE.DirectionalLight(0xffffff, 4.6);
    key.position.set(-3, 4, 5);
    scene.add(key);
    const blueLight = new THREE.PointLight(0x2589ff, 7, 8, 2);
    blueLight.position.set(2.4, 1.2, 3.2);
    scene.add(blueLight);

    const sculpture = new THREE.Group();
    sculpture.rotation.set(.08, .16, -.04);
    sculpture.scale.setScalar(1.18);
    scene.add(sculpture);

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
      targetX = THREE.MathUtils.clamp(targetX, -.9, .75);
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

    new GLTFLoader().load('assets/hero-staircase.glb', gltf => {
      gltf.scene.traverse(object => {
        if (!object.isMesh) return;
        object.castShadow = true;
        object.receiveShadow = true;
        object.material.envMapIntensity = 1.2;
      });
      sculpture.add(gltf.scene);
    }, undefined, () => {
      shell.classList.add('no-webgl');
      shell.classList.remove('webgl-ready');
    });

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
      sculpture.rotation.z += delta * .018;
      renderer.render(scene, camera);
    });
  }
}
