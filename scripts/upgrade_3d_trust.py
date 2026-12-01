"""Make 3D failures recoverable and shared presence an explicit visitor choice."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def change(name, old, new):
    p = ROOT / name
    s = p.read_text(encoding='utf-8')
    if new in s:
        return
    if old not in s:
        raise RuntimeError(f'Expected source not found: {name}: {old[:70]}')
    p.write_text(s.replace(old, new), encoding='utf-8')

change('src/core/hometown.js', "  const town = await byIP().catch(() => '');\n  return town ? save({ town, label: `${town}러`, src: 'ip', t: Date.now() }) : { town: '', label: '방문러', src: 'none' };", "  // Browsing does not trigger an external IP-location lookup.\n  return { town: '', label: '방문러', src: 'none' };")
change('src/core/hometown.js', '// 저장된 이름표가 있으면 그대로, 없으면 IP 기준. 실패하면 \'방문러\'', '// 저장된 이름표만 재사용하며, 처음 방문하면 위치 조회 없이 방문러로 시작한다.')
change('src/core/hometown.js', '// 1) 이 기기에 저장된 이름표  2) IP 기준 도시(권한 요청 없음)  3) 사용자가 원하면 위치 허용 → 동 단위', '// 1) 이 기기에 저장된 이름표  2) 기본 방문러  3) 사용자가 원하면 위치 허용 → 동 단위')
# Unused automatic IP discovery code is removed entirely.
p = ROOT / 'src/core/hometown.js'
s = p.read_text(encoding='utf-8')
if 'async function byIP()' in s:
    a, b = s.index('async function byIP()'), s.index('// 위치 허용', s.index('async function byIP()'))
    s = s[:a] + s[b:]
    p.write_text(s, encoding='utf-8')

p = ROOT / 'src/core/presence.js'
s = p.read_text(encoding='utf-8')
if 'let enabled = false' not in s:
    s = s.replace('  let client = null;', '  let client = null, pending = null, retry = null;\n  let enabled = false, generation = 0;\n  const knownPeers = new Set();')
    s = s.replace("if (!client?.connected) return reject", "if (!enabled || !client?.connected) return reject")
    s = s.replace('  function onMessage(topic, buf) {', '  function onMessage(topic, buf) {\n    if (!enabled) return;')
    s = s.replace('    direct.remember(who, m.k);', '    knownPeers.add(who);\n    direct.remember(who, m.k);')
    a, b = s.index('  async function connect()'), s.index('\n  function send(s)', s.index('  async function connect()'))
    s = s[:a] + '''  async function connect(token) {
    let mqtt;
    try { mqtt = (await import(LIB)).default; }
    catch { if (enabled && token === generation) onStatus('off'); return; }
    if (!enabled || token !== generation) return;
    for (const url of BROKERS) {
      if (!enabled || token !== generation) return;
      const candidate = await new Promise(resolve => {
        const c = mqtt.connect(url, {
          clientId: `jh_${id}_${Math.random().toString(36).slice(2, 6)}`,
          clean: true, keepalive: 60, connectTimeout: 6000, reconnectPeriod: 0,
          will: { topic: `${TOPIC}/bye`, payload: JSON.stringify({ i: id }), qos: 0, retain: false },
        });
        let settled = false, timer;
        const finish = ok => {
          if (settled) return;
          settled = true; clearTimeout(timer); pending = null;
          if (!ok) c.end(true);
          resolve(ok ? c : null);
        };
        pending = () => finish(false);
        timer = setTimeout(() => finish(false), 8000);
        c.once('connect', () => finish(true));
        c.once('error', () => finish(false));
      });
      if (!enabled || token !== generation) { candidate?.end(true); return; }
      if (candidate) { client = candidate; break; }
    }
    if (!client) {
      onStatus('off');
      retry = setTimeout(() => { if (enabled && token === generation) connect(token); }, 30000);
      return;
    }
    const live = client;
    live.options.reconnectPeriod = 5000;
    live.on('message', onMessage);
    const subscribe = () => {
      if (!enabled || token !== generation) return;
      live.subscribe([`${TOPIC}/p`, `${TOPIC}/bye`, `${TOPIC}/dm/${id}`]);
      onStatus('on');
    };
    live.on('connect', subscribe);
    live.on('offline', () => { if (enabled && token === generation) onStatus('off'); });
    subscribe();
  }
  function start() {
    if (enabled) return;
    enabled = true;
    connect(++generation);
  }
  function stop() {
    enabled = false; generation++;
    clearTimeout(retry); retry = null;
    pending?.(); pending = null;
    if (client) {
      try { if (client.connected) client.publish(`${TOPIC}/bye`, JSON.stringify({ i: id })); } catch {}
      client.options.reconnectPeriod = 0;
      client.removeAllListeners(); client.end(true); client = null;
    }
    for (const who of knownPeers) { direct.forget(who); onLeave(who); }
    knownPeers.clear(); onStatus('off');
  }
''' + s[b:]
    s = s.replace('    if (!client?.connected) return;', '    if (!enabled || !client?.connected) return;')
    a = s.index('  const bye = ')
    s = s[:a] + '''  addEventListener('pagehide', stop);
  // Offline by default. Only the informed visitor choice calls start().
  return { id, start, stop, send, sendDirect: direct.send, canChat: direct.available,
    get enabled() { return enabled; }, get online() { return enabled && !!client?.connected; } };
}
'''
    p.write_text(s, encoding='utf-8')

change('src/world/village.js', 'function chip(onLocate, onRename, onToggle, onSay)', 'function chip(onLocate, onRename, onToggle, onSay, onPresence)')
change('src/world/village.js', '<span class="n"></span><button', '<span class="n"></span><button type="button" data-a="presence">함께 보기</button><button')
change('src/world/village.js', "if (a === 'loc') onLocate();", "if (a === 'presence') onPresence(); else if (a === 'loc') onLocate();")
change('src/world/village.js', "return { set(label, count, online, live) { el.querySelector('b').textContent = label;", "return { set(label, count, online, live, sharing) { el.querySelector('[data-a=presence]').textContent = sharing ? '함께 보기 끄기' : '함께 보기'; el.querySelector('[data-a=presence]').setAttribute('aria-pressed', String(!!sharing)); el.querySelector('b').textContent = label;")
change('src/world/village.js', "peers.size + 1);", "peers.size + 1, presence.enabled);")
change('src/world/village.js', "title=\"내 캐릭터 숨기기/보이기\"", "title=\"내 화면에서 캐릭터 숨기기/보이기 (공유 중지는 함께 보기 끄기)\"")
change('src/world/village.js', "max-width:calc(100vw - 24px)}", "max-width:calc(100vw - 24px);box-sizing:border-box;flex-wrap:wrap;justify-content:center}")
# Explicit disclosure before opening public broker connections.
change('src/world/village.js', '  ui = chip(\n', '''  const shareDialog = document.createElement('dialog');
  shareDialog.id = 'jh-presence-choice';
  shareDialog.setAttribute('aria-labelledby', 'jh-presence-title');
  shareDialog.style.cssText = 'width:min(430px,calc(100vw - 32px));box-sizing:border-box;padding:24px;border:1px solid #bba376;border-radius:16px;background:#faf7f0;color:#23313b;font:16px/1.7 system-ui';
  shareDialog.innerHTML = `<h2 id="jh-presence-title">다른 방문자와 함께 보기</h2><p>켜면 현재 이름표와 3D 공간 속 위치, 공개 한마디가 외부 공개 연결 서비스(EMQX 또는 HiveMQ)를 통해 다른 방문자에게 전송됩니다. 실제 GPS 좌표는 공유하지 않습니다.</p><p>이름표에는 실명·연락처 등 개인정보를 쓰지 마세요. 언제든 <b>함께 보기 끄기</b>로 전송을 중지할 수 있습니다. 혼자 보기에서도 모든 공간과 안내 캐릭터를 이용할 수 있습니다.</p><form method="dialog" style="display:flex;gap:12px;flex-wrap:wrap"><button value="cancel" style="font:inherit;padding:10px">혼자 둘러보기</button><button value="share" style="font:inherit;padding:10px">공유하고 함께 보기</button></form>`;
  document.body.append(shareDialog);
  for (const type of ['keydown','keyup','pointerdown','pointerup','click','wheel']) shareDialog.addEventListener(type, event => event.stopPropagation());
  shareDialog.addEventListener('close', () => {
    if (shareDialog.returnValue === 'share') { presence.start(); refresh(); }
  });
  ui = chip(
''')
change('src/world/village.js', "      me?.say('동네를 찾는 중…', 3);", "      if (!confirm('현재 위치 좌표를 OpenStreetMap Nominatim에 보내 동네 이름을 찾습니다. 좌표는 저장하지 않습니다. 계속할까요?')) return;\n      me?.say('동네를 찾는 중…', 3);")
change('src/world/village.js', "      if (s) speak(s, 5);\n    },\n  );", "      if (s) speak(s, 5);\n    },\n    () => {\n      if (presence.enabled) { presence.stop(); refresh(); return; }\n      walker.keys.clear(); walker.goal.x = walker.view.x; walker.goal.z = walker.view.z;\n      shareDialog.returnValue = 'cancel'; shareDialog.showModal();\n    },\n  );")

change('src/main.js', "const house = await data('content/house.json');", "const house = await data('content/house.json');\nif (!house || !Array.isArray(house.rooms) || !Array.isArray(house.outdoor)) throw new Error('집 도면을 불러오지 못했습니다.');")
change('3d.html', '<noscript>Joyhouse는 자바스크립트와 WebGL이 필요합니다.</noscript>', '<noscript><p>3D 투어에는 자바스크립트와 WebGL이 필요합니다. <a href="index.html">2D 홈페이지에서 둘러보기</a></p></noscript>')
change('3d.html', '<script type="module" src="src/main.js"></script>', '''<script type="module">
import('./src/main.js').catch(error => { console.error('3D startup failed', error); window.__joyBootFail?.(); });
</script>''')
change('3d.html', "  window.__joyBoot = function (msg) {", '''  window.__joyBootFail = function () {
    clearTimeout(bootTimer);
    var el = document.getElementById('boot');
    if (!el) { el = document.createElement('div'); el.id = 'boot'; el.innerHTML = '<div class="box"></div>'; document.body.append(el); }
    el.classList.remove('done'); el.setAttribute('role', 'alert');
    el.querySelector('.box').innerHTML = '<b>3D 화면을 준비하지 못했습니다</b><p>연결 상태나 브라우저의 그래픽 지원을 확인한 뒤 다시 열어 주세요.</p><p><a href="3d.html?q=low">가벼운 화질로 다시 열기</a> · <a href="index.html">2D 홈페이지 보기</a></p>';
  };
  window.__joyBoot = function (msg) {''')
change('3d.html', "    document.getElementById('bootMsg').textContent = msg;", "    var text = document.getElementById('bootMsg'); if (text) text.textContent = msg;")
change('3d.html', '<canvas id="world" tabindex="0" aria-label="Joyhouse 3D 집. 끌어서 둘러보고, 바닥을 눌러 걷습니다."></canvas>', '''<canvas id="world" tabindex="0" aria-label="Joyhouse 3D 집. 끌어서 둘러보고, 바닥을 눌러 걷습니다."></canvas>
<script>document.getElementById('world').addEventListener('webglcontextlost', function (event) { event.preventDefault(); window.__joyBootFail?.(); });</script>''')
change('3d.html', '  noscript { position:', '  @media(prefers-reduced-motion:reduce){#boot{transition:none}#boot .bar i{animation:none;width:100%}}\n  noscript { position:')
print('Updated 3D recovery, explicit shared presence, and location choices.')
