// December decorations for the 3D garden: snow-capped roofs, a great tree, strings of lights,
// falling snow, Santa's sleigh led by Rudolph, and a Santa hat for Tori. Original low-poly art.
// Source: scripts/assets/garden-christmas.js (copied by scripts/christmas_home.py).
import * as THREE from "../three-r180/three.module.min.js";
import {builder, houses} from "./garden-model.js";

const SNOW = "#eef3f7";
const BULBS = ["#ff4d5e", "#ffd166", "#3ddc97", "#5ec8ff", "#ff9f43", "#ff7ad9"];
const TREE = {x: .62, z: -2.72};
const STAR_Y = 3.32;

function cone(b, x, y, z, r, h, color, segments = 9, rotation = 0) {
  const ring = Array.from({length: segments}, (_, i) => {
    const a = rotation + i * 2 * Math.PI / segments;
    return [x + r * Math.cos(a), y, z + r * Math.sin(a)];
  });
  for (let i = 0; i < segments; i++) {
    const j = (i + 1) % segments, light = .8 + .2 * Math.cos(i * 2 * Math.PI / segments - .9);
    b.face([ring[i], ring[j], [x, y + h, z]], tint(color, light));
  }
}
function tint(hex, k) {
  const n = parseInt(hex.slice(1), 16);
  return "#" + [n >> 16, (n >> 8) & 255, n & 255].map(v => Math.max(0, Math.min(255, Math.round(v * k))).toString(16).padStart(2, "0")).join("");
}
function eave(h, t) {
  const {x, z, w, d} = h, H = 2.48, half = w / 2 + .45, deep = d / 2 + .48, ridge = w * .38;
  return side => Array.from({length: 13}, (_, i) => {
    const a = i / 6 - 1;
    return [x + a * (ridge + (half - ridge) * t), H - .94 * t + .25 * t * t + .16 * Math.pow(Math.abs(a), 4) * t, z + side * deep * t];
  });
}

/* Static decorations merge into the garden mesh. */
export function faces() {
  const b = builder(), {block, oval, crown, face} = b;
  // Snow on each roof: the upper bands and the ridge.
  for (const h of houses) {
    for (const side of [-1, 1]) {
      for (let band = 0; band < 2; band++) {
        const p = eave(h, band * .22)(side), q = eave(h, (band + 1) * .22)(side);
        for (let i = 0; i < 12; i++) {
          const lift = pt => [pt[0], pt[1] + .022, pt[2]];
          face([lift(p[i]), lift(p[i + 1]), lift(q[i + 1]), lift(q[i])], tint(SNOW, (side === 1 ? 1 : .9) - band * .03 - (i % 2) * .02));
        }
      }
    }
    block(h.x, 2.53, h.z, h.w * .76 + .3, .08, .24, "#ffffff");
  }
  // Snow along the garden wall and on the lab pavilion roof.
  block(-.25, .77, -4.58, 12.34, .05, .37, SNOW);
  block(4.62, 1.02, 2.65, 1.08, .035, .7, SNOW);
  // Snow caps on the trees (same positions as the garden model).
  for (const [x, z, r] of [[-6.55, -3.2, 1.15], [-5.7, -4.25, .76], [-.55, -4.15, 1.06], [6.25, -2.9, 1.06], [6.7, .1, .8], [-6.45, 2.2, .83], [5.7, 3.55, .70]]) {
    crown(x, r * 2.05, z, r * .52, r * .42, SNOW, .3);
  }
  // Drifts on the lawn, clear of the footpath.
  for (const [x, z, rx, rz] of [[-6.4, -.9, .7, .4], [-3.4, .35, .9, .35], [5.9, -.95, .55, .3], [-4.4, 3.95, .8, .3], [2.2, -.95, .45, .25], [6.6, 2.6, .45, .35], [-1.2, -1.1, .5, .22], [3.4, .75, .55, .25], [-6.9, 3.3, .4, .3], [1.3, 4.3, .6, .25]]) {
    oval(x, .02, z, rx, rz, SNOW, .02, 10);
  }
  // The great tree with snowy tiers, a gold star and gifts.
  const {x: tx, z: tz} = TREE;
  block(tx, .02, tz, .24, .42, .24, "#6b4a33");
  oval(tx, .02, tz, 1.25, 1.0, SNOW, .03, 12);
  const tiers = [[.38, 1.18, 1.25], [1.08, .92, 1.1], [1.7, .66, .95], [2.26, .4, .82]];
  tiers.forEach(([y, r, h], i) => {
    cone(b, tx, y, tz, r, h, i % 2 ? "#24835a" : "#1f6b4a", 10, i * .3);
    oval(tx, y - .03, tz, r * 1.02, r * 1.02, SNOW, .05, 10);
  });
  // A faceted double pyramid makes the star.
  const s = .22, sy = STAR_Y, top = [tx, sy + s * 1.4, tz], bottom = [tx, sy - s * 1.4, tz];
  const rim = Array.from({length: 5}, (_, i) => { const a = i * 2 * Math.PI / 5; return [tx + s * Math.cos(a), sy, tz + s * Math.sin(a)]; });
  for (let i = 0; i < 5; i++) { const j = (i + 1) % 5; face([rim[i], rim[j], top], i % 2 ? "#ffd166" : "#ffe7a3"); face([rim[j], rim[i], bottom], "#e0a93a"); }
  for (const [dx, dz, w, h, c, r] of [[-.75, .7, .34, .26, "#c8102e", "#ffd166"], [-.25, .95, .28, .34, "#3ddc97", "#ffffff"], [.45, .9, .38, .22, "#5ec8ff", "#c8102e"], [.95, .45, .26, .3, "#ffd166", "#c8102e"], [-1.05, .2, .24, .2, "#ff7ad9", "#ffffff"]]) {
    block(tx + dx, .04, tz + dz, w, h, w, c);
    block(tx + dx, .04, tz + dz, w + .01, h + .01, .05, r);
    block(tx + dx, .04, tz + dz, .05, h + .01, w + .01, r);
  }
  return b.faces;
}

