import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const canvas = document.getElementById('hero-3d-canvas');
const shell = document.querySelector('[data-hero-3d]');
const reset = document.getElementById('hero-model-reset');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

if (canvas && shell && !reduced) {
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' }); } catch { shell.classList.add('no-webgl'); }
  if (renderer) {
    shell.classList.add('webgl-ready');
    renderer.setPixelRatio(Math.min(devicePixelRatio, 1.8));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.12;
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(23, 1, .05, 100);
    camera.position.set(5.7, -6.9, 4.3);
    camera.lookAt(0, 0, 1.9);
    const controls = new OrbitControls(camera, canvas);
    controls.enableDamping = true; controls.dampingFactor = .075;
    controls.target.set(0, 0, 1.9); controls.enablePan = false;
    controls.minDistance = 0; controls.maxDistance = Infinity;
    controls.minPolarAngle = 0; controls.maxPolarAngle = Math.PI;
    controls.saveState(); reset?.addEventListener('click', () => controls.reset());

    scene.add(new THREE.HemisphereLight(0xf4f2ec, 0x07080b, 2.2));
    const key = new THREE.DirectionalLight(0xffffff, 4.5); key.position.set(-4, -5, 8); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); scene.add(key);
    const rim = new THREE.PointLight(0x2589ff, 1.15, 8, 2); rim.position.set(3, 1, 4); scene.add(rim);
    const sculpture = new THREE.Group(); sculpture.rotation.set(0, 0, 0); scene.add(sculpture);

    let route = Array.from({ length: 44 }, (_, i) => {
      const a = i / 44 * Math.PI * 2 * 2.25;
      return { a, p: new THREE.Vector3(Math.cos(a) * 1.38, .28 + i * .085, Math.sin(a) * 1.38) };
    });
    const loader = new GLTFLoader();
    loader.load('assets/hero-staircase.glb?v=4ef4622', gltf => {
      gltf.scene.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
      sculpture.add(gltf.scene);
      sculpture.updateMatrixWorld(true);
      const box = new THREE.Box3().setFromObject(gltf.scene);
      const center = box.getCenter(new THREE.Vector3());
      const size = box.getSize(new THREE.Vector3());
      sculpture.position.sub(center);
      sculpture.updateMatrixWorld(true);

      // Read the centers of the exported treads themselves. This keeps the actor on
      // the actual Blender mesh even when glTF applies Blender's Z-up conversion.
      const stepPoints = [];
      gltf.scene.traverse(o => {
        const match = /^Step_(\d+)$/.exec(o.name);
        if (!match) return;
        const world = o.getWorldPosition(new THREE.Vector3());
        const local = sculpture.worldToLocal(world);
        local.y += .095; // tread top + actor's small clearance
        stepPoints[Number(match[1])] = local;
      });
      if (stepPoints.length === 44 && stepPoints.every(Boolean)) {
        route = stepPoints.map((p, i) => ({ a: i / stepPoints.length * Math.PI * 2, p }));
      }

      const focus = new THREE.Vector3(0, 0, 0);
      controls.target.copy(focus);
      const radius = Math.max(size.x, size.y, size.z) * .5;
      const vFov = THREE.MathUtils.degToRad(camera.fov);
      const hFov = 2 * Math.atan(Math.tan(vFov * .5) * Math.max(1, camera.aspect));
      const limitingFov = Math.min(vFov, hFov);
      const distance = radius / Math.sin(limitingFov * .5) * 1.18;
      camera.position.set(distance * .74, distance * .22, distance * .9);
      camera.near = Math.max(.01, distance / 100); camera.far = distance * 10;
      camera.lookAt(focus); camera.updateProjectionMatrix(); controls.saveState();
      shell.classList.add('asset-ready');
      shell.dataset.staircaseLoaded = 'true';
    }, undefined, () => shell.classList.add('no-webgl'));

    const black = new THREE.MeshStandardMaterial({ color: 0x15171c, roughness: .62, metalness: .18 });
    const blue = new THREE.MeshStandardMaterial({ color: 0x2589ff, emissive: 0x08265b, emissiveIntensity: .4, roughness: .24, metalness: .25 });
    const silver = new THREE.MeshStandardMaterial({ color: 0xd8d7d2, roughness: .24, metalness: .86 });
    const actor = new THREE.Group(); sculpture.add(actor);
    const bag = new THREE.Mesh(new THREE.SphereGeometry(.2, 24, 18), black); bag.scale.set(.95, 1.18, .72); actor.add(bag);
    const tie = new THREE.Mesh(new THREE.TorusGeometry(.12, .022, 8, 20), blue); tie.position.y = .18; actor.add(tie);
    [-1, 1].forEach(s => { const bill = new THREE.Mesh(new THREE.BoxGeometry(.17, .1, .045), silver); bill.position.set(s * .08, .18, 0); bill.rotation.z = s * .2; actor.add(bill); });

    const coinGeo = new THREE.CylinderGeometry(.048, .048, .016, 16);
    const coins = Array.from({ length: 24 }, () => { const mesh = new THREE.Mesh(coinGeo, silver); mesh.visible = false; sculpture.add(mesh); return { mesh, life: 0, p: new THREE.Vector3(), v: new THREE.Vector3() }; });
    const particleCount = 180, positions = new Float32Array(particleCount * 3), colors = new Float32Array(particleCount * 3), life = new Float32Array(particleCount);
    for (let i=0; i<particleCount; i++) { life[i] = -1; positions[i*3] = positions[i*3+1] = positions[i*3+2] = 999; }
    const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(positions, 3)); pg.setAttribute('color', new THREE.BufferAttribute(colors, 3));
    const pm = new THREE.PointsMaterial({ size: .047, vertexColors: true, transparent: true, opacity: .72, depthWrite: false, sizeAttenuation: true });
    sculpture.add(new THREE.Points(pg, pm));
    let seed=8191, particleCursor=0, coinCursor=0;
    const rand=()=>((seed=seed*1664525+1013904223>>>0)/4294967296);
    function emit() {
      for(let i=0;i<2;i++){ const c=coins[coinCursor++%coins.length]; c.life=1.6+rand()*.5; c.p.copy(actor.position).add(new THREE.Vector3(0,.18,0)); c.v.set((rand()-.5)*.25,.48+rand()*.22,(rand()-.5)*.25); c.mesh.visible=true; }
      for(let i=0;i<9;i++){const k=particleCursor++%particleCount,j=k*3;positions[j]=actor.position.x;positions[j+1]=actor.position.y+.18;positions[j+2]=actor.position.z;colors[j]=colors[j+1]=colors[j+2]=.7+rand()*.3;life[k]=1;}
      pg.attributes.position.needsUpdate=true; pg.attributes.color.needsUpdate=true;
    }
    function stepParticles(dt){
      for(let i=0;i<particleCount;i++){if(life[i]<0)continue; life[i]-=dt*1.25; const j=i*3;if(life[i]<=0){positions[j]=positions[j+1]=positions[j+2]=999;continue;} const v=.25+life[i]*.75;colors[j]=colors[j+1]=colors[j+2]=v;positions[j+1]-=dt*(.32+(i%5)*.025);positions[j]+=Math.sin(i*1.7+life[i]*4)*dt*.015;positions[j+2]+=Math.cos(i*1.1+life[i]*3)*dt*.012;}
      pg.attributes.position.needsUpdate=true;pg.attributes.color.needsUpdate=true;
      coins.forEach(c=>{if(c.life<=0)return;c.life-=dt;c.v.y-=1.05*dt;c.v.multiplyScalar(Math.pow(.26,dt));c.p.addScaledVector(c.v,dt);c.mesh.position.copy(c.p);c.mesh.rotation.x+=dt*5;c.mesh.rotation.z+=dt*3.4;c.mesh.visible=c.life>0;});
    }
    let progress=.02,last=-1; const clock=new THREE.Clock();
    function resize(){const r=shell.getBoundingClientRect();renderer.setSize(Math.max(1,r.width),Math.max(1,r.height),false);camera.aspect=r.width/Math.max(1,r.height);camera.updateProjectionMatrix();}
    addEventListener('resize',resize,{passive:true});resize();
    renderer.setAnimationLoop(()=>{const dt=Math.min(.04,clock.getDelta());progress=(progress+dt*.055)%1;const exact=progress*route.length,i=Math.floor(exact)%route.length,t=exact-Math.floor(exact),a=route[i],b=route[(i+1)%route.length];actor.position.lerpVectors(a.p,b.p,t);actor.position.y+=Math.sin(t*Math.PI)**2*.16+.12;actor.rotation.set(0,0,Math.atan2(b.p.z-a.p.z,b.p.x-a.p.x));if(i!==last&&t<.1){last=i;emit();}stepParticles(dt);controls.update(dt);renderer.render(scene,camera);});
  }
}
