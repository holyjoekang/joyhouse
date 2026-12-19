// The original illustrated tour is opt-in. Only the weather cover follows the calendar.
const root = document.documentElement;
const hero = document.getElementById("season-hero");
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const NS = "http://www.w3.org/2000/svg";

function seeded(seed) {
  return () => { seed = (Math.imul(1664525, seed) + 1013904223) >>> 0; return seed / 4294967296; };
}
const f = n => Math.round(n * 10) / 10;

async function loadThemes() {
  try { const r = await fetch("content/season.json"); if (r.ok) return await r.json(); } catch {}
  return null;
}

function applyCopy(theme) {
  if (!hero || !theme) return;
  const set = (sel, text) => { const el = hero.querySelector(sel); if (el && text) el.textContent = text; };
  set(".hero-eyebrow", theme.eyebrow);
  set("#hero-title", theme.title);
  set(".hero-lede", theme.lede);
  set(".hero-cta span", theme.cta);
  const second = hero.querySelector(".hero-secondary");
  if (second && theme.secondary) { second.href = theme.secondary.href; second.textContent = theme.secondary.label; }
  const label = document.getElementById("garden-label");
  if (label && theme.gardenLabel) label.textContent = theme.gardenLabel;
}

/* ---------- shared sky ---------- */
function stars(rand, count, maxY, cls = "tw") {
  let out = "";
  for (let i = 0; i < count; i++) {
    const x = rand() * 1600, y = rand() * maxY, r = .6 + rand() * 1.6;
    out += `<circle class="${cls}" cx="${f(x)}" cy="${f(y)}" r="${f(r)}" style="animation-delay:${f(rand() * 5)}s"/>`;
  }
  return out;
}

/* ---------- starlight (default months) ---------- */
function hanok(cx, ry) {
  const roof = `M${cx - 250} ${ry + 6} Q${cx - 205} ${ry + 30} ${cx - 150} ${ry + 26} L${cx - 108} ${ry - 48} L${cx + 108} ${ry - 48} L${cx + 150} ${ry + 26} Q${cx + 205} ${ry + 30} ${cx + 250} ${ry + 6} Q${cx + 222} ${ry + 46} ${cx + 150} ${ry + 46} L${cx - 150} ${ry + 46} Q${cx - 222} ${ry + 46} ${cx - 250} ${ry + 6}Z`;
  let windows = "";
  for (let i = 0; i < 4; i++) windows += `<rect x="${cx - 150 + i * 78}" y="${ry + 62}" width="54" height="52" fill="#ffd98a"/><path d="M${cx - 123 + i * 78} ${ry + 62} v52 M${cx - 150 + i * 78} ${ry + 88} h54" stroke="#8a6a44" stroke-width="2"/>`;
  return `<ellipse cx="${cx}" cy="${ry + 90}" rx="300" ry="90" fill="#ffd98a" opacity=".16"/><rect x="${cx - 190}" y="${ry + 128}" width="380" height="26" fill="#2a3a4c"/><rect x="${cx - 170}" y="${ry + 46}" width="340" height="84" fill="#1f2f41"/>${windows}
<path d="${roof}" fill="#1a2838"/><path d="M${cx - 116} ${ry - 50} L${cx + 116} ${ry - 50}" stroke="#2c4056" stroke-width="8" stroke-linecap="round"/>
<g fill="#203347"><rect x="${cx - 336}" y="${ry + 90}" width="12" height="64"/><path d="M${cx - 330} ${ry - 60} l-46 80 h92Z M${cx - 330} ${ry - 20} l-58 90 h116Z M${cx - 330} ${ry + 20} l-70 100 h140Z"/></g>`;
}

function starlightArt() {
  const rand = seeded(1729);
  let ridges = "";
  for (const [level, amp, color, phase] of [[560, 60, "#7d7896", 1.4], [610, 48, "#5f7189", .2], [680, 50, "#47667a", 2.8], [760, 46, "#33506a", 1.8]]) {
    let d = `M0 900 L0 ${level}`;
    for (let i = 0; i <= 64; i++) {
      const u = i / 64, ridge = Math.sin(u * 11 + phase) * .44 + Math.sin(u * 23 + phase * 3) * .27 + Math.sin(u * 39 + phase) * .16;
      d += ` L${f(u * 1600)} ${f(level + ridge * amp)}`;
    }
    ridges += `<path d="${d} L1600 900Z" fill="${color}"/>`;
  }
  let flies = "";
  for (let i = 0; i < 26; i++) flies += `<circle class="fly" cx="${f(200 + rand() * 1300)}" cy="${f(620 + rand() * 240)}" r="${f(2 + rand() * 2.5)}" style="animation-delay:${f(rand() * 6)}s"/>`;
  return `<defs><linearGradient id="sl-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#10223d"/><stop offset=".45" stop-color="#334f70"/><stop offset=".72" stop-color="#887d99"/><stop offset="1" stop-color="#d2a59a"/></linearGradient>
<radialGradient id="sl-halo"><stop offset="0" stop-color="#ffdaa4" stop-opacity=".5"/><stop offset="1" stop-color="#ffdaa4" stop-opacity="0"/></radialGradient></defs>
<rect width="1600" height="900" fill="url(#sl-sky)"/><g class="stars">${stars(rand, 160, 560)}</g>
<circle cx="1240" cy="210" r="230" fill="url(#sl-halo)"/><circle cx="1240" cy="210" r="62" fill="#ffecbf"/>
${ridges}
${hanok(1190, 700)}
<g class="flies">${flies}</g>`;
}

