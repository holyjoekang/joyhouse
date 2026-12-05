// Tori's tour: a floating island per menu, each with its own world (see THEMES).
// Tori walks the path, stops beside each pavilion and introduces it. Built like the home garden:
// a painted sky backdrop, flat-coloured low-poly forms and a few moving lights.
import * as THREE from "../three-r180/three.module.min.js";
import {makeTori} from "./garden-model.js";
import {wireHover} from "./scene-hover.js";

const joints = {frontL:[-.14,.24,.16],frontR:[.14,.24,.16],backL:[-.14,.24,-.17],backR:[.14,.24,-.17],tail:[0,.36,-.257]};
const ISLAND = 5.4, STATION_R = 3.75, PATH_R = 2.45, DOG = 2.1, WALK = 1.7, DWELL = 5.2;
const BESIDE = .72; // Tori stops beside a pavilion, not behind it, so the camera always sees her.

const THEMES = {
  moon: { // 달맞이 뜰: moonlit hanok garden
    sky: [[0,"#0e1f3a"],[.35,"#2c4868"],[.6,"#7c7596"],[.72,"#c99c95"],[.86,"#7d93a2"],[1,"#2d475f"]],
    moon: {x:.8, y:.2, color:"#ffecbf", halo:"rgba(255,218,164,.45)"}, stars: 140,
    hills: [["#8e86a0",.72],["#6f8094",.78],["#4f6e80",.86]],
    ground:"#5f7d62", edge:"#3c4a3f", path:"#cfc5a8", trees:["#355c4a","#2f5242","#45684f"], treeShape:"pine",
    light:{sky:"#a9c0e8", ground:"#3a4a3a", hemi:1.25, sun:"#ffe2b0", sunI:.9}, glowWindows:true,
    center:"moongate", motes:{kind:"float", color:"#ffe39a", count:30, size:9}
  },
  star: { // 별빛 관측소: deep night observatory
    sky: [[0,"#05081e"],[.4,"#161b4a"],[.68,"#3a2c6a"],[.8,"#2f4f74"],[1,"#11203a"]],
    aurora: true, stars: 320,
    hills: [["#2a2f5c",.78],["#1d2747",.86]],
    ground:"#3e5a6a", edge:"#24323c", path:"#6fd6d2", pathGlow:true, trees:["#2a4c58","#27424f","#345a66"], treeShape:"pine",
    light:{sky:"#8fa6ff", ground:"#283048", hemi:1.1, sun:"#c9d6ff", sunI:.7}, glowWindows:true,
    center:"observatory", motes:{kind:"rise", color:"#9ff4ff", count:46, size:7}
  },
  sunset: { // 노을 공방 마을: golden-hour workshops
    sky: [[0,"#2b2250"],[.3,"#7c4468"],[.55,"#df7d57"],[.7,"#f6b877"],[.82,"#f7d49a"],[1,"#7a4d55"]],
    sun: {x:.25, y:.62, color:"#ffd27a"}, stars: 20,
    hills: [["#b0606a",.74],["#8a4a5c",.8],["#5d3a50",.88]],
    ground:"#b89a5e", edge:"#6d4f36", path:"#efd8a6", trees:["#7f8f4a","#a0863d","#6f7d3e"], treeShape:"round",
    light:{sky:"#ffd2a8", ground:"#6d4a3a", hemi:1.5, sun:"#ffb070", sunI:1.6}, glowWindows:false, chimneys:true,
    center:"windmill", motes:{kind:"rise", color:"#f3e6d6", count:26, size:12, smoke:true}
  },
  water: { // 물빛 교실: morning lake islands
    sky: [[0,"#8cc5da"],[.42,"#cfe6e8"],[.66,"#f6dfc6"],[.8,"#bcd9dc"],[1,"#7fb3c4"]],
    sun: {x:.82, y:.22, color:"#fff6dc"}, stars: 0,
    hills: [["#a9c8cf",.74],["#86b2bd",.82]],
    ground:"#6fb3c8", edge:"#4f8ea3", water:true, path:"#b9875a", trees:["#6fa776","#5c9667","#7cb184"], treeShape:"willow",
    light:{sky:"#ffffff", ground:"#6aa0b0", hemi:1.7, sun:"#fff1d6", sunI:1.4}, glowWindows:false,
    center:"book", motes:{kind:"drift", color:"#ffffff", count:24, size:16}
  },
  dusk: { // 달맞이 문 나루: travel at dusk
    sky: [[0,"#141c3c"],[.38,"#2f3f78"],[.6,"#7a5a8f"],[.74,"#e08a6a"],[.87,"#5f6f99"],[1,"#20304f"]],
    moon: {x:.2, y:.22, color:"#ffe7c0", halo:"rgba(255,214,170,.4)"}, stars: 90,
    hills: [["#7c6a92",.74],["#5a6588",.8],["#3c4d6c",.88]],
    ground:"#6b8a7a", edge:"#3e4f52", path:"#d8c4a0", trees:["#3d6656","#4a7461","#2f5547"], treeShape:"pine",
    light:{sky:"#b9c4ff", ground:"#3a4050", hemi:1.3, sun:"#ffc89a", sunI:1}, glowWindows:true,
    center:"moongate", motes:{kind:"float", color:"#ffd9a0", count:28, size:9}
  },
  dawn: { // 새벽 기도 뜰: faith and family at dawn
    sky: [[0,"#3b4a7a"],[.35,"#8a8fc0"],[.58,"#f0c6c0"],[.74,"#fde2b8"],[.88,"#c9d6c8"],[1,"#7d9a94"]],
    sun: {x:.7, y:.6, color:"#fff0c8"}, stars: 12,
    hills: [["#a9a8c8",.74],["#8fa2b0",.8],["#6f8a88",.88]],
    ground:"#8fae86", edge:"#5b6e55", path:"#efe3c6", trees:["#7fa36d","#9cb87a","#6e9363"], treeShape:"round",
    light:{sky:"#fff4e0", ground:"#6a7a60", hemi:1.6, sun:"#fff0d0", sunI:1.3}, glowWindows:false,
    center:"book", motes:{kind:"drift", color:"#ffffff", count:22, size:14}
  },
  autumn: { // 단풍 서재: autumn library garden
    sky: [[0,"#33223d"],[.35,"#7d4352"],[.6,"#d47f57"],[.75,"#f0b77e"],[.88,"#c98b6a"],[1,"#4f3432"]],
    moon: {x:.78, y:.24, color:"#ffe0b0", halo:"rgba(255,200,150,.35)"}, stars: 50,
    hills: [["#9a5a55",.74],["#7a4a4a",.81],["#583a3d",.88]],
    ground:"#a4865a", edge:"#5c4130", path:"#e8d3a8", trees:["#c8462c","#e0812e","#e9b23c","#b7392f"], treeShape:"round",
    light:{sky:"#ffd9b0", ground:"#5a4034", hemi:1.4, sun:"#ffbf86", sunI:1.2}, glowWindows:true,
    center:"books", motes:{kind:"fall", color:"#e9772f", count:40, size:10}
  }
};

