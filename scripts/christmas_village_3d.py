"""3D 마을(3d.html) 12월 단장 + 렉 보정.

- 사람(주민·접속자 캐릭터)을 모두 치운다: main.js 가 마을 주민을 만들지 않는다.
- 12월(content/season.json 의 christmas 달)에는 src/world/christmas.js 가 거리마다
  여러 모양의 트리·눈사람·선물·지팡이사탕·꼬마전구와 내리는 눈을 단다. 배치는 content/christmas-3d.json.
- 렉 보정: PC 해상도 상한 2 → 1.5, 부드러운 그림자 → 일반 그림자, 후처리에서 무거운 GTAO 를 빼고
  MSAA 4 → 2, 30fps 밑이면 해상도를 낮추던 것을 45fps 기준으로, 1배에서도 느리면 후처리를 끈다.
다시 돌려도 같은 결과(멱등).
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def patch(rel, pairs):
    p = ROOT / rel
    s = p.read_text(encoding='utf-8')
    for old, new in pairs:
        if new in s and old not in s:
            continue
        if s.count(old) != 1:
            raise SystemExit(f'{rel}: anchor not found once: {old[:60]!r}')
        s = s.replace(old, new)
    p.write_text(s, encoding='utf-8')


shutil.copyfile(ROOT / 'scripts/assets/christmas-village.js', ROOT / 'src/world/christmas.js')

CONFIG = {
    "_note": "12월 3D 마을 장식 배치. streets: 거리 선(pts 또는 from=bukchon|stream)과 양옆 거리(off), 간격(every). areas: house.json 구역 둘레를 트리로 두른다. lateAreas 는 늦게 지어지는 구역. 미리보기 ?season=christmas, 끄기 ?season=none.",
    "trees": ["classic", "snowy", "spruce", "silver"],
    "giants": [[-15, 5], [15, 5], [-12, -64]],
    "snowmen": [[-9, 12], [9, 13], [-7.5, -58], [7.5, -58]],
    "streets": [
        {"name": "잔디길", "pts": [[0, 2], [0, -60]], "off": [-7.6, 7.6], "every": 6.6, "canes": True},
        {"name": "정문 앞 서쪽", "pts": [[-9, 9], [-36, 9]], "off": [-3.5, 3.5], "every": 7},
        {"name": "정문 앞 동쪽", "pts": [[9, 9], [36, 9]], "off": [-3.5, 3.5], "every": 7},
        {"name": "북촌 골목", "from": "bukchon", "off": [-4.6, 4.6], "every": 7, "canes": True},
        {"name": "개울길", "from": "stream", "off": [-10, 10], "every": 8},
        {"name": "교회 길", "pts": [[14, 22.5], [14, 48]], "off": [-3, 3], "every": 6, "canes": True},
        {"name": "동쪽 길", "pts": [[30, 2], [110, 2]], "off": [-4, 4], "every": 8},
    ],
    "areas": ["rosegarden", "church", "farm", "bukchon"],
    "lateAreas": ["pandora", "olympic"],
    "areaEvery": 10,
    "garlands": [[[-4.9, -8.3], [-4.9, -21.6], 3.4], [[-4.9, -21.6], [-4.9, -35], 3.4], [[-4.9, -35], [-4.9, -48.3], 3.4],
                 [[4.9, -8.3], [4.9, -21.6], 3.4], [[4.9, -21.6], [4.9, -35], 3.4], [[4.9, -35], [4.9, -48.3], 3.4],
                 [[-8.5, 5], [8.5, 5], 4.2]],
}
(ROOT / 'content/christmas-3d.json').write_text(json.dumps(CONFIG, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

patch('src/world/stream.js', [('\nconst BEND = [', '\nexport const BEND = ['), ])

patch('src/main.js', [
    ("import { STREAM_SPOT } from './world/stream.js';\nimport { createVillage } from './world/village.js';",
     "import { STREAM_SPOT, BEND } from './world/stream.js';\nimport { PATH as BUKCHON_PATH } from './world/bukchon.js';\nimport { christmasOn, createChristmas } from './world/christmas.js';"),
    ("// 마을 주민: 전국 각지 출신 20명이 앞마당을 거닐고, 접속자도 동네 이름표를 단 캐릭터로 나타난다\nconst village = createVillage(scene, { ground: outdoorGround, collider, camera, walker, data, renderer });\ntickers.push(village.update);",
     """// 사람 캐릭터(주민·접속자)는 두지 않는다: 거리는 트리와 장식으로 채우고, 화면은 가볍게