/* ---------- christmas party street ---------- */
const BULBS = ["#ff4d5e", "#ffd166", "#3ddc97", "#5ec8ff", "#ff9f43", "#ff7ad9"];
const WALLS = ["#8c2f39", "#2f5d62", "#c9a26b", "#5b3a6b", "#a8553a", "#35506e", "#6f2f4f", "#3f6b4f"];

function reindeer(x, y, lead) {
  const legs = `<path d="M${x - 14} ${y + 5} l-9 12 M${x - 8} ${y + 6} l-12 8 M${x + 12} ${y + 5} l12 9 M${x + 16} ${y + 4} l9 12" stroke="#6e4329" stroke-width="3.2" stroke-linecap="round"/>`;
  const antler = `<path d="M${x + 25} ${y - 20} q-4 -12 -12 -16 M${x + 21} ${y - 27} l-8 -2 M${x + 29} ${y - 20} q2 -13 10 -17 M${x + 33} ${y - 29} l7 -3" stroke="#e0c08f" stroke-width="2.4" fill="none" stroke-linecap="round"/>`;
  const nose = lead ? `<circle class="rudolph-glow" cx="${x + 40}" cy="${y - 12}" r="12" fill="#ff2d3d" opacity=".35" filter="url(#xm-blur)"/><circle class="rudolph-nose" cx="${x + 40}" cy="${y - 12}" r="4.6" fill="#ff2d3d"/>` : `<circle cx="${x + 39}" cy="${y - 12}" r="2.6" fill="#3a2418"/>`;
  return `<g>${legs}<ellipse cx="${x}" cy="${y}" rx="23" ry="9.5" fill="#8a5a3c"/><path d="M${x + 14} ${y - 4} L${x + 26} ${y - 16} L${x + 31} ${y - 11} L${x + 20} ${y + 2}Z" fill="#8a5a3c"/>
<ellipse cx="${x + 31}" cy="${y - 14}" rx="9.5" ry="6.5" fill="#9a6644"/>${antler}<circle cx="${x + 30}" cy="${y - 16}" r="1.4" fill="#1d120c"/><path d="M${x - 22} ${y - 3} l-6 -4" stroke="#f3e6d3" stroke-width="3" stroke-linecap="round"/>
<path d="M${x - 6} ${y - 8} q8 6 18 0" stroke="#c8102e" stroke-width="3" fill="none"/><circle cx="${x + 3}" cy="${y - 4}" r="2.2" fill="#ffd166"/>${nose}</g>`;
}

function sleighGroup() {
  let dust = "";
  for (let i = 0; i < 18; i++) dust += `<circle cx="${-70 - i * 13}" cy="${f(-6 + Math.sin(i * .9) * 7 + i * 1.4)}" r="${f(2.6 - i * .11)}" fill="#ffe7a3" opacity="${f(.9 - i * .045)}"/>`;
  return `<g class="sleigh-body">${dust}
<path d="M-20 -16 L44 -16 M8 -16 L104 -10 M44 -16 L164 -12" stroke="#ffd166" stroke-width="1.6" fill="none" opacity=".9"/>
${reindeer(100, -6, false)}${reindeer(162, -10, true)}
<ellipse cx="-38" cy="-26" rx="17" ry="14" fill="#9b6b3f"/><rect x="-46" y="-46" width="13" height="12" fill="#3ddc97"/><rect x="-35" y="-50" width="12" height="15" fill="#5ec8ff"/><path d="M-40 -46 v12 M-29 -50 v15" stroke="#ffd166" stroke-width="2"/>
<circle cx="-12" cy="-26" r="13" fill="#d62839"/><circle cx="-6" cy="-40" r="7.5" fill="#f6c9a8"/><path d="M-13 -38 q7 14 14 0 q-3 10 -7 11 q-5 -1 -7 -11Z" fill="#fff"/><path d="M-14 -44 q6 -14 18 -8 l-4 2 q-6 -3 -14 6Z" fill="#d62839"/><circle cx="8" cy="-50" r="3.4" fill="#fff"/><path d="M-14 -45 h17" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/>
<path d="M-2 -30 l14 -10" stroke="#d62839" stroke-width="5" stroke-linecap="round"/><circle cx="13" cy="-41" r="3.2" fill="#fff"/>
<path d="M-58 -26 L-58 -4 Q-56 6 -40 6 L18 6 Q34 6 36 -12 Q38 -24 28 -24 Q24 -14 16 -14 L-34 -14 Q-44 -14 -48 -26Z" fill="#c8102e"/><path d="M-56 -8 Q-54 3 -40 3 L18 3" stroke="#ffd166" stroke-width="2.5" fill="none"/>
<path d="M-64 16 L30 16 Q48 16 46 4" stroke="#ffd166" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M-40 6 v10 M10 6 v10" stroke="#ffd166" stroke-width="2.6"/></g>`;
}