function painter(scene, theme) {
  const canvas = document.createElement("canvas");
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace; texture.generateMipmaps = false; texture.minFilter = THREE.LinearFilter;
  scene.background = texture;
  return function paint(width, height) {
    const k = Math.min(1, 1400 / Math.max(width, height));
    canvas.width = Math.max(1, Math.round(width * k)); canvas.height = Math.max(1, Math.round(height * k));
    const w = canvas.width, h = canvas.height, ctx = canvas.getContext("2d");
    let seed = 4242; const rnd = () => (seed = (Math.imul(1664525, seed) + 1013904223) >>> 0) / 4294967296;
    const g = ctx.createLinearGradient(0, 0, 0, h);
    for (const [at, c] of theme.sky) g.addColorStop(at, c);
    ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
    if (theme.aurora) {
      for (let band = 0; band < 3; band++) {
        ctx.beginPath();
        for (let i = 0; i <= 60; i++) { const u = i / 60; ctx.lineTo(u * w, h * (.22 + band * .06 + Math.sin(u * 7 + band) * .05)); }
        ctx.lineWidth = h * .06; ctx.strokeStyle = ["#46f0c455", "#6f8dff3d", "#b26bff30"][band];
        ctx.filter = "blur(" + Math.round(h * .02) + "px)"; ctx.stroke(); ctx.filter = "none";
      }
    }
    for (let i = 0; i < theme.stars; i++) {
      const x = rnd() * w, y = rnd() * h * .62, r = .3 + rnd() * 1.2;
      ctx.globalAlpha = .25 + .65 * rnd(); ctx.fillStyle = i % 5 ? "#fff3d8" : "#a8e9ec";
      ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
      if (i % 23 === 0) { ctx.fillRect(x - r * 3, y - .45, r * 6, .9); ctx.fillRect(x - .45, y - r * 3, .9, r * 6); }
    }
    ctx.globalAlpha = 1;
    const orb = theme.moon || theme.sun;
    if (orb) {
      const mx = w * orb.x, my = h * orb.y, r = Math.min(w, h) * (theme.sun ? .07 : .05);
      const halo = ctx.createRadialGradient(mx, my, r * .7, mx, my, r * 5);
      halo.addColorStop(0, orb.halo || "rgba(255,236,190,.55)"); halo.addColorStop(1, "rgba(255,236,190,0)");
      ctx.fillStyle = halo; ctx.fillRect(mx - 5 * r, my - 5 * r, 10 * r, 10 * r);
      ctx.fillStyle = orb.color; ctx.beginPath(); ctx.arc(mx, my, r, 0, Math.PI * 2); ctx.fill();
    }
    for (const [color, level] of theme.hills) {
      ctx.beginPath(); ctx.moveTo(0, h);
      const phase = rnd() * 6;
      for (let i = 0; i <= 90; i++) {
        const u = i / 90, ridge = Math.sin(u * 9 + phase) * .45 + Math.sin(u * 21 + phase * 2) * .25 + rnd() * .08;
        ctx.lineTo(u * w, (level + ridge * .07) * h);
      }
      ctx.lineTo(w, h); ctx.closePath(); ctx.fillStyle = color; ctx.fill();
    }
    texture.needsUpdate = true;
  };
}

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

