import { createDirect } from './direct.js';
// 실시간 접속자 — 공개 MQTT 브로커(WebSocket)로 같은 3D 집에 들어온 사람끼리 위치·이름표·한마디를 주고받는다.
// 서버를 따로 두지 않는다. 주고받는 것은 무작위 접속 번호, 동네 이름표, 가상 공간 좌표, 말풍선 글뿐이다.
// 공개 브로커라 누구나 같은 주제를 읽을 수 있으므로 개인정보는 보내지 않는다.
const LIB = 'https://cdn.jsdelivr.net/npm/mqtt@5.10.1/dist/mqtt.esm.js';
const BROKERS = window.JH_BROKERS || ['wss://broker.emqx.io:8084/mqtt', 'wss://broker.hivemq.com:8884/mqtt'];
const TOPIC = 'joyhouse-toripapa/3d/v1';

const clean = (s, n) => String(s ?? '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, n);
const num = (v, lo, hi) => (typeof v === 'number' && Number.isFinite(v) && v >= lo && v <= hi ? v : null);

function myId() {
  try {
    let v = sessionStorage.getItem('joyhouse.pid');
    if (!v) { v = Math.random().toString(36).slice(2, 10); sessionStorage.setItem('joyhouse.pid', v); }
    return v;
  } catch { return Math.random().toString(36).slice(2, 10); }
}

// onPeer({ id, label, x, z, yaw, say, sid }) · onLeave(id) · onStatus('on' | 'off')
export function createPresence({ bounds, onPeer, onLeave, onStatus: report, onDirect = () => {} }) {
  const id = myId();
  const onStatus = s => { if (window.JH_DEBUG) console.info('[presence]', id, s); report(s); };
  let client = null, pending = null, retry = null;
  let enabled = false, generation = 0;
  const knownPeers = new Set();
  const direct = createDirect(id, (who, packet) => new Promise((resolve, reject) => {
    if (!enabled || !client?.connected) return reject(Error('연결이 끊겼습니다. 다시 연결된 뒤 보내 주세요.'));
    client.publish(`${TOPIC}/dm/${who}`, JSON.stringify(packet), { qos: 0, retain: false }, error => error ? reject(error) : resolve());
  }), onDirect);

  let got = 0;
  function onMessage(topic, buf) {
    if (!enabled) return;
    if (window.JH_DEBUG && ++got % 5 === 1) console.info('[presence] recv', id, got, topic);
    if (buf.length > 9000) return;
    let m;
    try { m = JSON.parse(buf.toString()); } catch { return; }
    if (!m || typeof m !== 'object') return;
    if (topic === `${TOPIC}/dm/${id}`) { direct.accept(m); return; }
    if (topic.endsWith('/bye')) { const who = clean(m.i ?? buf.toString(), 16); if (who && who !== id) onLeave(who); return; }
    const who = clean(m.i, 16);
    if (!who || who === id) return;
    const x = num(m.x, bounds.x0, bounds.x1), z = num(m.z, bounds.z1, bounds.z0);
    if (x == null || z == null) return;
    knownPeers.add(who);
    direct.remember(who, m.k);
    try { onPeer({ id: who, label: clean(m.l, 12) || '방문러', x, z, yaw: num(m.y, -10, 10) ?? 0, say: clean(m.s, 40), sid: num(m.n, 0, 1e9) ?? 0 }); } catch (e) { if (window.JH_DEBUG) console.warn('[presence] peer', e); }
  }

  async function connect(token) {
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

  function send(s) {
    if (!enabled || !client?.connected) return;
    client.publish(`${TOPIC}/p`, JSON.stringify({ v: 1, i: id, k: direct.publicKey, l: s.label, x: +s.x.toFixed(2), z: +s.z.toFixed(2), y: +s.yaw.toFixed(2), s: s.say || undefined, n: s.sid || undefined }));
  }
  addEventListener('pagehide', stop);
  // Offline by default. Only the informed visitor choice calls start().
  return { id, start, stop, send, sendDirect: direct.send, canChat: direct.available,
    get enabled() { return enabled; }, get online() { return enabled && !!client?.connected; } };
}