function building(rand, side, s, vp) {
  const base = 600 + 300 * s, hw = 34 + 470 * s, W = (250 + rand() * 60) * s, H = (300 + rand() * 170) * s;
  const edge = side < 0 ? vp - hw - 8 * s : vp + hw + 8 * s;
  const x0 = side < 0 ? edge - W : edge, top = base - H;
  const wall = WALLS[Math.floor(rand() * WALLS.length)];
  let g = `<g><rect x="${f(x0)}" y="${f(top)}" width="${f(W)}" height="${f(H + 4)}" fill="${wall}"/>`;
  // Snow-laden gable or parapet.
  if (rand() < .55) g += `<path d="M${f(x0 - 10 * s)} ${f(top + 2)} L${f(x0 + W / 2)} ${f(top - 70 * s)} L${f(x0 + W + 10 * s)} ${f(top + 2)}Z" fill="${shade(wall, .72)}"/><path d="M${f(x0 - 12 * s)} ${f(top + 3)} L${f(x0 + W / 2)} ${f(top - 72 * s)} L${f(x0 + W + 12 * s)} ${f(top + 3)} L${f(x0 + W + 4 * s)} ${f(top + 10 * s)} L${f(x0 + W / 2)} ${f(top - 58 * s)} L${f(x0 - 4 * s)} ${f(top + 10 * s)}Z" fill="#f4f7fb"/>`;
  else g += `<rect x="${f(x0 - 6 * s)}" y="${f(top - 12 * s)}" width="${f(W + 12 * s)}" height="${f(16 * s)}" fill="#f4f7fb" rx="${f(6 * s)}"/>`;
  const cols = W > 150 * s ? 3 : 2, rows = Math.max(2, Math.floor(H / (95 * s)) - 1);
  const ww = W / cols * .52, wh = 52 * s;
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const cx = x0 + (c + .5) * W / cols, cy = top + 40 * s + r * (wh + 34 * s);
    if (cy + wh > base - 120 * s) continue;
    const lit = rand() < .82;
    g += `<rect x="${f(cx - ww / 2)}" y="${f(cy)}" width="${f(ww)}" height="${f(wh)}" fill="${lit ? "#ffd98a" : "#3b3050"}" ${lit ? 'filter="url(#xm-glow)"' : ""}/>`;
    g += `<path d="M${f(cx)} ${f(cy)} v${f(wh)} M${f(cx - ww / 2)} ${f(cy + wh / 2)} h${f(ww)}" stroke="${shade(wall, .6)}" stroke-width="${f(2.4 * s)}"/>`;
    g += `<rect x="${f(cx - ww / 2 - 4 * s)}" y="${f(cy + wh - 2 * s)}" width="${f(ww + 8 * s)}" height="${f(6 * s)}" rx="${f(3 * s)}" fill="#f4f7fb"/>`;
  }
  // Shop front with striped awning and a wreath.
  const sy = base - 112 * s, sw = W * .62, sx = x0 + (W - sw) / 2;
  g += `<rect x="${f(sx)}" y="${f(sy)}" width="${f(sw)}" height="${f(84 * s)}" fill="#ffcf73" filter="url(#xm-glow)"/>`;
  for (let i = 0; i < 4; i++) g += `<rect x="${f(sx + 10 * s + i * sw / 4.4)}" y="${f(sy + 52 * s - (i % 2) * 14 * s)}" width="${f(sw / 7)}" height="${f(32 * s + (i % 2) * 14 * s)}" fill="${BULBS[(i * 2 + Math.floor(rand() * 3)) % BULBS.length]}"/>`;
  const stripes = 8, aw = (sw + 30 * s) / stripes;
  for (let i = 0; i < stripes; i++) g += `<path d="M${f(sx - 15 * s + i * aw)} ${f(sy - 26 * s)} h${f(aw)} v${f(24 * s)} q${f(-aw / 2)} ${f(12 * s)} ${f(-aw)} 0Z" fill="${i % 2 ? "#fff6ea" : "#c8102e"}"/>`;
  if (s > .4) {
    const wx = x0 + (side < 0 ? W * .12 : W * .88), wy = sy - 52 * s;
    g += `<circle cx="${f(wx)}" cy="${f(wy)}" r="${f(15 * s)}" fill="none" stroke="#2f7d4f" stroke-width="${f(8 * s)}"/><path d="M${f(wx - 7 * s)} ${f(wy + 13 * s)} l${f(7 * s)} ${f(-5 * s)} l${f(7 * s)} ${f(5 * s)}" fill="#c8102e"/>`;
  }
  return {svg: g + "</g>", top, edge, s};
}