function makeToriFigure(extra = []) {
  const root = new THREE.Group(), parts = {}, zones = new Map();
  for (const f of [...makeTori(), ...extra]) { if (!zones.has(f.zone)) zones.set(f.zone, []); zones.get(f.zone).push(f); }
  root.scale.setScalar(DOG);
  for (const name of ["", ...Object.keys(joints)]) {
    const pivot = joints[name] || [0, 0, 0];
    const mesh = batch(zones.get(name) || []);
    mesh.geometry.translate(-pivot[0], -pivot[1], -pivot[2]);
    mesh.position.fromArray(pivot);
    root.add(mesh); parts[name] = mesh;
  }
  return {root, parts};
}

const lambert = hex => new THREE.MeshLambertMaterial({color: hex});
const basic = (hex, extra = {}) => new THREE.MeshBasicMaterial({color: hex, ...extra});
const darker = (hex, k) => new THREE.Color(hex).multiplyScalar(k);
function box(w, h, d, mat, x = 0, y = 0, z = 0) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); return m; }

// A small hanok-style pavilion: stone plinth, posts, coloured walls, flared roof, glowing windows at night.
function pavilion(color, theme) {
  const g = new THREE.Group();
  if (theme.water) { // each classroom sits on its own islet
    const islet = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.15, .24, 20), lambert("#9cc28a"));
    islet.position.y = .02; g.add(islet);
  }
  g.add(box(1.45, .22, 1.2, lambert("#d8cfbd"), 0, .11 + (theme.water ? .12 : 0), 0));
  const lift = theme.water ? .12 : 0;
  for (const [x, z] of [[-.6, -.48], [.6, -.48], [-.6, .48], [.6, .48]]) g.add(box(.09, .8, .09, lambert("#6b4a33"), x, .62 + lift, z));
  g.add(box(1.08, .7, .86, lambert(color), 0, .6 + lift, 0));
  const win = theme.glowWindows ? basic("#ffd88a") : lambert("#f4ecd8");
  g.add(box(.34, .3, .03, win, -.27, .66 + lift, .44), box(.34, .3, .03, win, .27, .66 + lift, .44));
  g.add(box(.3, .46, .04, lambert("#3b2f28"), 0, .48 + lift, -.44));
  const roofColor = darker(color, .5);
  g.add(box(1.62, .08, 1.34, new THREE.MeshLambertMaterial({color: roofColor}), 0, 1.04 + lift, 0));
  const roof = new THREE.Mesh(new THREE.ConeGeometry(1.1, .62, 4, 1), new THREE.MeshLambertMaterial({color: roofColor}));
  roof.rotation.y = Math.PI / 4; roof.scale.set(1.05, 1, .82); roof.position.y = 1.38 + lift;
  g.add(roof, box(.62, .08, .08, lambert("#2a2f30"), 0, 1.7 + lift, 0));
  if (theme.chimneys) {
    g.add(box(.16, .42, .16, lambert("#8d5a43"), .35, 1.5, -.1));
    g.userData.chimney = new THREE.Vector3(.35, 1.75, -.1);
  }
  return g;
}

