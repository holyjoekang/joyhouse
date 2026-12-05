import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

// 12월의 3D 마을: 거리마다 여러 모양의 크리스마스 트리·눈사람·선물·지팡이사탕·꼬마전구, 그리고 내리는 눈.
// 배치는 content/christmas-3d.json(거리 선·구역)에서 읽는다. 모든 장식은 종류별 InstancedMesh 하나,
// 전구와 눈은 Points 하나씩이라 장식이 수백 개여도 그리기 호출은 열 몇 번뿐이다. 눈은 셰이더가 떨어뜨려 CPU를 쓰지 않는다.

export function christmasOn(season) {
  const q = new URLSearchParams(location.search).get('season');
  if (q) return q === 'christmas';
  const months = (season?.themes || []).find(t => t.id === 'christmas')?.months || [12];
  return months.includes(new Date().getMonth() + 1);
}

const C = { green: 0x3f9a5c, deep: 0x2e7a4c, spruce: 0x3a7a78, snow: 0xf4f8ff, trunk: 0x6b4a2f, gold: 0xffd45c, red: 0xd8323c, blue: 0x3d7bd9, silver: 0xdfe6ef, orange: 0xff8a2a, black: 0x222222 };

function paint(geo, hex) {
  geo = geo.index ? geo.toNonIndexed() : geo;
  const c = new THREE.Color(hex), n = geo.attributes.position.count, a = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { a[i * 3] = c.r; a[i * 3 + 1] = c.g; a[i * 3 + 2] = c.b; }
  geo.setAttribute('color', new THREE.BufferAttribute(a, 3));
  for (const k of Object.keys(geo.attributes)) if (!['position', 'normal', 'color'].includes(k)) geo.deleteAttribute(k);
  return geo;
}
const at = (geo, x, y, z, s = 1) => { geo.scale(s, s, s); geo.translate(x, y, z); return geo; };
const cone = (r, h, y, hex, seg = 9) => paint(at(new THREE.ConeGeometry(r, h, seg), 0, y, 0), hex);
const ball = (r, x, y, z, hex) => paint(at(new THREE.IcosahedronGeometry(r, 0), x, y, z), hex);
const box = (w, h, d, x, y, z, hex) => paint(at(new THREE.BoxGeometry(w, h, d), x, y, z), hex);

function star(y, s, hex = C.gold) {
  const sh = new THREE.Shape();
  for (let i = 0; i < 10; i++) { const r = i % 2 ? 0.42 : 1, a = Math.PI / 2 + i * Math.PI / 5; i ? sh.lineTo(Math.cos(a) * r, Math.sin(a) * r) : sh.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  const g = new THREE.ExtrudeGeometry(sh, { depth: 0.25, bevelEnabled: false }); g.translate(0, 0, -0.125);
  return paint(at(g, 0, y, 0, s), hex);
}
// 트리 겉면에 장식 공을 나선으로 붙인다
function baubles(tiers, colors, n, seed) {
  const out = []; let s = seed;
  const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < n; i++) {
    const t = (i + 0.5) / n, [r0, h0, y0] = tiers[Math.min(tiers.length - 1, Math.floor(t * tiers.length))];
    const k = 0.25 + rnd() * 0.6, y = y0 - h0 / 2 + h0 * k, rr = r0 * (1 - k) + 0.05, a = i * 2.39996 + rnd();
    out.push(ball(0.13 + rnd() * 0.06, Math.cos(a) * rr, y, Math.sin(a) * rr, colors[i % colors.length]));
  }
  return out;
}
function fir({ tiers, color, cap, colors, trunk = 0.9, topper = 'star', n = 14, seed = 7 }) {
  const parts = [paint(at(new THREE.CylinderGeometry(0.22, 0.3, trunk, 6), 0, trunk / 2, 0), C.trunk)];
  for (const [r, h, y] of tiers) {
    parts.push(cone(r, h, y, color));
    if (cap) parts.push(cone(r * 0.62, h * 0.42, y + h * 0.3 - 0.02, cap));   // 가지 끝에 얹힌 눈
  }
  parts.push(...baubles(tiers, colors, n, seed));
  const top = tiers.at(-1), ty = top[2] + top[1] / 2 + 0.25;
  if (topper === 'star') parts.push(star(ty, 0.38));
  else parts.push(ball(0.22, 0, ty, 0, C.gold));
  return mergeGeometries(parts);
}
const tiersOf = (h, w, k = 3) => Array.from({ length: k }, (_, i) => { const f = i / k; return [w * (1 - f * 0.62), h / k * 1.35, 0.9 + h * (f + 0.5 / k)]; });