function shade(hex, k) {
  const n = parseInt(hex.slice(1), 16);
  return "#" + [n >> 16, (n >> 8) & 255, n & 255].map(v => Math.max(0, Math.min(255, Math.round(v * k))).toString(16).padStart(2, "0")).join("");
}

function garland(a, b, sag, s, rand, cls = "bulb") {
  const mx = (a[0] + b[0]) / 2, my = Math.max(a[1], b[1]) + sag;
  let out = `<path d="M${f(a[0])} ${f(a[1])} Q${f(mx)} ${f(my + sag)} ${f(b[0])} ${f(b[1])}" stroke="#20301f" stroke-width="${f(1.6 * s + .6)}" fill="none"/>`;
  const n = Math.max(8, Math.round(26 * s));
  for (let i = 1; i < n; i++) {
    const t = i / n, x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * mx + t * t * b[0], y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * (my + sag) + t * t * b[1];
    const color = BULBS[(i + Math.floor(rand() * 2)) % BULBS.length];
    out += `<circle class="${cls}" cx="${f(x)}" cy="${f(y + 4 * s)}" r="${f(4.2 * s + 1.4)}" fill="${color}" style="--c:${color};animation-delay:${f(rand() * 2.4)}s"/>`;
  }
  return out;
}

function christmasArt(wide, motion, banner) {
  const rand = seeded(1225);
  const vp = wide ? 1010 : 800, hz = 600;
  let sky = `<defs>
<linearGradient id="xm-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1230"/><stop offset=".42" stop-color="#1c2353"/><stop offset=".66" stop-color="#3d2b5e"/><stop offset="1" stop-color="#7a3b55"/></linearGradient>
<linearGradient id="xm-aurora" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3ddc97" stop-opacity="0"/><stop offset=".4" stop-color="#3ddc97" stop-opacity=".55"/><stop offset=".7" stop-color="#5ec8ff" stop-opacity=".45"/><stop offset="1" stop-color="#ff7ad9" stop-opacity="0"/></linearGradient>
<radialGradient id="xm-halo"><stop offset="0" stop-color="#fff1c9" stop-opacity=".55"/><stop offset="1" stop-color="#fff1c9" stop-opacity="0"/></radialGradient>
<radialGradient id="xm-warm"><stop offset="0" stop-color="#ffb35c" stop-opacity=".75"/><stop offset=".5" stop-color="#ff7a59" stop-opacity=".22"/><stop offset="1" stop-color="#ff7a59" stop-opacity="0"/></radialGradient>
<linearGradient id="xm-street" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9a46a"/><stop offset=".25" stop-color="#8a5560"/><stop offset="1" stop-color="#3a2d45"/></linearGradient>
<linearGradient id="xm-snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfd8ec"/><stop offset="1" stop-color="#f4f7fb"/></linearGradient>
<filter id="xm-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="xm-blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="xm-soft" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="26"/></filter></defs>
<rect width="1600" height="900" fill="url(#xm-sky)"/>
<path class="aurora" d="M-50 210 C 300 90, 700 260, 1000 150 S 1500 120, 1700 210 L1700 290 C 1400 230, 1100 300, 800 250 S 200 260, -50 300Z" fill="url(#xm-aurora)" filter="url(#xm-soft)" opacity=".55"/>
<g class="stars">${stars(rand, 170, 470)}</g>`;
  const moon = wide ? [1400, 150] : [1010, 120];
  sky += `<circle cx="${moon[0]}" cy="${moon[1]}" r="210" fill="url(#xm-halo)"/><circle cx="${moon[0]}" cy="${moon[1]}" r="58" fill="#fff3cf"/><circle cx="${moon[0] - 16}" cy="${moon[1] - 10}" r="9" fill="#efdcae"/><circle cx="${moon[0] + 18}" cy="${moon[1] + 16}" r="6" fill="#efdcae"/>`;
  // Santa's sleigh crosses in front of the moon.
  const flight = wide ? "M-320 300 C 300 70, 900 330, 1900 90" : "M-320 330 C 300 170, 700 360, 1900 140";
  const sleigh = motion
    ? `<g class="sleigh"><g transform="scale(${wide ? 1 : 1.15})">${sleighGroup()}</g><animateMotion dur="24s" repeatCount="indefinite" rotate="auto" path="${flight}" keyPoints="0;1" keyTimes="0;1" calcMode="linear"/></g>`
    : `<g class="sleigh" transform="translate(${moon[0] - 230} ${moon[1] + 40}) rotate(-8)">${sleighGroup()}</g>`;
  // Distant town skyline.
  let skyline = `<g fill="#2a2452">`;
  for (let x = -20; x < 1620;) { const w = 40 + rand() * 70, h = 40 + rand() * 90; skyline += `<rect x="${f(x)}" y="${f(hz - h)}" width="${f(w)}" height="${f(h + 4)}"/>`; if (rand() < .3) skyline += `<path d="M${f(x)} ${f(hz - h)} l${f(w / 2)} -24 l${f(w / 2)} 24Z"/>`; x += w - 4; }
  skyline += `</g><g fill="#ffd98a" opacity=".7">`;
  for (let i = 0; i < 90; i++) skyline += `<rect x="${f(rand() * 1600)}" y="${f(hz - 10 - rand() * 90)}" width="3" height="4"/>`;
  skyline += `</g>`;
  // Ground, street and cobbles converge on the tree.
  let ground = `<rect x="0" y="${hz - 4}" width="1600" height="${904 - hz}" fill="url(#xm-snow)"/>
<path d="M${vp - 520} 900 L${vp - 34} ${hz} L${vp + 34} ${hz} L${vp + 520} 900Z" fill="url(#xm-street)"/>`;
  for (let k = 1; k < 14; k++) { const t = (k / 14) ** 1.9, y = hz + 300 * t, hw = 34 + 486 * t; ground += `<path d="M${f(vp - hw)} ${f(y)} H${f(vp + hw)}" stroke="#2c2238" stroke-opacity=".35" stroke-width="${f(1 + 2 * t)}"/>`; }
  for (let k = -4; k <= 4; k++) ground += `<path d="M${vp + k * 8} ${hz} L${vp + k * 120} 900" stroke="#2c2238" stroke-opacity=".22" stroke-width="1.4"/>`;
  ground += `<ellipse cx="${vp}" cy="${hz + 30}" rx="420" ry="90" fill="url(#xm-warm)"/>`;
  // The great tree at the end of the street.
  const tx = vp, tb = hz + 14, th = 330;
  let tree = `<circle cx="${tx}" cy="${tb - th * .45}" r="${th * .9}" fill="url(#xm-warm)" opacity=".7"/><rect x="${tx - 12}" y="${tb - 30}" width="24" height="34" fill="#5a3a2a"/>`;
  const tiers = [[.0, .38, 70], [.24, .6, 112], [.46, .82, 150], [.66, 1, 188]];
  for (const [a, b, w] of tiers) {
    const yt = tb - th + a * th, yb = tb - th + b * th - 20;
    tree += `<path d="M${tx} ${f(yt)} L${tx + w} ${f(yb)} Q${tx} ${f(yb + 22)} ${tx - w} ${f(yb)}Z" fill="#1f6b4a"/><path d="M${tx} ${f(yt)} L${tx + w} ${f(yb)} Q${tx + w * .4} ${f(yb + 16)} ${tx} ${f(yb + 18)}Z" fill="#17553b"/>`;
    tree += `<path d="M${tx - w} ${f(yb)} Q${tx - w / 2} ${f(yb + 14)} ${tx} ${f(yb + 10)} Q${tx + w / 2} ${f(yb + 14)} ${tx + w} ${f(yb)} Q${tx + w / 2} ${f(yb + 6)} ${tx} ${f(yb + 2)} Q${tx - w / 2} ${f(yb + 6)} ${tx - w} ${f(yb)}Z" fill="#f4f7fb"/>`;
  }
  for (let i = 0; i < 4; i++) { const y0 = tb - th * (.82 - i * .2); tree += `<path d="M${f(tx - 40 - i * 34)} ${f(y0 + 14)} Q${tx} ${f(y0 + 40 + i * 6)} ${f(tx + 40 + i * 34)} ${f(y0 - 4)}" stroke="#ffd166" stroke-width="3" fill="none" opacity=".9"/>`; }
  for (let i = 0; i < 44; i++) {
    const t = .12 + rand() * .86, y = tb - th + t * th - 18, w = (60 + 128 * t) * (rand() * 1.7 - .85);
    const c = BULBS[i % BULBS.length];
    tree += `<circle class="bulb" cx="${f(tx + w)}" cy="${f(y)}" r="${f(4 + rand() * 4)}" fill="${c}" style="--c:${c};animation-delay:${f(rand() * 3)}s"/>`;
  }
  const star = Array.from({length: 10}, (_, i) => { const r = i % 2 ? 13 : 32, a = -Math.PI / 2 + i * Math.PI / 5; return `${f(tx + r * Math.cos(a))},${f(tb - th - 4 + r * Math.sin(a))}`; }).join(" ");
  tree += `<circle class="star-glow" cx="${tx}" cy="${tb - th - 4}" r="44" fill="#ffe7a3" opacity=".5" filter="url(#xm-blur)"/><polygon class="tree-star" points="${star}" fill="#ffd166" stroke="#fff3c4" stroke-width="2"/>`;
  for (const [dx, w, h, c, rc] of [[-120, 46, 34, "#c8102e", "#ffd166"], [-66, 34, 44, "#3ddc97", "#fff"], [70, 52, 30, "#5ec8ff", "#c8102e"], [124, 34, 38, "#ffd166", "#c8102e"], [-170, 30, 24, "#ff7ad9", "#fff"]]) {
    tree += `<rect x="${tx + dx - w / 2}" y="${tb + 4 - h}" width="${w}" height="${h}" fill="${c}"/><path d="M${tx + dx} ${tb + 4 - h} v${h} M${tx + dx - w / 2} ${tb + 4 - h / 2} h${w}" stroke="${rc}" stroke-width="4"/><path d="M${tx + dx} ${tb + 4 - h} q-10 -12 -14 -2 q8 4 14 2 q10 -12 14 -2 q-8 4 -14 2" fill="${rc}"/>`;
  }
  // Buildings: far to near on both sides, with garlands of lights strung across the street.
  const depths = [.2, .3, .44, .64, .94];
  let houses = "", lights = "";
  const pairs = [];
  for (const s of depths) { pairs.push([building(rand, -1, s, vp), building(rand, 1, s, vp)]); }
  pairs.forEach(([l, r], i) => {
    houses += l.svg + r.svg;
    const s = l.s, y = Math.max(l.top, r.top) + 40 * s;
    if (i > 0) lights += garland([l.edge, y], [r.edge, y + 6 * s], 24 * s, s, rand);
  });
  // Festival banner and a hanging garland in front.
  const by = wide ? 330 : 380, bw = wide ? 250 : 210;
  const ban = banner ? `<g class="banner"><path d="M${vp - bw - 120} 0 L${vp - bw} ${by - 26} M${vp + bw + 120} 0 L${vp + bw} ${by - 26}" stroke="#2b1d2a" stroke-width="2"/>
<path d="M${vp - bw} ${by - 30} Q${vp} ${by + 4} ${vp + bw} ${by - 30} L${vp + bw} ${by + 14} Q${vp} ${by + 48} ${vp - bw} ${by + 14}Z" fill="#c8102e" stroke="#ffd166" stroke-width="3"/>
<path id="xm-banner-line" d="M${vp - bw + 20} ${by + 2} Q${vp} ${by + 34} ${vp + bw - 20} ${by + 2}" fill="none"/>
<text font-family="'Noto Serif KR',Georgia,serif" font-weight="700" font-size="${wide ? 21 : 18}" letter-spacing="3" fill="#fff3cf" text-anchor="middle"><textPath href="#xm-banner-line" startOffset="50%">${banner.replace(/[<&>]/g, "")}</textPath></text></g>` : "";
  // Street lamps, a snowman and Tori in a Santa hat.
  let fore = "";
  for (const [x, s] of [[vp - 470, 1], [vp + 470, 1], [vp - 230, .55], [vp + 230, .55]]) {
    const yb = 600 + 300 * (s * .92), h = 230 * s;
    fore += `<rect x="${f(x - 3 * s)}" y="${f(yb - h)}" width="${f(7 * s)}" height="${f(h)}" fill="#1d1b2c"/><circle cx="${f(x)}" cy="${f(yb - h)}" r="${f(48 * s)}" fill="#ffd98a" opacity=".35" filter="url(#xm-blur)"/><rect x="${f(x - 10 * s)}" y="${f(yb - h - 22 * s)}" width="${f(20 * s)}" height="${f(24 * s)}" rx="${f(3 * s)}" fill="#ffe7a3"/><path d="M${f(x - 14 * s)} ${f(yb - h - 22 * s)} h${f(28 * s)} l${f(-14 * s)} ${f(-12 * s)}Z" fill="#1d1b2c"/>
<path d="M${f(x - 3 * s)} ${f(yb - h + 40 * s)} q${f(20 * s * (x < vp ? 1 : -1))} ${f(-10 * s)} ${f(30 * s * (x < vp ? 1 : -1))} ${f(10 * s)}" stroke="#2f7d4f" stroke-width="${f(6 * s)}" fill="none"/>`;
  }
  const sx = wide ? 1440 : 1080, sy = 830;
  fore += `<ellipse cx="${sx}" cy="${sy + 40}" rx="120" ry="26" fill="#f4f7fb"/><circle cx="${sx}" cy="${sy}" r="44" fill="#fbfdff"/><circle cx="${sx}" cy="${sy - 62}" r="30" fill="#fbfdff"/><circle cx="${sx - 10}" cy="${sy - 68}" r="3.4" fill="#1d1b2c"/><circle cx="${sx + 10}" cy="${sy - 68}" r="3.4" fill="#1d1b2c"/><path d="M${sx} ${sy - 60} l22 5 l-22 3Z" fill="#ff8c3a"/><path d="M${sx - 28} ${sy - 40} q28 12 56 0 l-6 12 q-22 8 -44 0Z" fill="#c8102e"/><rect x="${sx + 14}" y="${sy - 40}" width="10" height="34" fill="#c8102e"/><path d="M${sx - 22} ${sy - 88} h44 l-6 -34 h-32Z" fill="#1d1b2c"/><path d="M${sx - 40} ${sy - 14} l-38 -26 M${sx + 40} ${sy - 14} l36 -30" stroke="#6e4329" stroke-width="4" stroke-linecap="round"/>`;
  const dx = wide ? 1280 : 560, dy = 850;
  fore += `<g class="tori-hat"><ellipse cx="${dx}" cy="${dy + 20}" rx="54" ry="10" fill="#c5cfe3"/><circle cx="${dx - 26}" cy="${dy - 6}" r="24" fill="#d89953"/><circle cx="${dx + 4}" cy="${dy - 10}" r="26" fill="#e6a964"/><circle cx="${dx + 30}" cy="${dy - 30}" r="22" fill="#f0c488"/><circle cx="${dx + 18}" cy="${dy - 28}" r="12" fill="#b87742"/><circle cx="${dx + 47}" cy="${dy - 26}" r="10" fill="#f5d29e"/><circle cx="${dx + 55}" cy="${dy - 28}" r="3.6" fill="#342820"/><circle cx="${dx + 37}" cy="${dy - 36}" r="2.6" fill="#342820"/>
<rect x="${dx - 30}" y="${dy + 4}" width="12" height="16" rx="5" fill="#d89953"/><rect x="${dx + 10}" y="${dy + 6}" width="12" height="14" rx="5" fill="#e6a964"/><circle cx="${dx - 52}" cy="${dy - 18}" r="11" fill="#f0c488"/><path d="M${dx + 12} ${dy - 16} q18 10 34 0" stroke="#178879" stroke-width="6" fill="none"/>
<path d="M${dx + 14} ${dy - 46} q10 -38 44 -36 q-8 8 -6 26Z" fill="#d62839"/><path d="M${dx + 10} ${dy - 46} q22 -8 44 2" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none"/><circle cx="${dx + 60}" cy="${dy - 84}" r="7" fill="#fff"/></g>`;
  let bokeh = "";
  for (let i = 0; i < 26; i++) { const c = BULBS[i % BULBS.length]; bokeh += `<circle class="bokeh" cx="${f(rand() * 1600)}" cy="${f(380 + rand() * 480)}" r="${f(8 + rand() * 22)}" fill="${c}" style="animation-delay:${f(rand() * 8)}s"/>`; }
  const snowBanks = `<path d="M0 900 L0 830 Q120 790 260 828 Q330 846 ${vp - 520} 900Z" fill="#f4f7fb"/><path d="M1600 900 L1600 820 Q1480 786 1340 826 Q1270 846 ${vp + 520} 900Z" fill="#f4f7fb"/>`;
  const layer = (name,body) => '<g class="depth-'+name+'">'+body+'</g>';
  return sky + layer("far",skyline) + ground + layer("tree",tree) + layer("town",houses+lights) + ban +
    `<g class="bokeh-layer">${bokeh}</g>` + layer("near",fore+snowBanks) + sleigh;
}