function tree(theme, x, z, i) {
  const g = new THREE.Group();
  const colour = theme.trees[i % theme.trees.length], h = .85 + (i % 3) * .2;
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(.06, .09, .4, 6), lambert("#6b4b34"));
  trunk.position.y = .2; g.add(trunk);
  let crown;
  if (theme.treeShape === "pine") {
    crown = new THREE.Mesh(new THREE.ConeGeometry(.38 * h, 1.05 * h, 7), lambert(colour)); crown.position.y = .4 + .5 * h;
  } else if (theme.treeShape === "willow") {
    crown = new THREE.Mesh(new THREE.SphereGeometry(.42 * h, 8, 6), lambert(colour)); crown.scale.y = 1.25; crown.position.y = .45 + .4 * h;
  } else {
    crown = new THREE.Mesh(new THREE.IcosahedronGeometry(.44 * h, 0), lambert(colour)); crown.position.y = .45 + .38 * h;
  }
  g.add(crown); g.position.set(x, theme.water ? .12 : 0, z);
  if (theme.water) { const islet = new THREE.Mesh(new THREE.CylinderGeometry(.45, .5, .2, 12), lambert("#9cc28a")); islet.position.y = -.08; g.add(islet); }
  return g;
}

// The landmark at the centre of each island gives the place its character.
function landmark(theme, accent) {
  const g = new THREE.Group(), anim = {};
  if (theme.center === "moongate") {
    g.add(box(2.6, .08, 1.0, lambert("#cdbfa4"), 0, .04, 0));
    const ring = new THREE.Mesh(new THREE.TorusGeometry(.78, .17, 10, 32), lambert("#e9e1d0"));
    ring.position.y = 1.02; g.add(ring);
    g.add(box(.5, .22, .3, lambert("#e9e1d0"), -1.0, .3, 0), box(.5, .22, .3, lambert("#e9e1d0"), 1.0, .3, 0));
    for (const x of [-1.2, 1.2]) g.add(box(.14, .5, .14, lambert("#aaa192"), x, .45, .55), box(.26, .2, .26, basic("#ffd88a"), x, .78, .55));
  } else if (theme.center === "observatory") {
    const base = new THREE.Mesh(new THREE.CylinderGeometry(.9, 1.0, .9, 20), lambert("#cfd6e6")); base.position.y = .45; g.add(base);
    const dome = new THREE.Mesh(new THREE.SphereGeometry(.92, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), lambert("#9fb3d8"));
    dome.position.y = .9; g.add(dome);
    const scope = box(.18, .18, 1.1, lambert("#3a4a6a"), 0, 1.45, .35); scope.rotation.x = -.6; g.add(scope);
    g.add(box(.5, .2, .04, basic(accent), 0, .55, .92));
    anim.spin = dome;
  } else if (theme.center === "windmill") {
    const tower = new THREE.Mesh(new THREE.CylinderGeometry(.42, .7, 1.9, 8), lambert("#e7d3b0")); tower.position.y = .95; g.add(tower);
    const cap = new THREE.Mesh(new THREE.ConeGeometry(.55, .5, 8), lambert("#8d4a3a")); cap.position.y = 2.1; g.add(cap);
    const blades = new THREE.Group(); blades.position.set(0, 1.8, .58);
    for (let i = 0; i < 4; i++) { const arm = new THREE.Group(); arm.add(box(.16, 1.3, .03, lambert("#f6ead2"), 0, .65, 0)); arm.rotation.z = i * Math.PI / 2; blades.add(arm); }
    g.add(blades); anim.blades = blades;
  } else if (theme.center === "book") {
    const islet = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.3, .24, 24), lambert("#9cc28a")); islet.position.y = .02; g.add(islet);
    const book = new THREE.Group();
    for (const s of [-1, 1]) { const page = box(.9, .06, 1.2, lambert("#fbf6e9"), s * .46, .5, 0); page.rotation.z = -s * .22; book.add(page); }
    book.add(box(.08, .12, 1.2, lambert("#2f6c7d"), 0, .4, 0));
    g.add(book); anim.float = book;
  } else if (theme.center === "books") {
    const spines = ["#7a3b2e", "#2f5a6b", "#c99a3c", "#5d6b3a", "#8a4a6a"];
    let y = .0;
    spines.forEach((c, i) => { const b = box(1.5 - i * .14, .26, 1.0 - i * .06, lambert(c), (i % 2 ? .08 : -.06), y + .13, 0); b.rotation.y = (i - 2) * .12; g.add(b); y += .26; });
    g.add(box(.08, .6, .08, lambert("#3b3b3b"), .3, y + .3, .1), box(.34, .18, .34, basic("#ffd88a"), .3, y + .66, .1));
  }
  return {group: g, anim};
}