const KINDS = {
  classic: () => fir({ tiers: tiersOf(4.2, 1.9), color: C.green, colors: [C.red, C.gold, C.blue], seed: 3 }),
  snowy: () => fir({ tiers: tiersOf(4.6, 2.0, 4), color: C.deep, cap: C.snow, colors: [C.red, C.silver], seed: 11 }),
  spruce: () => fir({ tiers: tiersOf(6.2, 1.5, 5), color: C.spruce, cap: C.snow, colors: [C.gold, C.blue], n: 18, seed: 19, topper: 'ball' }),
  silver: () => fir({ tiers: tiersOf(3.8, 1.7), color: 0xe6eef6, colors: [C.red, C.red, C.gold], seed: 29 }),
  giant: () => fir({ tiers: tiersOf(11, 4.4, 5), color: C.green, cap: C.snow, colors: [C.red, C.gold, C.blue, C.silver], n: 46, seed: 41, trunk: 1.4 }),
  snowman: () => mergeGeometries([
    ball(0.7, 0, 0.6, 0, C.snow), ball(0.5, 0, 1.55, 0, C.snow), ball(0.34, 0, 2.25, 0, C.snow),
    paint(at(new THREE.ConeGeometry(0.07, 0.36, 6).rotateX(Math.PI / 2), 0, 2.25, 0.46), C.orange),
    box(0.62, 0.06, 0.62, 0, 2.52, 0, C.black), box(0.4, 0.4, 0.4, 0, 2.74, 0, C.black),
    paint(at(new THREE.TorusGeometry(0.4, 0.08, 5, 12).rotateX(Math.PI / 2), 0, 1.9, 0), C.red),
    ball(0.05, -0.12, 2.36, 0.3, C.black), ball(0.05, 0.12, 2.36, 0.3, C.black),
  ].map(g => g)),
  gifts: () => mergeGeometries([
    box(0.7, 0.55, 0.7, 0, 0.275, 0, C.red), box(0.74, 0.08, 0.16, 0, 0.56, 0, C.gold), box(0.16, 0.08, 0.74, 0, 0.56, 0, C.gold),
    box(0.5, 0.42, 0.5, 0.72, 0.21, 0.2, C.blue), box(0.12, 0.44, 0.54, 0.72, 0.21, 0.2, C.silver),
    box(0.42, 0.36, 0.42, 0.25, 0.18, 0.75, 0x2f9a5a), box(0.46, 0.06, 0.1, 0.25, 0.37, 0.75, C.red),
  ]),
  cane: () => {
    const curve = new THREE.CurvePath();
    curve.add(new THREE.LineCurve3(new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 1.4, 0)));
    curve.add(new THREE.QuadraticBezierCurve3(new THREE.Vector3(0, 1.4, 0), new THREE.Vector3(0, 1.85, 0.25), new THREE.Vector3(0, 1.6, 0.48)));
    const tube = new THREE.TubeGeometry(curve, 24, 0.07, 6).toNonIndexed(), p = tube.attributes.position, col = new Float32Array(p.count * 3);
    const red = new THREE.Color(C.red), white = new THREE.Color(C.snow);
    for (let i = 0; i < p.count; i++) { const c = Math.floor((p.getY(i) + p.getZ(i)) * 5) % 2 ? red : white; col.set([c.r, c.g, c.b], i * 3); }
    tube.setAttribute('color', new THREE.BufferAttribute(col, 3)); tube.deleteAttribute('uv');
    return tube;
  },
  drift: () => paint(new THREE.SphereGeometry(1, 10, 5, 0, Math.PI * 2, 0, Math.PI / 2).scale(1.6, 0.35, 1.1), C.snow),
};

function glowTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.25, 'rgba(255,255,255,.8)'); r.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = r; g.fillRect(0, 0, 64, 64);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

function lightPoints(pos, col, tex) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  g.setAttribute('phase', new THREE.Float32BufferAttribute(pos.filter((_, i) => i % 3 === 0).map((x, i) => (x * 7.31 + i * 1.7) % 6.28), 1));
  const m = new THREE.ShaderMaterial({
    uniforms: { map: { value: tex }, time: { value: 0 }, night: { value: 1 }, scale: { value: 300 } },
    vertexShader: `attribute float phase; attribute vec3 color; varying vec3 vC; uniform float time, scale, night;
      void main(){ vec4 mv = modelViewMatrix * vec4(position,1.); float tw = .55 + .45 * sin(time * 2.2 + phase);
        vC = color * (.6 + .9 * night) * (.55 + .6 * tw); gl_PointSize = clamp(scale * .26 / -mv.z, 1.5, 22.); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform sampler2D map; varying vec3 vC; void main(){ vec4 t = texture2D(map, gl_PointCoord); if (t.a < .02) discard; gl_FragColor = vec4(vC * t.a, t.a); }`,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false,
  });
  const p = new THREE.Points(g, m); p.frustumCulled = false; return p;
}

// 카메라를 따라다니는 상자 안에서, 셰이더가 시간만으로 눈을 떨어뜨린다 (함박눈·가랑눈 두 겹)
function snowfall(tex, count, size, speed, box) {
  const pos = new Float32Array(count * 3), seed = new Float32Array(count);
  for (let i = 0; i < count; i++) { pos.set([Math.random() * box, Math.random() * box * 0.45, Math.random() * box], i * 3); seed[i] = Math.random(); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('seed', new THREE.BufferAttribute(seed, 1));
  const m = new THREE.ShaderMaterial({
    uniforms: { map: { value: tex }, time: { value: 0 }, origin: { value: new THREE.Vector3() }, box: { value: box }, size: { value: size }, speed: { value: speed }, scale: { value: 300 } },
    vertexShader: `attribute float seed; uniform float time, box, size, speed, scale; uniform vec3 origin; varying float vA;
      void main(){ float h = box * .45; vec3 p = position;
        p.y = mod(p.y - time * speed * (.7 + seed * .6), h);
        p.x += sin(time * .7 + seed * 40.) * 1.2; p.z += cos(time * .5 + seed * 30.) * 1.2;
        p.xz = mod(p.xz - origin.xz + box * .5, box) + origin.xz - box * .5; p.y += origin.y - h * .35;
        vec4 mv = modelViewMatrix * vec4(p, 1.); vA = smoothstep(box * .5, box * .2, length(mv.xyz));
        gl_PointSize = clamp(scale * size / -mv.z, 1., 18.); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform sampler2D map; varying float vA; void main(){ float a = texture2D(map, gl_PointCoord).a * vA * .9; if (a < .02) discard; gl_FragColor = vec4(vec3(1.), a); }`,
    transparent: true, depthWrite: false, fog: false,
  });
  const p = new THREE.Points(g, m); p.frustumCulled = false; p.renderOrder = 5; return p;
}

export function createChristmas(scene, cfg, { ground, collider, paths = {}, phone = false }) {
  const tex = glowTexture(), group = new THREE.Group(); group.name = 'christmas';
  scene.add(group);
  const mat = new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0x1c2420 });
  const geos = Object.fromEntries(Object.entries(KINDS).map(([k, f]) => [k, f()]));
  const placed = { classic: [], snowy: [], spruce: [], silver: [], giant: [], snowman: [], gifts: [], cane: [], drift: [] };
  const taken = [];
  let meshes = [], bulbs = null, seed = 9;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const water = (paths.stream || []).map(([x, z]) => [x, z]);
  const wet = (x, z) => water.some(([a, b]) => (a - x) ** 2 + (b - z) ** 2 < 30);
  function free(x, z, gap) {
    const p = collider.resolve({ x, z });
    if (Math.abs(p.x - x) > 0.01 || Math.abs(p.z - z) > 0.01) return false;
    if (wet(x, z)) return false;
    return !taken.some(([a, b, g]) => (a - x) ** 2 + (b - z) ** 2 < Math.max(g, gap) ** 2);
  }
  function put(kind, x, z, gap = 2.6, s = 1) {
    if (!free(x, z, gap)) return false;
    taken.push([x, z, gap]);
    placed[kind].push([x, ground(x, z) - 0.02, z, rnd() * Math.PI * 2, s * (0.85 + rnd() * 0.3)]);
    return true;
  }
  const TREES = cfg.trees || ['classic', 'snowy', 'spruce', 'silver'];
  let ti = 0;
  function tree(x, z) {
    const kind = TREES[ti++ % TREES.length];
    if (!put(kind, x, z, kind === 'spruce' ? 2.4 : 2.8)) return;
    const r = rnd();
    if (r < 0.35) put('gifts', x + 1.6, z + 0.6, 1.2, 0.9);
    else if (r < 0.5) put('drift', x - 1.4, z + 1.2, 1.6);
  }
  // 거리 선을 따라 양옆에
  function street(pts, offs, every, extra) {
    for (let i = 0; i < pts.length - 1; i++) {
      const [ax, az] = pts[i], [bx, bz] = pts[i + 1], len = Math.hypot(bx - ax, bz - az), nx = -(bz - az) / len, nz = (bx - ax) / len;
      for (let d = i ? 0 : every / 2; d < len; d += every) {
        const x = ax + (bx - ax) * d / len, z = az + (bz - az) * d / len;
        offs.forEach((o, k) => {
          tree(x + nx * o, z + nz * o);
          if (extra) put('cane', x + nx * (o - Math.sign(o) * 0.9) + (bx - ax) / len * every / 2, z + nz * (o - Math.sign(o) * 0.9) + (bz - az) / len * every / 2, 1, 1);
        });
      }
    }
  }
  // 구역 둘레를 안쪽으로 조금 들여서
  function area(bx, every = cfg.areaEvery || 10, inset = 2.2) {
    const x0 = Math.min(bx[0], bx[2]) + inset, x1 = Math.max(bx[0], bx[2]) - inset, z0 = Math.min(bx[1], bx[3]) + inset, z1 = Math.max(bx[1], bx[3]) - inset;
    const ring = [[x0, z0], [x1, z0], [x1, z1], [x0, z1], [x0, z0]];
    for (let i = 0; i < 4; i++) {
      const [ax, az] = ring[i], [cx, cz] = ring[i + 1], len = Math.hypot(cx - ax, cz - az);
      for (let d = every / 2; d < len; d += every) tree(ax + (cx - ax) * d / len, az + (cz - az) * d / len);
    }
    const mx = (x0 + x1) / 2, mz = (z0 + z1) / 2;
    put('snowman', x0 + 3, z0 + 3, 2) || put('snowman', x1 - 3, z1 - 3, 2);
    for (let k = 0; k < 6; k++) put('drift', mx + (rnd() - 0.5) * (x1 - x0) * 0.8, mz + (rnd() - 0.5) * (z1 - z0) * 0.8, 3);
  }

  function rebuild() {
    meshes.forEach(m => { group.remove(m); m.dispose(); });
    meshes = [];
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3();
    const lp = [], lc = [], palette = [0xffd27a, 0xff5a5a, 0x7fd0ff, 0x9dff8a, 0xffffff].map(h => new THREE.Color(h));
    for (const [kind, list] of Object.entries(placed)) {
      if (!list.length) continue;
      const im = new THREE.InstancedMesh(geos[kind], mat, list.length);
      list.forEach(([x, y, z, r, k], i) => {
        im.setMatrixAt(i, m4.compose(v.set(x, y, z), q.setFromEuler(e.set(0, r, 0)), s.setScalar(k)));
        if (!['classic', 'snowy', 'spruce', 'silver', 'giant'].includes(kind)) return;
        // 꼬마전구: 트리를 감아 오르는 나선
        const H = kind === 'giant' ? 11 : kind === 'spruce' ? 6.2 : 4.2, W = kind === 'giant' ? 4.4 : kind === 'spruce' ? 1.5 : 1.9, n = kind === 'giant' ? 90 : phone ? 12 : 22;
        for (let j = 0; j < n; j++) {
          const t = j / n, a = t * Math.PI * 2 * (kind === 'giant' ? 7 : 4) + r, rr = (W * (1 - t * 0.85) + 0.12) * k;
          lp.push(x + Math.cos(a) * rr, y + (0.9 + H * t * 1.05) * k, z + Math.sin(a) * rr);
          const c = palette[(j + i) % palette.length]; lc.push(c.r, c.g, c.b);
        }
      });
      im.instanceMatrix.needsUpdate = true; im.computeBoundingSphere();
      im.castShadow = !phone && ['giant', 'snowman'].includes(kind);
      group.add(im); meshes.push(im);
    }
    // 정문 길(잔디길) 가로등 사이 꽃줄 전구
    for (const [[ax, az], [bx, bz], h] of cfg.garlands || []) {
      for (let j = 0; j <= 24; j++) {
        const t = j / 24, x = ax + (bx - ax) * t, z = az + (bz - az) * t, y = ground(x, z) + h - Math.sin(t * Math.PI) * 0.7;
        lp.push(x, y, z); const c = palette[j % palette.length]; lc.push(c.r, c.g, c.b);
      }
    }
    if (bulbs) { group.remove(bulbs); bulbs.geometry.dispose(); }
    bulbs = lightPoints(lp, lc, tex); group.add(bulbs);
  }

  // 배치: 큰 트리 → 거리 → 구역 둘레. 이미 자리 잡은 곳과 벽·건물은 피한다
  for (const [x, z] of cfg.giants || []) put('giant', x, z, 6, 1);
  for (const [x, z] of cfg.snowmen || []) put('snowman', x, z, 1.8);
  for (const st of cfg.streets || []) {
    const pts = st.pts || paths[st.from];
    if (pts) street(pts, st.off || [-4, 4], st.every || 7, st.canes);
  }
  const boxes = cfg.boxes || {};
  for (const id of cfg.areas || []) if (boxes[id]) area(boxes[id]);
  rebuild();

  const flakes = [snowfall(tex, phone ? 900 : 2600, 0.09, 1.6, 90), snowfall(tex, phone ? 300 : 900, 0.2, 2.4, 50)];
  flakes.forEach(f => group.add(f));
  const cam = new THREE.Vector3();
  let t = 0;
  return {
    group,
    // 늦게 지어지는 구역(정원·올림픽공원)은 지어진 뒤 둘레를 꾸민다
    decorate(id, ground2) { if (!boxes[id]) return; const g0 = ground; if (ground2) ground = ground2; area(boxes[id]); ground = g0; rebuild(); },
    resize(h) { [...flakes, bulbs].forEach(p => p && (p.material.uniforms.scale.value = h)); },
    update(dt, camera, night = 1) {
      t += dt; camera.getWorldPosition(cam);
      for (const f of flakes) { f.material.uniforms.time.value = t; f.material.uniforms.origin.value.copy(cam); }
      if (bulbs) { bulbs.material.uniforms.time.value = t; bulbs.material.uniforms.night.value = night; }
    },
  };
}