/* ---------- snowfall ---------- */
function snowfall(host, amount) {
  const canvas = document.createElement("canvas");
  canvas.className = "hero-snow";
  canvas.setAttribute("aria-hidden", "true");
  host.append(canvas);
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  let flakes = [], w = 0, h = 0, raf = 0, last = 0, onscreen = true;
  const rand = seeded(2512);
  function size() {
    const ratio = Math.min(devicePixelRatio || 1, 2);
    w = host.clientWidth; h = host.clientHeight;
    canvas.width = Math.round(w * ratio); canvas.height = Math.round(h * ratio);
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    const n = Math.round(amount * Math.min(1, w * h / (1440 * 900)) + 30);
    flakes = Array.from({length: n}, () => ({x: rand() * w, y: rand() * h, r: .8 + rand() * 2.8, v: 18 + rand() * 42, a: rand() * 6.28}));
    draw(0);
  }
  function draw(dt) {
    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = "rgba(255,255,255,.9)";
    for (const p of flakes) {
      p.y += p.v * dt * (p.r / 2); p.a += dt; p.x += Math.sin(p.a) * dt * 14;
      if (p.y > h + 4) { p.y = -4; p.x = rand() * w; }
      ctx.globalAlpha = .45 + p.r / 6;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
    }
    ctx.globalAlpha = 1;
  }
  function frame(now) {
    raf = 0;
    const dt = last ? Math.min(.05, (now - last) / 1000) : 0; last = now;
    draw(dt);
    if (onscreen && !document.hidden && !reduced.matches) raf = requestAnimationFrame(frame);
  }
  const go = () => { if (!raf && onscreen && !document.hidden && !reduced.matches) { last = 0; raf = requestAnimationFrame(frame); } };
  new ResizeObserver(size).observe(host);
  new IntersectionObserver(([e]) => { onscreen = e.isIntersecting; go(); }).observe(host);
  document.addEventListener("visibilitychange", go);
  reduced.addEventListener("change", go);
  size(); go();
}