function dotTexture(color) {
  const c = document.createElement("canvas"); c.width = c.height = 32;
  const x = c.getContext("2d"), fade = x.createRadialGradient(16, 16, 0, 16, 16, 16);
  fade.addColorStop(0, "#ffffff"); fade.addColorStop(.3, color); fade.addColorStop(1, "rgba(255,255,255,0)");
  x.fillStyle = fade; x.fillRect(0, 0, 32, 32);
  return new THREE.CanvasTexture(c);
}

// Fireflies (moon), rising star dust (star), chimney smoke (sunset), mist (water), falling leaves (autumn).
function particles(theme, sources) {
  const m = theme.motes, xyz = new Float32Array(m.count * 3), seeds = [];
  let seed = 99; const rnd = () => (seed = (Math.imul(1664525, seed) + 1013904223) >>> 0) / 4294967296;
  for (let i = 0; i < m.count; i++) seeds.push([rnd() * Math.PI * 2, .6 + rnd() * ISLAND * .9, rnd(), rnd()]);
  const geo = new THREE.BufferGeometry(), attr = new THREE.BufferAttribute(xyz, 3);
  geo.setAttribute("position", attr);
  const additive = m.kind === "float" || (m.kind === "rise" && !m.smoke);
  const material = new THREE.PointsMaterial({map: dotTexture(m.color), color: m.color, size: m.size, sizeAttenuation: false, transparent: true, depthWrite: false,
    opacity: m.smoke ? .5 : m.kind === "drift" ? .45 : 1, blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending});
  const points = new THREE.Points(geo, material); points.frustumCulled = false;
  function update(t) {
    for (let i = 0; i < m.count; i++) {
      const [a, r, p, q] = seeds[i];
      let x, y, z;
      if (m.kind === "float") { const b = a + t * .22; x = Math.cos(b) * r; z = Math.sin(b) * r; y = .5 + q * 1.6 + Math.sin(t * 1.1 + i) * .25; }
      else if (m.smoke && sources.length) { const src = sources[i % sources.length], life = (t * .22 + p) % 1; x = src.x + Math.sin(life * 6 + i) * .15 + life * .6; z = src.z; y = src.y + life * 2.2; }
      else if (m.kind === "rise") { const life = (t * .08 + p) % 1; x = Math.cos(a) * r; z = Math.sin(a) * r; y = .2 + life * 4.5; }
      else if (m.kind === "fall") { const life = 1 - (t * .07 + p) % 1, b = a + t * .1; x = Math.cos(b) * r + Math.sin(t * 1.3 + i) * .3; z = Math.sin(b) * r; y = .1 + life * 4.5; }
      else { const b = a + t * .05; x = Math.cos(b) * (r + 1.2); z = Math.sin(b) * (r + 1.2); y = .25 + q * .5; }
      xyz[3 * i] = x; xyz[3 * i + 1] = y; xyz[3 * i + 2] = z;
    }
    attr.needsUpdate = true;
  }
  return {points, update};
}

