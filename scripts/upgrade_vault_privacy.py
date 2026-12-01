"""Do not retain vault passwords in Web Storage; preserve encrypted source data."""
from pathlib import Path
import json
import re
ROOT = Path(__file__).resolve().parents[1]
for name, prefix in [('hella', 'hv'), ('museo', 'mv')]:
    p = ROOT / f'assets/site/{name}.js'
    s = p.read_text(encoding='utf-8')
    s = re.sub(r'const store = \{[\s\S]*?\n\};', '''const store = {
  clear: () => {
    try { sessionStorage.removeItem(KEY); } catch {}
    try { localStorage.removeItem(KEY); } catch {}
  },
};
store.clear(); // Clear legacy saved passwords without reading them.''', s, count=1)
    s = re.sub(r'  <label class="' + prefix + r'-keep">.*?</label>', '  <p class="muted">암호는 이 사이트의 브라우저 저장소에 보관하지 않습니다. 새로 열면 다시 입력합니다.</p>', s)
    s = s.replace(f'      store.set(pw, form.querySelector("#{prefix}-keep").checked);', f'      form.querySelector("#{prefix}-pw").value = "";')
    s = re.sub(r'  const saved = store.get\(\);\n  if \(saved\) \{[\s\S]*?\n  \}\n  lock\(vault\);', '  lock(vault);', s)
    marker = '// Relock pages restored from the back-forward cache.'
    if marker not in s:
        s += '\n' + marker + '\nwindow.addEventListener("pagehide", () => { root.replaceChildren(); });\nwindow.addEventListener("pageshow", event => { if (event.persisted) location.reload(); });\n'
    p.write_text(s, encoding='utf-8')

p = ROOT / 'assets/site/meetings.js'
s = p.read_text(encoding='utf-8')
s = s.replace('<label class="mtg-keep"><input type="checkbox"> 이 기기에서 기억</label>', '<p class="muted">암호는 브라우저 저장소에 보관하지 않습니다. 새로 열면 다시 입력합니다.</p>')
s = re.sub(r'      try \{ f.querySelector\("\.mtg-keep input"\).*?\} catch \{\}', '      pw.value = "";', s)
s = s.replace('      render(d);\n    } catch { lockForm', '''      render(d);
      const relock = document.createElement("button");
      relock.className = "btn btn-ghost-dark";
      relock.type = "button"; relock.textContent = "잠그기";
      relock.addEventListener("click", () => location.reload());
      root.prepend(relock);
    } catch { lockForm''')
s = re.sub(r'  let saved = null;\n  try \{ saved = localStorage.getItem\(KEEP\); \} catch \{\}\n  if \(saved\) \{[^\n]*\}\n  lockForm\(d\);', '  try { localStorage.removeItem(KEEP); } catch {}\n  try { sessionStorage.removeItem(KEEP); } catch {}\n  lockForm(d);', s)
marker = '// Relock private pages restored from the back-forward cache.'
if marker not in s:
    s += '\n' + marker + '\nif (root.dataset.vault) {\n  window.addEventListener("pagehide", () => { root.replaceChildren(); });\n  window.addEventListener("pageshow", event => { if (event.persisted) location.reload(); });\n}\n'
p.write_text(s, encoding='utf-8')

p = ROOT / 'content/pages.json'
d = json.loads(p.read_text(encoding='utf-8'))
for room in d['rooms']:
    room['text'] = room['text'].replace('앱와', '앱과').replace('서른다섯', '서른여섯')
d['heroes']['family.html']['textHtml'] = '부모님과 고향, 학창 시절, 신앙, 가족, 다음 세대에 남길 편지. 현재는 방의 구성만 소개하는 공개 시안이며, 가족 전용 기록 공간은 준비 중입니다.'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Updated three vault clients and corrected shared page copy.')

p = ROOT / 'family.html'
if p.exists():
    s = p.read_text(encoding='utf-8')
    s = s.replace('이 방들의 사진과 글은 가족에게만 공개됩니다. 지금은 방의 구성만 소개합니다.', '현재는 방의 구성을 소개하는 공개 시안입니다. 가족 사진과 개인 기록을 위한 별도 접근 제한 공간은 준비 중입니다.')
    s = s.replace('🔒 가족 전용', '가족 전용 공간 준비 중')
    p.write_text(s, encoding='utf-8')
p = ROOT / '3d.html'
if p.exists():
    s = p.read_text(encoding='utf-8')
    if 'rel="canonical"' not in s:
        s = s.replace('</head>', '<link rel="canonical" href="https://holyjoekang.github.io/joyhouse/3d.html">\n<meta property="og:url" content="https://holyjoekang.github.io/joyhouse/3d.html">\n<meta property="og:type" content="website">\n</head>')
    p.write_text(s, encoding='utf-8')