function renderArt(theme) {
  const holder = hero?.querySelector(".hero-art");
  if (!holder) return;
  const draw = () => {
    const wide = holder.clientWidth / Math.max(1, holder.clientHeight) > 1.05;
    const body = theme.art === "christmas" ? christmasArt(wide, !reduced.matches && !root.hasAttribute("data-front"), theme.banner) : starlightArt();
    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 0 1600 900");
    svg.setAttribute("preserveAspectRatio", wide ? "xMidYMid slice" : "xMidYMax slice");
    svg.setAttribute("focusable", "false");
    svg.innerHTML = body;
    if (root.hasAttribute("data-front") && theme.art==="christmas") {
      const flight = svg.querySelector(".sleigh");
      flight.removeAttribute("transform");
      const path = document.createElementNS(NS,"animateMotion");
      const start = wide ? 810 : 720;
      path.setAttribute("path", "M"+start+" 195 C"+(start+340)+" 70 1500 310 1940 105 M-360 230 Q220 135 "+start+" 195");
      path.setAttribute("dur","17s");
      path.setAttribute("repeatCount","indefinite");
      path.setAttribute("rotate","auto");
      flight.append(path);
      if (reduced.matches || hero.classList.contains("still")) svg.pauseAnimations();
    }
    holder.querySelector("svg")?.remove();
    holder.prepend(svg);
    holder.dataset.wide = String(wide);
  };
  draw();
  let shape = holder.dataset.wide;
  new ResizeObserver(() => {
    const wide = String(holder.clientWidth / Math.max(1, holder.clientHeight) > 1.05);
    if (wide !== shape) { shape = wide; draw(); }
  }).observe(holder);
  reduced.addEventListener("change", draw);
  if (theme.decorations?.includes("snow")) snowfall(holder, 150);
}