export function mountTour(section, decor = null) {
  const stage = section.querySelector(".hub-tour-stage");
  const pinLayer = section.querySelector(".hub-tour-pins");
  const caption = section.querySelector(".hub-tour-caption");
  const controls = section.querySelector(".hub-tour-controls");
  const items = [...section.querySelectorAll(".hub-tour-stations li")];
  const theme = THEMES[section.dataset.theme] || THEMES.moon;
  const accent = section.dataset.accent || "#f2c46d";
  section.style.setProperty("--tour-accent", accent);
  const stations = items.map((li, i) => {
    const a = li.querySelector("a");
    return {i, href: a.getAttribute("href"), label: a.querySelector("b").textContent, say: a.querySelector("span").textContent,
      color: li.dataset.color, angle: Math.PI / 2 + .32 + i * 2 * Math.PI / items.length};
  });
  if (!stations.length) return null;

  const renderer = new THREE.WebGLRenderer({antialias: true, powerPreference: "low-power"});
  const scene = new THREE.Scene();
  const paint = painter(scene, theme);
  scene.add(new THREE.HemisphereLight(theme.light.sky, theme.light.ground, theme.light.hemi));
  const sun = new THREE.DirectionalLight(theme.light.sun, theme.light.sunI); sun.position.set(-5, 9, 7); scene.add(sun);

  // Floating island: grass (or lake) top, earthy cliff and a rocky root underneath, like the home garden.
  const top = new THREE.Mesh(new THREE.CylinderGeometry(ISLAND, ISLAND + .1, .3, 48), lambert(theme.ground));
  top.position.y = -.15;
  const cliff = new THREE.Mesh(new THREE.CylinderGeometry(ISLAND + .1, ISLAND - 1.1, .8, 48), lambert(theme.edge));
  cliff.position.y = -.7;
  const rock = new THREE.Mesh(new THREE.ConeGeometry(ISLAND - 1.1, 2.2, 24), lambert(darker(theme.edge, .7)));
  rock.rotation.x = Math.PI; rock.position.y = -2.2;
  scene.add(top, cliff, rock);
  const path = new THREE.Mesh(new THREE.RingGeometry(PATH_R - .36, PATH_R + .36, 64),
    theme.pathGlow ? basic(theme.path, {transparent: true, opacity: .55}) : lambert(theme.path));
  path.rotation.x = -Math.PI / 2; path.position.y = theme.water ? .07 : .012;
  scene.add(path);
  if (theme.water) { // boardwalk planks and lily pads on the lake
    for (let k = 0; k < 44; k++) { const a = k / 44 * Math.PI * 2; const plank = box(.13, .05, .74, lambert("#8a6240"), Math.cos(a) * PATH_R, .1, Math.sin(a) * PATH_R); plank.rotation.y = -a; scene.add(plank); }
    for (let k = 0; k < 10; k++) { const a = k * 2.1, r = 1.6 + (k % 3) * 1.3; const pad = new THREE.Mesh(new THREE.CircleGeometry(.2, 10), lambert("#5e9a5a")); pad.rotation.x = -Math.PI / 2; pad.position.set(Math.cos(a) * r, .02, Math.sin(a) * r); scene.add(pad); }
  }
  const {group: centre, anim} = landmark(theme, accent);
  scene.add(centre);

  const tops = [], chimneys = [], pavs = [];
  stations.forEach((s, i) => {
    const p = pavilion(s.color, theme);
    const x = Math.cos(s.angle) * STATION_R, z = Math.sin(s.angle) * STATION_R;
    p.position.set(x, 0, z); p.rotation.y = Math.atan2(x, z) + Math.PI;
    scene.add(p); pavs.push(p);
    tops.push(new THREE.Vector3(x, 2.35, z));
    p.updateMatrixWorld(true);
    if (p.userData.chimney) chimneys.push(p.localToWorld(p.userData.chimney.clone()));
    const mid = s.angle + Math.PI / stations.length;
    scene.add(tree(theme, Math.cos(mid) * 4.6, Math.sin(mid) * 4.6, i));
    scene.add(tree(theme, Math.cos(mid + .3) * 4.9, Math.sin(mid + .3) * 4.9, i + 1));
  });
  const motes = particles(theme, chimneys);
  scene.add(motes.points);

  const glow = new THREE.Mesh(new THREE.RingGeometry(1.0, 1.24, 48), basic(accent, {transparent: true, opacity: .9, depthWrite: false}));
  glow.rotation.x = -Math.PI / 2; glow.position.y = theme.water ? .16 : .03;
  scene.add(glow);
  const {root: dog, parts} = makeToriFigure(decor?.hat ? decor.hat() : []);
  const shadow = new THREE.Mesh(new THREE.CircleGeometry(.38, 18), basic("#000", {transparent: true, opacity: .18}));
  shadow.rotation.x = -Math.PI / 2;
  scene.add(dog, shadow);
  const festive = decor?.tour ? decor.tour(scene, {stations: stations.map(s => ({x: Math.cos(s.angle) * STATION_R, z: Math.sin(s.angle) * STATION_R, lift: theme.water ? .12 : 0})), ground: theme.water ? .12 : 0, island: ISLAND, pathR: PATH_R, batch}) : null;
  const ground = theme.water ? .12 : 0;

  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, .1, 80);
  camera.position.set(7, 11, 11); camera.lookAt(0, .2, 0); camera.updateMatrixWorld();

  const canvas = renderer.domElement;
  canvas.setAttribute("aria-hidden", "true");
  stage.prepend(canvas);
  // Hover a pavilion or the centre landmark for a card beside it; click to open it.
  const heading = section.querySelector(".hub-tour-heading");
  const hubHref = section.querySelector(".hub-tour-hub")?.getAttribute("href") || (section.dataset.hub ? "#hub-directory" : "#");
  const stationInfo = s => ({key: "s" + s.i, eyebrow: "토리의 안내 " + (s.i + 1) + " / " + stations.length, title: s.label, text: s.say, href: s.href});
  const centreInfo = () => ({key: "centre", eyebrow: heading?.querySelector(".hub-tour-eyebrow")?.textContent || "", title: heading?.querySelector("h2")?.textContent || "",
    text: heading?.querySelector("p:not(.hub-tour-eyebrow)")?.textContent || "", href: hubHref,
    links: stations.slice(0, 3).map(s => ({href: s.href, label: s.label}))});
  const ray = new THREE.Raycaster(), pointer = new THREE.Vector2();
  function pickAt(cx, cy) {
    const r = canvas.getBoundingClientRect();
    pointer.set(2 * (cx - r.left) / r.width - 1, 1 - 2 * (cy - r.top) / r.height);
    ray.setFromCamera(pointer, camera);
    const hit = ray.intersectObjects([...pavs, centre], true)[0];
    let o = hit?.object;
    while (o && !pavs.includes(o) && o !== centre) o = o.parent;
    if (!o) return null;
    return o === centre ? centreInfo() : stationInfo(stations[pavs.indexOf(o)]);
  }
  const hover = wireHover(canvas, stage, pickAt, {onTap: info => { if (info.key[0] === "s") go(+info.key.slice(1), true); }});
  const pins = stations.map(s => {
    const b = document.createElement("a");
    b.className = "hub-tour-pin"; b.tabIndex = -1; b.href = s.href; b.textContent = s.label;
    b.addEventListener("mouseenter", () => hover.card.show(stationInfo(s), b.offsetLeft + b.offsetWidth / 2 + 8, b.offsetTop - b.offsetHeight / 2));
    b.addEventListener("mouseleave", () => hover.card.hide(true));
    pinLayer.append(b);
    return b;
  });
  const announce = document.createElement("span");
  announce.setAttribute("role", "status");
  announce.style.cssText = "position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)";
  section.append(announce);

  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const pauseButton = controls.querySelector('[data-tour="pause"]');
  let paused = reduced.matches, current = 0, target = 0, angle = stations[0].angle + BESIDE, walking = false;
  let wait = DWELL, clock = 0, hop = 0, raf = 0, previous = 0, visible = true, dead = false;
  pauseButton.setAttribute("aria-pressed", String(paused));

  function place() {
    dog.position.set(Math.cos(angle) * PATH_R, ground, Math.sin(angle) * PATH_R);
    shadow.position.set(dog.position.x, ground + .02, dog.position.z);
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
    const link = caption.querySelector(".hub-tour-enter");
    link.href = s.href; link.textContent = s.label + " 들어가기 →";
    items.forEach((li, k) => li.toggleAttribute("data-active", k === i));
    pins.forEach((p, k) => p.toggleAttribute("data-active", k === i));
    glow.position.x = Math.cos(s.angle) * STATION_R; glow.position.z = Math.sin(s.angle) * STATION_R;
    if (userAction) announce.textContent = "토리가 " + s.label + " 앞에 있어요. " + s.say;
  }
  function go(i, userAction) {
    target = (i + stations.length) % stations.length;
    wait = DWELL;
    if (reduced.matches) {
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
      const goal = stations[target].angle + BESIDE, diff = Math.atan2(Math.sin(goal - angle), Math.cos(goal - angle));
      const delta = WALK / PATH_R * dt;
      if (Math.abs(diff) <= delta) { angle = goal; walking = false; current = target; place(); faceStation(); hop = .6; show(current, false); }
      else { const dir = Math.sign(diff); angle += dir * delta; moving = true; place(); dog.rotation.y = Math.atan2(-Math.sin(angle) * dir, Math.cos(angle) * dir); }
    } else if (!paused) {
      wait -= dt;
      if (wait <= 0) go(current + 1, false);
    }
    const t = reduced.matches ? 0 : clock;
    const stride = Math.sin(clock * 14);
    hop = Math.max(0, hop - dt);
    dog.position.y = ground + (moving ? Math.abs(stride) * .08 : 0) + (hop ? Math.abs(Math.sin(hop * Math.PI / .3)) * .22 : 0);
    parts.frontL.rotation.x = parts.backR.rotation.x = moving ? stride * .55 : 0;
    parts.frontR.rotation.x = parts.backL.rotation.x = -parts.frontL.rotation.x;
    parts.tail.rotation.z = Math.sin(clock * (moving || hop ? 16 : 8)) * .6;
    glow.scale.setScalar(1 + .06 * Math.sin(t * 2.4));
    motes.update(t);
    festive?.update(clock, dt, reduced.matches);
    if (anim.blades) anim.blades.rotation.z = -t * .9;
    if (anim.spin) anim.spin.rotation.y = t * .15;
    if (anim.float) anim.float.position.y = Math.sin(t * 1.2) * .06;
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
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5, Math.sqrt(2400000 / (w * h))));
    renderer.setSize(w, h, false);
    paint(w, h);
    const aspect = w / h, wide = w >= 760;
    // Wide: the island sits right of centre, clear of the heading and caption on the left.
    // Narrow: it sits between the heading above and the caption below.
    const halfW = wide ? Math.max(9.4, 5.6 * aspect) : Math.max(6.2, 5.6 * aspect), halfH = halfW / aspect;
    const shiftX = wide ? -halfW * .24 : 0, shiftY = wide ? 0 : -halfH * .12;
    camera.left = -halfW + shiftX; camera.right = halfW + shiftX; camera.top = halfH + shiftY; camera.bottom = -halfH + shiftY;
    camera.updateProjectionMatrix();
    stage.classList.toggle("is-narrow", w < 560);
    placePins();
    renderer.render(scene, camera);
  }
  function frame(now) {
    raf = 0;
    const dt = previous ? Math.min((now - previous) / 1000, .1) : 1 / 30;
    previous = now;
    step(dt);
    renderer.render(scene, camera);
    if (!dead && visible && !document.hidden && (walking || hop > 0 || !reduced.matches)) raf = requestAnimationFrame(frame);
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
    if (dead) return;
    dead = true; halt(); festive?.dispose(); hover.dispose(); sizeObserver.disconnect(); seen.disconnect();
    scene.traverse(o => { if (o.isMesh || o.isPoints) { o.geometry.dispose(); o.material.map?.dispose(); o.material.dispose(); } });
    scene.background?.dispose?.();
    renderer.dispose(); renderer.forceContextLoss(); canvas.remove(); pins.forEach(p => p.remove()); announce.remove();
    section.classList.remove("is-live"); stage.classList.remove("is-live"); controls.hidden = true;
  }

  place(); faceStation(); show(0, false);
  section.classList.add("is-live"); stage.classList.add("is-live"); controls.hidden = false;
  resize(); step(0); renderer.render(scene, camera);
  kick();
  return {destroy, go};
}