/* A Santa hat sized for Tori's head (model space, before scaling). */
export function hat() {
  const b = builder(), {crown, face} = b;
  crown(0, .755, .19, .2, .075, "#ffffff", .2);
  const ring = Array.from({length: 9}, (_, i) => { const a = i * 2 * Math.PI / 9; return [.16 * Math.cos(a), .81, .18 + .16 * Math.sin(a)]; });
  const tip = [.05, 1.1, -.04];
  for (let i = 0; i < 9; i++) face([ring[i], ring[(i + 1) % 9], tip], tint("#d62839", .82 + .18 * Math.cos(i * .7)));
  crown(.05, 1.05, -.06, .06, .1, "#ffffff");
  return b.faces;
}

function sleighFaces() {
  const b = builder(), {block, crown} = b;
  // Sleigh, facing +z.
  block(0, .2, 0, .62, .34, .95, "#c8102e");
  block(0, .54, -.38, .62, .42, .2, "#a50d26");
  block(0, .4, .5, .56, .2, .14, "#e2364b");
  block(0, .53, 0, .66, .05, 1.0, "#ffd166");
  for (const x of [-.24, .24]) { block(x, -.02, .05, .06, .06, 1.25, "#ffd166"); block(x, .02, .58, .06, .2, .06, "#ffd166"); for (const z of [-.3, .3]) block(x, .02, z, .05, .2, .05, "#ffd166"); }
  // Santa and his sack.
  crown(0, .5, -.06, .27, .52, "#d62839", .2);
  block(0, .74, -.06, .5, .07, .46, "#2a1c12");
  crown(0, .98, -.03, .15, .22, "#f6c9a8");
  crown(0, .9, .07, .15, .2, "#ffffff", .5);
  crown(0, 1.16, -.04, .17, .07, "#ffffff");
  crown(0, 1.2, -.07, .12, .3, "#d62839");
  crown(0, 1.47, -.12, .05, .08, "#ffffff");
  crown(.02, .48, -.52, .22, .5, "#9b6b3f", .4);
  block(-.08, .95, -.5, .14, .14, .14, "#3ddc97"); block(.1, .98, -.52, .12, .16, .12, "#5ec8ff");
  // Reins and three reindeer; Rudolph leads.
  block(0, .5, 1.25, .03, .03, 1.7, "#ffd166");
  for (const [x, z] of [[-.27, 1.45], [.27, 1.45], [0, 2.3]]) {
    block(x, .42, z, .22, .24, .56, "#8a5a3c");
    for (const [lx, lz] of [[-.07, -.2], [.07, -.2], [-.07, .2], [.07, .2]]) block(x + lx, .1, z + lz, .06, .34, .06, "#6e4329");
    block(x, .62, z + .28, .12, .3, .12, "#8a5a3c");
    block(x, .86, z + .38, .14, .14, .26, "#9a6644");
    for (const s of [-1, 1]) { block(x + s * .06, .98, z + .32, .03, .22, .03, "#e0c08f"); block(x + s * .1, 1.12, z + .3, .1, .03, .03, "#e0c08f"); }
    block(x, .55, z - .29, .07, .08, .06, "#f3e6d3");
  }
  block(0, .86, 2.82, .07, .07, .06, "#ff2d3d");
  return b.faces;
}

