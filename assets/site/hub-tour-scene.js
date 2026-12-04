// A small round courtyard: one pavilion per station, Tori walks the path and introduces each one.
import * as THREE from "../three-r180/three.module.min.js";
import {makeTori} from "./garden-model.js";

const joints = {frontL:[-.14,.24,.16],frontR:[.14,.24,.16],backL:[-.14,.24,-.17],backR:[.14,.24,-.17],tail:[0,.36,-.257]};
// Tori stops beside a pavilion (not behind it) so the camera always sees her.
const BESIDE = .72;
const ISLAND = 5.4, STATION_R = 3.75, PATH_R = 2.45, DOG = 2.1, WALK = 1.7, DWELL = 4.8;

function batch(faces) {
  const positions = [], colors = [], color = new THREE.Color();
  for (const face of faces) {
    color.set(face.color);
    for (let i = 1; i < face.points.length - 1; i++) {
      positions.push(...face.points[0], ...face.points[i], ...face.points[i + 1]);
      for (let v = 0; v < 3; v++) colors.push(color.r, color.g, color.b);
    }
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  geometry.setAttribute("color", new THREE.Float32BufferAttribute(colors, 3));
  return new THREE.Mesh(geometry, new THREE.MeshBasicMaterial({vertexColors: true, side: THREE.DoubleSide}));
}

function makeToriFigure() {
  const root = new THREE.Group(), parts = {}, faces = makeTori();
  const zones = new Map();
  for (const f of faces) { if (!zones.has(f.zone)) zones.set(f.zone, []); zones.get(f.zone).push(f); }
  root.scale.setScalar(DOG);
  for (const name of ["", ...Object.keys(joints)]) {
    const pivot = joints[name] || [0, 0, 0];
    const mesh = batch(zones.get(name) || []);
    mesh.geometry.translate(-pivot[0], -pivot[1], -pivot[2]);
    mesh.position.fromArray(pivot);
    root.add(mesh);
    parts[name] = mesh;
  }
  return {root, parts};
}

const lambert = hex => new THREE.MeshLambertMaterial({color: hex});
function shade(hex, k) {
  const c = new THREE.Color(hex); c.multiplyScalar(k); return c;
}

function pavilion(color) {
  const g = new THREE.Group();
  const base = new THREE.Mesh(new THREE.BoxGeometry(1.35, .2, 1.15), lambert("#d9d2c2"));
  base.position.y = .1;
  const walls = new THREE.Mesh(new THREE.BoxGeometry(1.05, .78, .85), lambert(color));
  walls.position.y = .59;
  const door = new THREE.Mesh(new THREE.BoxGeometry(.34, .5, .04), lambert("#3b2f28"));
  door.position.set(0, .45, .44);
  const roof = new THREE.Mesh(new THREE.ConeGeometry(1.02, .62, 4, 1), new THREE.MeshLambertMaterial({color: shade(color, .55)}));
  roof.rotation.y = Math.PI / 4; roof.scale.z = .82; roof.position.y = 1.29;
  const ridge = new THREE.Mesh(new THREE.BoxGeometry(.5, .07, .07), lambert("#2c3433"));
  ridge.position.y = 1.6;
  g.add(base, walls, door, roof, ridge);
  return g;
}

function tree(x, z, h, color) {
  const g = new THREE.Group();
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(.06, .08, .35, 6), lambert("#7a5a3f"));
  trunk.position.y = .17;
  const crown = new THREE.Mesh(new THREE.ConeGeometry(.36 * h, .95 * h, 7), lambert(color));
  crown.position.y = .35 + .47 * h;
  g.add(trunk, crown); g.position.set(x, 0, z);
  return g;
}