const village = { people: [], targets: [], chat: { open() {}, open_: false } };
// 12월: 거리마다 트리·장식·꼬마전구, 내리는 눈 (content/christmas-3d.json)
let xmas = null;
const xmasLate = new Set();
function xmasArea(id) { if (xmas) xmas.decorate(id); else xmasLate.add(id); }
async function mountChristmas() {
  const [season, cfg] = await Promise.all([data('content/season.json'), data('content/christmas-3d.json')]);
  if (!cfg || !christmasOn(season)) return;
  const boxes = Object.fromEntries(house.outdoor.filter(o => o.box).map(o => [o.id, o.box]));
  const x = createChristmas(scene, { ...cfg, boxes }, { ground: outdoorGround, collider, paths: { bukchon: BUKCHON_PATH, stream: BEND }, phone: engine.phone });
  await renderer.compileAsync(x.group, camera, scene).catch(() => {});
  xmas = x;
  const fit = () => xmas.resize(renderer.getDrawingBufferSize(new THREE.Vector2()).y / 1.37);
  fit(); engine.onResize(fit);
  tickers.push(dt => xmas.update(dt, camera, Math.max(0.4, scene.userData.lit ?? 1)));
  for (const id of xmasLate) xmas.decorate(id);
  renderer.shadowMap.needsUpdate = true;
  document.documentElement.dataset.season = 'christmas';
}"""),
    (".then(gd => { garden = gd; renderer.shadowMap.needsUpdate = true;",
     ".then(gd => { garden = gd; xmasArea('pandora'); renderer.shadowMap.needsUpdate = true;"),
    (".then(p => { park = p; renderer.shadowMap.needsUpdate = true;",
     ".then(p => { park = p; xmasArea('olympic'); renderer.shadowMap.needsUpdate = true;"),
    ("  const grown = growWorld().catch(e => console.warn('grow', e));\n",
     "  const grown = growWorld().catch(e => console.warn('grow', e));\n  grown.then(() => mountChristmas()).catch(e => console.warn('christmas', e));\n"),
    ("  post.render();\n  hud.render(renderer);",
     "  if (engine.slow && post.composer) { post = { render: () => renderer.render(scene, camera), setSize() {} }; }   // 느린 기기: 후처리를 끈다\n  post.render();\n  hud.render(renderer);"),
])

patch('src/core/engine.js', [
    ("let ratio = Math.min(devicePixelRatio, low ? 1 : phone ? 1.5 : 2);", "let ratio = Math.min(devicePixelRatio, low ? 1 : phone ? 1.25 : 1.5);"),
    ("renderer.shadowMap.type = THREE.PCFSoftShadowMap;", "renderer.shadowMap.type = THREE.PCFShadowMap;"),
    ("  let frames = 0, since = performance.now();", "  let frames = 0, since = performance.now(), slow = false;"),
    ("    if (fps < 30 && ratio > 1) {", "    if (fps < 40 && ratio <= 1) slow = true;\n    if (fps < 45 && ratio > 1) {"),
    ("    renderer, scene, camera, phone,", "    renderer, scene, camera, phone,\n    get slow() { return slow; },"),
])

patch('src/core/post.js', [
    ("{ type: THREE.HalfFloatType, samples: 4 }", "{ type: THREE.HalfFloatType, samples: 2 }"),
    ("""  const ao = new GTAOPass(scene, camera, size.x, size.y);
  ao.updateGtaoMaterial({ radius: 0.6, distanceExponent: 1.4, thickness: 1.2, scale: 1.1, samples: 12 });
  ao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 6, rings: 2, samples: 12 });
  ao.blendIntensity = 0.85;
  composer.addPass(ao);
""", "  // 주변광 차폐(GTAO)는 프레임을 크게 먹어 뺐다. 빛번짐만 남긴다(트리 전구가 번지게)\n"),
    ("import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';\n", ""),
    ("    render: () => composer.render(),", "    composer,\n    render: () => composer.render(),"),
])
print('christmas village 3d: ok')