function dotTexture(inner = "#ffffff") {
  const c = document.createElement("canvas"); c.width = c.height = 32;
  const g = c.getContext("2d"), fade = g.createRadialGradient(16, 16, 0, 16, 16, 16);
  fade.addColorStop(0, inner); fade.addColorStop(.3, inner); fade.addColorStop(1, "rgba(255,255,255,0)");
  g.fillStyle = fade; g.fillRect(0, 0, 32, 32);
  return new THREE.CanvasTexture(c);
}
function pointCloud(list, size, texture, opacity = 1) {
  const xyz = new Float32Array(list.length * 3), rgb = new Float32Array(list.length * 3), color = new THREE.Color();
  list.forEach(([x, y, z, hex], i) => { xyz.set([x, y, z], i * 3); color.set(hex || "#ffffff"); rgb.set([color.r, color.g, color.b], i * 3); });
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(xyz, 3));
  geo.setAttribute("color", new THREE.BufferAttribute(rgb, 3));
  const points = new THREE.Points(geo, new THREE.PointsMaterial({map: texture, vertexColors: true, size, sizeAttenuation: false, transparent: true, opacity, depthWrite: false, blending: THREE.AdditiveBlending}));
  points.frustumCulled = false;
  return points;
}

/* Moving parts: twinkling lights, snowfall and the sleigh. */
export function mount(scene, batch) {
  const glow = dotTexture();
  const bulbs = [[], []];
  let n = 0;
  const add = (x, y, z) => { bulbs[n % 2].push([x, y, z, BULBS[n % BULBS.length]]); n++; };
  for (const h of houses) for (const p of eave(h, 1)(1)) add(p[0], p[1] - .12, p[2] + .02);
  for (let i = 0; i <= 12; i++) { const t = Math.PI * i / 12; add(-1.55 + Math.cos(t) * .9, 1.02 + Math.sin(t) * .9, 3.92); }
  for (let i = 0; i < 14; i++) { const t = i / 14 * 2 * Math.PI; add(4.62 + Math.cos(t) * .58, .98, 2.65 + Math.sin(t) * .38); }
  for (let i = 0; i < 46; i++) {
    const k = (i * .618) % 1, y = .5 + k * 2.55, r = 1.12 * (1 - (y - .38) / 2.95) + .06, a = i * 2.4;
    add(TREE.x + Math.cos(a) * r, y, TREE.z + Math.sin(a) * r);
  }
  const lightsA = pointCloud(bulbs[0], 9, glow), lightsB = pointCloud(bulbs[1], 9, glow);
  const star = pointCloud([[TREE.x, STAR_Y, TREE.z, "#ffe7a3"]], 54, glow, .8);
  // Snow falls through a box around the island.
  const flakes = 520, snowXYZ = new Float32Array(flakes * 3), speed = new Float32Array(flakes);
  let seed = 1225; const rand = () => { seed = (Math.imul(1664525, seed) + 1013904223) >>> 0; return seed / 4294967296; };
  for (let i = 0; i < flakes; i++) { snowXYZ.set([-10 + rand() * 20, rand() * 10 - 1, -7 + rand() * 14], i * 3); speed[i] = .5 + rand() * .7; }
  const snowGeo = new THREE.BufferGeometry(), snowAttr = new THREE.BufferAttribute(snowXYZ, 3);
  snowGeo.setAttribute("position", snowAttr);
  const snow = new THREE.Points(snowGeo, new THREE.PointsMaterial({map: glow, color: "#ffffff", size: 5, sizeAttenuation: false, transparent: true, opacity: .9, depthWrite: false}));
  snow.frustumCulled = false;
  // Santa's sleigh circles above the garden.
  const sleigh = new THREE.Group(), body = batch(sleighFaces());
  sleigh.add(body);
  const nose = pointCloud([[0, .86, 2.86, "#ff2d3d"]], 22, glow, .95);
  const dust = pointCloud(Array.from({length: 16}, (_, i) => [Math.sin(i) * .15, .2 + Math.cos(i * 1.7) * .12, -.8 - i * .32, i % 3 ? "#ffe7a3" : "#ffffff"]), 6, glow, .85);
  sleigh.add(nose, dust);
  sleigh.scale.setScalar(1.05);
  scene.add(lightsA, lightsB, star, snow, sleigh);
  const at = new THREE.Vector3(), ahead = new THREE.Vector3();
  function orbit(t, out) { return out.set(Math.cos(t) * 8.2, 2.7 + Math.sin(t * 2) * .35, .4 + Math.sin(t) * 3.6); }
  function update(time, dt, reduced) {
    const t = reduced ? 1.1 : time;
    const pulse = .5 + .5 * Math.sin(t * 3.1);
    lightsA.material.opacity = .45 + .55 * pulse;
    lightsB.material.opacity = 1 - .55 * pulse;
    star.material.opacity = .6 + .35 * Math.sin(t * 2.2);
    nose.material.opacity = .65 + .35 * Math.sin(t * 6);
    if (!reduced) {
      for (let i = 0; i < flakes; i++) {
        const k = i * 3;
        snowXYZ[k + 1] -= speed[i] * dt;
        snowXYZ[k] += Math.sin(time * .8 + i) * dt * .12;
        if (snowXYZ[k + 1] < -1.2) { snowXYZ[k + 1] = 9; snowXYZ[k] = -10 + rand() * 20; }
      }
      snowAttr.needsUpdate = true;
    }
    const phase = -t * .23;
    orbit(phase, at); orbit(phase - .02, ahead);
    sleigh.position.copy(at);
    sleigh.rotation.y = Math.atan2(ahead.x - at.x, ahead.z - at.z);
    sleigh.rotation.z = Math.sin(t * 1.7) * .06;
  }
  function dispose() {
    for (const p of [lightsA, lightsB, star, snow, nose, dust]) { p.geometry.dispose(); p.material.dispose(); }
    body.geometry.dispose(); body.material.dispose();
    glow.dispose();
    scene.remove(lightsA, lightsB, star, snow, sleigh);
  }
  return {update, dispose};
}