export function mountTour(section) {
  const stage = section.querySelector(".hub-tour-stage");
  const pinLayer = section.querySelector(".hub-tour-pins");
  const caption = section.querySelector(".hub-tour-caption");
  const controls = section.querySelector(".hub-tour-controls");
  const items = [...section.querySelectorAll(".hub-tour-stations li")];
  const stations = items.map((li, i) => {
    const a = li.querySelector("a");
    return {i, li, href: a.getAttribute("href"), label: a.querySelector("b").textContent, say: a.querySelector("span").textContent,
      color: li.dataset.color, angle: Math.PI / 2 + .32 + i * 2 * Math.PI / items.length};
  });
  if (!stations.length) return null;
  const accent = section.dataset.accent || "#086c63";
  section.style.setProperty("--tour-accent", accent);
  stage.style.setProperty("--tour-ground", section.dataset.ground || "#cfdcc4");

  const renderer = new THREE.WebGLRenderer({antialias: true, alpha: true, powerPreference: "low-power"});
  const scene = new THREE.Scene();
  scene.add(new THREE.HemisphereLight("#fff8ea", "#7d8b6a", 2.1));
  const sun = new THREE.DirectionalLight("#ffffff", 1.5); sun.position.set(5, 9, 6); scene.add(sun);

  const ground = section.dataset.ground || "#cfdcc4";
  const island = new THREE.Mesh(new THREE.CylinderGeometry(ISLAND, ISLAND + .12, .3, 48), lambert(ground));
  island.position.y = -.15;
  const cliff = new THREE.Mesh(new THREE.CylinderGeometry(ISLAND + .12, ISLAND - .9, .55, 48), lambert("#9c876a"));
  cliff.position.y = -.575;
  const path = new THREE.Mesh(new THREE.RingGeometry(PATH_R - .36, PATH_R + .36, 56), lambert("#eadcc0"));
  path.rotation.x = -Math.PI / 2; path.position.y = .012;
  const pond = new THREE.Mesh(new THREE.CircleGeometry(1.15, 32), lambert("#8fbcc6"));
  pond.rotation.x = -Math.PI / 2; pond.position.y = .016;
  const lantern = new THREE.Group();
  const post = new THREE.Mesh(new THREE.BoxGeometry(.16, .5, .16), lambert("#b9b2a4")); post.position.y = .25;
  const lamp = new THREE.Mesh(new THREE.BoxGeometry(.3, .24, .3), new THREE.MeshBasicMaterial({color: "#ffe1a0"})); lamp.position.y = .62;
  const cap = new THREE.Mesh(new THREE.ConeGeometry(.3, .2, 4), lambert("#8d877b")); cap.rotation.y = Math.PI / 4; cap.position.y = .84;
  lantern.add(post, lamp, cap); lantern.position.set(.55, 0, -.35);
  scene.add(island, cliff, path, pond, lantern);

  const tops = [];
  for (const s of stations) {
    const p = pavilion(s.color);
    const x = Math.cos(s.angle) * STATION_R, z = Math.sin(s.angle) * STATION_R;
    p.position.set(x, 0, z);
    p.rotation.y = Math.atan2(-x, -z);
    scene.add(p);
    tops.push(new THREE.Vector3(x, 2.35, z));
    // Trees between stations, at the island's rim.
    const mid = s.angle + Math.PI / items.length;
    scene.add(tree(Math.cos(mid) * 4.55, Math.sin(mid) * 4.55, .9 + (s.i % 3) * .18, s.i % 2 ? "#6f9461" : "#5d8656"));
  }

  // The station Tori is introducing glows on the ground; its label is in the caption, so its pin hides
  // and never covers Tori.
  const glow = new THREE.Mesh(new THREE.RingGeometry(.95, 1.18, 40), new THREE.MeshBasicMaterial({color: accent, transparent: true, opacity: .85}));
  glow.rotation.x = -Math.PI / 2; glow.position.y = .025;
  scene.add(glow);
  const {root: dog, parts} = makeToriFigure();
  const shadow = new THREE.Mesh(new THREE.CircleGeometry(.38, 18), new THREE.MeshBasicMaterial({color: "#000", transparent: true, opacity: .14}));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = .02;
  scene.add(dog, shadow);

  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, .1, 80);
  camera.position.set(7, 12, 11);
  camera.lookAt(0, .45, 0);

  const canvas = renderer.domElement;
  canvas.setAttribute("aria-hidden", "true");
  stage.prepend(canvas);
  const pins = stations.map(s => {
    const b = document.createElement("button");
    b.type = "button"; b.className = "hub-tour-pin"; b.tabIndex = -1; b.textContent = s.label;
    b.addEventListener("click", () => go(s.i, true));
    pinLayer.append(b);
    return b;
  });
  const announce = document.createElement("span");
  announce.className = "hub-tour-announce"; announce.setAttribute("role", "status");
  announce.style.cssText = "position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)";
  section.append(announce);

  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const pauseButton = controls.querySelector('[data-tour="pause"]');
  let paused = reduced.matches, current = 0, target = 0, angle = stations[0].angle + BESIDE, walking = false;
  let wait = DWELL, clock = 0, hop = 0, raf = 0, previous = 0, visible = true, dead = false;
  pauseButton.setAttribute("aria-pressed", String(paused));

  function place() {
    dog.position.set(Math.cos(angle) * PATH_R, 0, Math.sin(angle) * PATH_R);
    shadow.position.x = dog.position.x; shadow.position.z = dog.position.z;
  }
  function faceStation() {
    const a = stations[current].angle;
    dog.rotation.y = Math.atan2(Math.cos(a) * STATION_R - dog.position.x, Math.sin(a) * STATION_R - dog.position.z);
  }
  function show(i, userAction) {
    const s = stations[i];
    caption.querySelector(".hub-tour-step").textContent = "토리의 안내 " + (i + 1) + " / " + stations.length;
    caption.querySelector("h3").textContent = s.label;
    caption.querySelector(".hub-tour-say").textContent = s.say;
    const link = caption.querySelector("a");
    link.href = s.href; link.textContent = s.label + " 들어가기 →";
    items.forEach((li, k) => li.toggleAttribute("data-active", k === i));
    pins.forEach((p, k) => p.toggleAttribute("data-active", k === i));
    glow.position.x = Math.cos(s.angle) * STATION_R; glow.position.z = Math.sin(s.angle) * STATION_R;
    if (userAction) announce.textContent = "토리가 " + s.label + " 앞에 있어요. " + s.say;
  }
  function go(i, userAction) {
    target = (i + stations.length) % stations.length;
    wait = DWELL;
    if (reduced.matches) { // No walking animation: Tori appears at the station.
      angle = stations[target].angle + BESIDE; current = target; walking = false; place(); faceStation(); show(current, userAction);
    } else {
      walking = target !== current;
      if (!walking) show(current, userAction);
      else if (userAction) announce.textContent = "토리가 " + stations[target].label + "(으)로 가는 중이에요.";
    }
    kick();
  }
  function step(dt) {
    clock += dt;
    let moving = false;
    if (walking) {
      let goal = stations[target].angle + BESIDE, diff = Math.atan2(Math.sin(goal - angle), Math.cos(goal - angle));
      const delta = WALK / PATH_R * dt;
      if (Math.abs(diff) <= delta) {
        angle = goal; walking = false; current = target; faceStation(); hop = .6; show(current, false);
      } else {
        const dir = Math.sign(diff);
        angle += dir * delta; moving = true;
        dog.rotation.y = Math.atan2(-Math.sin(angle) * dir, Math.cos(angle) * dir);
      }
      place();
    } else if (!paused) {
      wait -= dt;
      if (wait <= 0) go(current + 1, false);
    }
    const stride = Math.sin(clock * 14);
    hop = Math.max(0, hop - dt);
    dog.position.y = (moving ? Math.abs(stride) * .08 : 0) + (hop ? Math.abs(Math.sin(hop * Math.PI / .3)) * .22 : 0);
    parts.frontL.rotation.x = parts.backR.rotation.x = moving ? stride * .55 : 0;
    parts.frontR.rotation.x = parts.backL.rotation.x = -parts.frontL.rotation.x;
    parts.tail.rotation.z = Math.sin(clock * (moving || hop ? 16 : 8)) * .6;
  }
  const projected = new THREE.Vector3();
  function placePins() {
    const w = stage.clientWidth, h = stage.clientHeight;
    tops.forEach((v, i) => {
      projected.copy(v).project(camera);
      pins[i].style.left = ((projected.x + 1) * w / 2) + "px";
      pins[i].style.top = ((1 - projected.y) * h / 2) + "px";
    });
  }
  function resize() {
    const w = stage.clientWidth, h = stage.clientHeight;
    if (!w || !h) return;
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5));
    renderer.setSize(w, h, false);
    // Fit the whole island and the labels: at least 6.3 units either side and 5.1 above and below.
    const halfW = Math.max(6.3, 5.1 * w / h), halfH = halfW * h / w;
    camera.left = -halfW; camera.right = halfW; camera.top = halfH; camera.bottom = -halfH;
    stage.classList.toggle("is-narrow", w < 560);
    camera.updateProjectionMatrix();
    placePins();
    renderer.render(scene, camera);
  }
  function frame(now) {
    raf = 0;
    const dt = previous ? Math.min((now - previous) / 1000, .1) : 1 / 30;
    previous = now;
    step(dt);
    renderer.render(scene, camera);
    if (!dead && visible && !document.hidden && (walking || hop > 0 || !paused || !reduced.matches)) raf = requestAnimationFrame(frame);
    else previous = 0;
  }
  function kick() { if (!raf && !dead && visible && !document.hidden) raf = requestAnimationFrame(frame); }
  function halt() { cancelAnimationFrame(raf); raf = 0; previous = 0; }

  controls.querySelector('[data-tour="prev"]').addEventListener("click", () => go((walking ? target : current) - 1, true));
  controls.querySelector('[data-tour="next"]').addEventListener("click", () => go((walking ? target : current) + 1, true));
  pauseButton.addEventListener("click", () => {
    paused = !paused;
    pauseButton.setAttribute("aria-pressed", String(paused));
    announce.textContent = paused ? "토리가 이 자리에서 기다려요." : "토리가 다시 안내를 시작해요.";
    kick();
  });
  const sizeObserver = new ResizeObserver(resize); sizeObserver.observe(stage);
  const seen = new IntersectionObserver(([e]) => { visible = e.isIntersecting; visible ? kick() : halt(); });
  seen.observe(stage);
  document.addEventListener("visibilitychange", () => document.hidden ? halt() : kick());
  canvas.addEventListener("webglcontextlost", e => { e.preventDefault(); destroy(); });
  function destroy() {
    dead = true; halt(); sizeObserver.disconnect(); seen.disconnect();
    scene.traverse(o => { if (o.isMesh) { o.geometry.dispose(); o.material.dispose(); } });
    renderer.dispose(); canvas.remove(); pins.forEach(p => p.remove()); announce.remove();
    section.classList.remove("is-live"); stage.classList.remove("is-live"); controls.hidden = true;
  }

  place(); faceStation(); show(0, false);
  section.classList.add("is-live"); stage.classList.add("is-live"); controls.hidden = false;
  resize();
  kick();
  return {destroy, go};
}