/* ---------- garden fills the screen once you scroll to it ---------- */
function immerse() {
  const frames = document.querySelectorAll("#garden-frame, .home-chapter .hub-tour-frame");
  if (!frames.length || !("IntersectionObserver" in window)) return;
  const full = new Set();
  const watch = new IntersectionObserver(entries => {
    for (const e of entries) e.intersectionRatio > .9 ? full.add(e.target) : full.delete(e.target);
    document.body.classList.toggle("garden-immersed", full.size > 0);
  }, {threshold: [0, .5, .9, .95, 1]});
  frames.forEach(f => watch.observe(f));
}

async function start() {
  immerse();
  const data = await loadThemes();
  if (!data) {
    root.removeAttribute("data-front");
    root.dataset.seasonReady = "";
    renderArt({art:"starlight"});
    return;
  }
  const front = root.hasAttribute("data-front");
  const today = new Date(Date.now()+9*3600000).toISOString().slice(0,10);
  const date = today.slice(5);
  const current = data.themes.find(t => t.dates ? t.dates.includes(date) : t.months?.includes(+date.slice(0,2)));
  const choice = front ? current : data.themes.find(t => t.id === root.dataset.season);
  const theme = {...data.default, ...choice};
  const links = document.querySelectorAll(".home-chapter .hub-tour-hub");
  if (!front && choice) links.forEach(a => a.search = "?season=" + choice.id);
  if (front) {
    root.dataset.cover = theme.id;
    theme.lede = theme.homeLede || theme.lede;
    theme.cta = "3D 정원 산책";
    theme.secondary = {href:"#themes", label:"특집 모음"};
    const issue = data.yearbook;
    if (issue && today >= issue.start && today <= issue.end) {
      theme.eyebrow = "";
      const entry = document.createElement("a");
      entry.className = "hero-issue";
      entry.href = issue.href;
      entry.textContent = issue.label + " →";
      hero.querySelector(".hero-eyebrow").replaceChildren(entry);
      if (today >= issue.newYearCover) {
        theme.title = issue.title;
        theme.lede = issue.lede;
        theme.art = data.default.art;
        root.dataset.cover = data.default.id;
      }
    }
    const go = hero.querySelector(".hero-cta");
    go.href = "index.html?season=none#garden-frame";
    go.querySelector("b").textContent = "→";
    const scroll = hero.querySelector(".hero-scroll");
    scroll.href = "#identity-title";
    scroll.textContent = "토리아빠 소개";
  }
  applyCopy(theme);
  if (front && theme.title.startsWith("토리의 ")) {
    const prefix = document.createElement("span");
    prefix.textContent = "토리의 ";
    hero.querySelector("h1").replaceChildren(prefix,theme.title.slice(4));
  }
  root.dataset.seasonReady = "";
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) if (entry.isIntersecting) {
      const card = entry.target, special = data.themes.find(t => t.id === card.dataset.special);
      const art = special.art === "christmas" ? christmasArt(true,false,special.banner) : starlightArt();
      const thumb = art.replace(/(xm-|sl-)/g, "preview-"+special.id+"-$1");
      card.querySelector(".special-art").innerHTML = '<svg aria-hidden="true" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">'+thumb+'</svg>';
      observer.unobserve(card);
    }
  }, {rootMargin:"300px"});
  document.querySelectorAll("[data-special]").forEach(card => observer.observe(card));
  if (!front) return renderArt(theme);
  // Keep the illustration visible if WebGL or the module itself is unavailable.
  renderArt({...theme, decorations:[]});
  try {
    const {weather} = await import("./weather.js");
    weather(hero, data, theme);
  } catch { /* The original illustrated cover remains usable. */ }
}
start();
