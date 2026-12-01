const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const { EventEmitter } = require('node:events');
const path = require('node:path');
const root = path.join(__dirname, '..');
let calls = 0, publishes = [], clients = [], statuses = [], callbacks = {};
class Client extends EventEmitter {
  constructor() { super(); this.options = {}; this.connected = false; this.ended = false; clients.push(this); }
  end() { this.ended = true; this.connected = false; }
  publish(topic, data) { publishes.push({topic,data}); }
  subscribe() {}
}
const context = {
  window: {}, sessionStorage: {getItem(){return 'test-id';}}, Math, Date, JSON, Set,
  console, setTimeout, clearTimeout,
  addEventListener(type, fn) { callbacks[type] = fn; },
  createDirect() { return { publicKey:{},send(){},available(){return true;},remember(){},forget(){},accept(){} }; },
  loadMqtt: async () => ({default:{connect(){calls++;return new Client();}}}),
};
let source = fs.readFileSync(path.join(root,'src/core/presence.js'),'utf8')
  .replace("import { createDirect } from './direct.js';",'')
  .replace('export function createPresence','function createPresence')
  .replace('await import(LIB)','await loadMqtt()');
vm.createContext(context); vm.runInContext(source, context);
const presence = context.createPresence({bounds:{x0:-10,x1:10,z1:-10,z0:10},onPeer(){},onLeave(){},onStatus:s=>statuses.push(s)});
const flush = () => new Promise(resolve => setImmediate(resolve));
(async()=>{
  await flush(); assert.equal(calls,0,'initial browsing must not connect'); assert.equal(presence.enabled,false);
  presence.send({label:'test',x:0,z:0,yaw:0}); assert.equal(publishes.length,0);
  presence.start(); await flush(); assert.equal(calls,1,'explicit opt-in initiates broker');
  clients[0].connected = true; clients[0].emit('connect'); await flush();
  assert.equal(presence.online,true); presence.send({label:'test',x:0,z:0,yaw:0}); assert.equal(publishes.length,1);
  presence.stop(); assert.equal(presence.enabled,false); assert.equal(presence.online,false); assert.equal(clients[0].ended,true);
  const afterStop = publishes.length; presence.send({label:'test',x:0,z:0,yaw:0}); assert.equal(publishes.length,afterStop,'revoked presence cannot publish');
  presence.start(); presence.stop(); await flush(); assert.equal(calls,1,'cancel before library completion must not open a broker');
  presence.start(); await flush(); assert.equal(calls,2); presence.stop(); await flush();
  assert.equal(clients[1].ended,true,'pending connection must be cancelled'); assert.equal(presence.online,false);
  const hometown = fs.readFileSync(path.join(root,'src/core/hometown.js'),'utf8');
  assert.ok(!/ipwho\.is|ipapi\.co|byIP\(/.test(hometown),'no automatic IP lookup code remains');
  const html = fs.readFileSync(path.join(root,'3d.html'),'utf8');
  assert.ok(html.includes("import('./src/main.js').catch")); assert.ok(html.includes('webglcontextlost'));
  console.log('PASS: offline default, explicit opt-in, revoke, in-flight cancellation, no IP lookup, 3D recovery hooks.');
})().catch(error=>{presence.stop();console.error(error);process.exitCode=1;});