/* Menu-page tours: the same December touches on a round floating island.
   opts: {stations:[{x,z}], ground, island, pathR, batch} */
export function tour(scene, opts) {
  const {stations, ground = 0, island = 5.4, pathR = 2.45, batch} = opts;
  const glow = dotTexture();
  const b = builder(), {block, oval} = b;
  // A decorated tree on the camera side of the island, between two pavilions.
  const facing = Math.atan2(11, 7);
  const angles = stations.map(s => Math.atan2(s.z, s.x));
  let best = facing, gap = Infinity;
  for (let i = 0; i < angles.length; i++) {
    const a = angles[i], c = angles[(i + 1) % angles.length];
    let mid = (a + c) / 2; if (Math.abs(c - a) > Math.PI) mid += Math.PI;
    const d = Math.abs(Math.atan2(Math.sin(mid - facing), Math.cos(mid - facing)));
    if (d < gap) { gap = d; best = mid; }
  }
  const tr = Math.min(island - .9, 4.3), tx = Math.cos(best) * tr, tz = Math.sin(best) * tr, ty = ground;
  block(tx, ty, tz, .16, .3, .16, "#6b4a33");
  [[.26, .78, .85], [.72, .6, .74], [1.12, .42, .62], [1.46, .26, .5]].forEach(([y, r, h], i) => {
    cone(b, tx, ty + y, tz, r, h, i % 2 ? "#24835a" : "#1f6b4a", 9, i * .3);
    oval(tx, ty + y - .02, tz, r * 1.02, r * 1.02, SNOW, .035, 9);
  });
  const s = .14, sy = ty + 2.08, top = [tx, sy + s * 1.4, tz], bottom = [tx, sy - s * 1.4, tz];
  const rim = Array.from({length: 5}, (_, i) => { const a = i * 2 * Math.PI / 5; return [tx + s * Math.cos(a), sy, tz + s * Math.sin(a)]; });
  for (let i = 0; i < 5; i++) { const j = (i + 1) % 5; b.face([rim[i], rim[j], top], i % 2 ? "#ffd166" : "#ffe7a3"); b.face([rim[j], rim[i], bottom], "#e0a93a"); }
  for (const [dx, dz, w, h, c] of [[-.45, .35, .22, .18, "#c8102e"], [.4, .3, .2, .24, "#5ec8ff"], [.05, .55, .26, .16, "#ffd166"]]) {
    block(tx + dx, ty, tz + dz, w, h, w, c); block(tx + dx, ty, tz + dz, w + .01, h + .01, .04, "#ffffff");
  }
  // Snow drifts on the island.
  for (let i = 0; i < 9; i++) { const a = i * 2.39, r = 1.2 + (i % 4) * .95; oval(Math.cos(a) * r, ground + .005, Math.sin(a) * r, .45, .25, SNOW, .02, 9); }
  const static_ = batch(b.faces);
  // Lights around every pavilion roof and the tree.
  const bulbs = [[], []]; let n = 0;
  const add = (x, y, z) => { bulbs[n % 2].push([x, y, z, BULBS[n % BULBS.length]]); n++; };
  for (const p of stations) for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * Math.PI; add(p.x + Math.cos(a) * .86, ground + 1.08 + (p.lift || 0), p.z + Math.sin(a) * .76); }
  for (let i = 0; i < 28; i++) { const k = (i * .618) % 1, y = .35 + k * 1.6, r = .8 * (1 - (y - .26) / 1.9) + .05, a = i * 2.4; add(tx + Math.cos(a) * r, ty + y, tz + Math.sin(a) * r); }
  const lightsA = pointCloud(bulbs[0], 8, glow), lightsB = pointCloud(bulbs[1], 8, glow);
  const star = pointCloud([[tx, sy, tz, "#ffe7a3"]], 40, glow, .8);
  const flakes = 380, xyz = new Float32Array(flakes * 3), speed = new Float32Array(flakes);
  let seed = 77; const rand = () => { seed = (Math.imul(1664525, seed) + 1013904223) >>> 0; return seed / 4294967296; };
  for (let i = 0; i < flakes; i++) { xyz.set([-9 + rand() * 18, rand() * 9 - 1.5, -9 + rand() * 18], i * 3); speed[i] = .45 + rand() * .6; }
  const snowGeo = new THREE.BufferGeometry(), snowAttr = new THREE.BufferAttribute(xyz, 3);
  snowGeo.setAttribute("position", snowAttr);
  const snow = new THREE.Points(snowGeo, new THREE.PointsMaterial({map: glow, color: "#ffffff", size: 5, sizeAttenuation: false, transparent: true, opacity: .9, depthWrite: false}));
  snow.frustumCulled = false;
  const sleigh = new THREE.Group(), body = batch(sleighFaces());
  const nose = pointCloud([[0, .86, 2.86, "#ff2d3d"]], 18, glow, .95);
  sleigh.add(body, nose); sleigh.scale.setScalar(.62);
  scene.add(static_, lightsA, lightsB, star, snow, sleigh);
  const at = new THREE.Vector3(), ahead = new THREE.Vector3();
  const orbit = (t, out) => out.set(Math.cos(t) * (island + .9), ground + 3.3 + Math.sin(t * 2) * .3, Math.sin(t) * (island + .2));
  function update(time, dt, reduced) {
    const t = reduced ? 1.1 : time, pulse = .5 + .5 * Math.sin(t * 3.1);
    lightsA.material.opacity = .45 + .55 * pulse; lightsB.material.opacity = 1 - .55 * pulse;
    star.material.opacity = .6 + .35 * Math.sin(t * 2.2); nose.material.opacity = .65 + .35 * Math.sin(t * 6);
    if (!reduced) {
      for (let i = 0; i < flakes; i++) { const k = i * 3; xyz[k + 1] -= speed[i] * dt; xyz[k] += Math.sin(time * .8 + i) * dt * .1; if (xyz[k + 1] < -2) { xyz[k + 1] = 7.5; xyz[k] = -9 + rand() * 18; } }
      snowAttr.needsUpdate = true;
    }
    const phase = -t * .26; orbit(phase, at); orbit(phase - .02, ahead);
    sleigh.position.copy(at); sleigh.rotation.y = Math.atan2(ahead.x - at.x, ahead.z - at.z); sleigh.rotation.z = Math.sin(t * 1.7) * .06;
  }
  function dispose() {
    for (const o of [static_, body, lightsA, lightsB, star, snow, nose]) { o.geometry.dispose(); o.material.dispose(); }
    glow.dispose(); scene.remove(static_, lightsA, lightsB, star, snow, sleigh);
  }
  return {update, dispose};
}
