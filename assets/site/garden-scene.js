import * as THREE from "../three-r180/three.module.min.js";
import {makeGarden,makeTori,view,houses,spawn,dogScale} from "./garden-model.js";

function batch(faces) {
  const positions = [], colors = [], zones = [];
  const color = new THREE.Color();
  for (const face of faces) {
    color.set(face.color);
    for (let i=1;i<face.points.length-1;i++) {
      positions.push(...face.points[0], ...face.points[i], ...face.points[i+1]);
      for (let vertex=0;vertex<3;vertex++) colors.push(color.r,color.g,color.b);
      zones.push(face.zone);
    }
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions,3));
  geometry.setAttribute("color", new THREE.Float32BufferAttribute(colors,3));
  const mesh = new THREE.Mesh(geometry,new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide}));
  mesh.userData.zones=zones;
  return mesh;
}

function walkable(x,z) {
  if (Math.abs(x)>7.13 || Math.abs(z)>4.12) return false;
  if (houses.some(h=>Math.abs(x-h.x)<h.w/2+.20 && Math.abs(z-h.z)<h.d/2+.20)) return false;
  const pond=((x-4.17)/1.99)**2+((z-2.54)/1.33)**2;
  return pond>=1 || Math.abs(x-2.63)<.40;
}

// Touch targets route around buildings. At this scale a small four-neighbour grid suffices.
function pathTo(from,to) {
  const step=.38, key=(i,j)=>i+","+j;
  const start=[Math.round(from.x/step),Math.round(from.z/step)];
  const end=[Math.round(to.x/step),Math.round(to.z/step)];
  if (!walkable(end[0]*step,end[1]*step)) return [];
  const queue=[start], parents=new Map([[key(...start),null]]);
  for(let head=0;head<queue.length;head++){
    const [i,j]=queue[head];
    if(i===end[0] && j===end[1]) {
      let node=[i,j];const path=[];
      while(parents.get(key(...node))) {path.push({x:node[0]*step,z:node[1]*step});node=parents.get(key(...node));}
      return path.reverse();
    }
    for(const [di,dj] of [[0,1],[1,0],[0,-1],[-1,0]]){
      const next=[i+di,j+dj], id=key(...next);
      if(!parents.has(id)&&walkable(next[0]*step,next[1]*step)){parents.set(id,[i,j]);queue.push(next);}
    }
  }
  return [];
}

const roamSpots = [[-1.3,2.65],[1.65,.55],[-.8,.15],[.55,3.4]];
const joints = {frontL:[-.14,.24,.16],frontR:[.14,.24,.16],backL:[-.14,.24,-.17],backR:[.14,.24,-.17],tail:[0,.36,-.257]};

function makePoodle() {
  const root = new THREE.Group(), parts = {}, faces = makeTori();
  root.scale.setScalar(dogScale);
  for (const name of ["", ...Object.keys(joints)]) {
    const pivot = joints[name] || [0,0,0];
    const mesh = batch(faces.filter(f => f.zone === name));
    mesh.geometry.translate(-pivot[0],-pivot[1],-pivot[2]);
    mesh.position.fromArray(pivot);
    root.add(mesh);
    parts[name] = mesh;
  }
  return {root, parts};
}

export function mountGarden(stage, onLost) {
  const renderer = new THREE.WebGLRenderer({antialias:true,powerPreference:"low-power"});
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(view.sky);
  const half = view.width / 2;
  const camera = new THREE.OrthographicCamera(-half,half,half/view.aspect,-half/view.aspect,.1,80);
  camera.position.fromArray(view.eye);
  camera.lookAt(...view.target);
  camera.updateMatrixWorld();

  const garden = batch(makeGarden()), {root:dog, parts} = makePoodle();
  const colored = hex => new THREE.MeshBasicMaterial({color:hex});
  const ball = new THREE.Group();
  const shell = new THREE.Mesh(new THREE.IcosahedronGeometry(.21,1),colored("#f06836"));
  const stripe = new THREE.Mesh(new THREE.TorusGeometry(.202,.032,6,18),colored("#fff1b0"));
  ball.add(shell,stripe);
  const shadow = new THREE.Mesh(new THREE.CircleGeometry(1,18),colored("#88996f"));
  shadow.rotation.x = -Math.PI/2;
  shadow.scale.set(.45,.58,1);
  dog.position.set(spawn.x,.08,spawn.z);
  ball.visible = false;
  scene.add(garden,shadow,dog,ball);
  const canvas = renderer.domElement;
  canvas.tabIndex = 0;
  canvas.setAttribute("role","group");
  canvas.setAttribute("aria-label","토리와 정원 산책");
  canvas.setAttribute("aria-describedby","garden-help");
  stage.prepend(canvas);
  const status = document.getElementById("garden-status");
  const enter = document.getElementById("garden-enter");
  const pins = [...stage.querySelectorAll("[data-room]")];
  const controller = new AbortController(), events = {signal:controller.signal};
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const keys = new Set();
  const ray = new THREE.Raycaster(), pointer = new THREE.Vector2();
  let selected = null, atDoor = null, path = [], mode = "roam", spot = 0;
  let clock = 0, restUntil = .25, hopUntil = 0, flight = 0, flightFrom = null, target = null;
  let previous = 0, raf = 0, visible = true, dead = false;
  let lastPick = -1;
  const speed = 4.35;
  const animate = () => { if (!dead && !raf && visible && !document.hidden) raf=requestAnimationFrame(frame); };
  function pause() { keys.clear();cancelAnimationFrame(raf);raf=0;previous=0; }
  function setDoor(room) {
    if ((atDoor?.id || "") === (room?.id || "")) return;
    atDoor=room;
    enter.hidden=!room;
    if (room) {
      enter.href=room.href;
      enter.textContent=room.name+" 들어가기 →";
      status.textContent="토리가 "+room.name+" 앞에 도착했어요.";
    }
  }
  function clearSelection() {
    selected=null;ball.visible=false;target=null;flightFrom=null;
    for (const pin of pins) pin.removeAttribute("aria-current");
    setDoor(null);
  }
  function door(room) { return {x:room.x,z:room.z+room.d/2+.64}; }
  function throwBall(point) {
    target=point;
    flightFrom={x:dog.position.x,y:dog.position.y+.85,z:dog.position.z};
    flight=0;ball.visible=true;
    path=pathTo(dog.position,point);
    animate();
  }
  function choose(id) {
    const room=houses.find(h=>h.id===id);
    if (!room) return;
    clearSelection();
    selected=room;
    for (const pin of pins) if (pin.dataset.room===id) pin.setAttribute("aria-current","true");
    mode="fetch";
    keys.clear();
    status.textContent=room.name+" 쪽으로 공을 던졌어요. 토리가 달려갑니다!";
    throwBall(door(room));
  }
  function surprise() {
    lastPick=lastPick<0 ? Math.floor(Math.random()*houses.length) : (lastPick+1+Math.floor(Math.random()*(houses.length-1)))%houses.length;
    choose(houses[lastPick].id);
  }
  function nearDoor() {
    return houses.find(h=>{const p=door(h);return Math.hypot(dog.position.x-p.x,dog.position.z-p.z)<.85;});
  }
  function advance(dx,dz,length) {
    const distance=Math.hypot(dx,dz);
    if (distance<.004) return false;
    const x=dog.position.x+dx/distance*length,z=dog.position.z+dz/distance*length;
    const oldX=dog.position.x,oldZ=dog.position.z;
    if(walkable(x,oldZ))dog.position.x=x;
    if(walkable(dog.position.x,z))dog.position.z=z;
    dog.rotation.y=Math.atan2(dx,dz);
    return Math.hypot(dog.position.x-oldX,dog.position.z-oldZ)>.001;
  }
  function walk(dt) {
    if (keys.size) {
      const sx=Number(keys.has("ArrowRight")||keys.has("d"))-Number(keys.has("ArrowLeft")||keys.has("a"));
      const sy=Number(keys.has("ArrowDown")||keys.has("s"))-Number(keys.has("ArrowUp")||keys.has("w"));
      return advance(sx*.84+sy*.54,-sx*.54+sy*.84,dt*speed);
    }
    if (!path.length) return false;
    const dx=path[0].x-dog.position.x,dz=path[0].z-dog.position.z;
    const distance=Math.hypot(dx,dz),step=Math.min(distance,dt*(mode==="roam"?2.7:speed));
    const moved=advance(dx,dz,step);
    if (distance<=step+.002 || !moved) path.shift();
    return moved;
  }
  function play(dt) {
    clock+=dt;
    if (mode==="roam" && !reduced.matches && !path.length && clock>=restUntil) {
      const [x,z]=roamSpots[spot++%roamSpots.length];
      path=pathTo(dog.position,{x,z});
      restUntil=Infinity;
    }
    const moving=walk(dt);
    if (mode==="roam" && !path.length && restUntil===Infinity) { restUntil=clock+.8;hopUntil=clock+.55; }
    if (mode==="manual") setDoor(nearDoor() || null);
    if (target && flightFrom) {
      flight=Math.min(1,flight+dt*1.65);
      const t=flight;
      ball.position.set(flightFrom.x+(target.x-flightFrom.x)*t,(1-t)*flightFrom.y+.31*t+Math.sin(Math.PI*t)*1.55,flightFrom.z+(target.z-flightFrom.z)*t);
      ball.rotation.z=clock*5;
      if (t===1) flightFrom=null;
    }
    if (mode==="fetch" && !path.length && !flightFrom) {
      ball.visible=false;
      hopUntil=clock+.7;
      if (selected && nearDoor()?.id===selected.id) { mode="arrived";setDoor(selected); }
      else { mode="roam";restUntil=clock+2;clearSelection(); }
    }
    const bridge=Math.abs(dog.position.x-2.63)<.5 && dog.position.z>1 && dog.position.z<3.02;
    const stride=Math.sin(clock*15),bounce=moving ? Math.abs(stride)*.14 : 0;
    const cheer=Math.max(0,hopUntil-clock);
    dog.position.y=(bridge ? .35 : .08)+bounce+(cheer?Math.abs(Math.sin(cheer*Math.PI/.35))*.34:0);
    shadow.position.set(dog.position.x,bridge ? .324 : .075,dog.position.z);
    parts.frontL.rotation.x=parts.backR.rotation.x=moving?stride*.55:0;
    parts.frontR.rotation.x=parts.backL.rotation.x=-parts.frontL.rotation.x;
    parts.tail.rotation.z=Math.sin(clock*(moving||cheer?16:9))*.62;
    dog.rotation.z=moving?stride*.027:0;
  }
  function frame(now) {
    raf=0;
    if (!previous || now-previous>=30) {
      const dt=previous?Math.min((now-previous)/1000,.12):1/30;
      previous=now;play(dt);renderer.render(scene,camera);
    }
    if (!reduced.matches || keys.size || path.length || flightFrom || hopUntil>clock) animate();
    else previous=0;
  }
  function resize() {
    if(!stage.clientWidth||!stage.clientHeight)return;
    renderer.setPixelRatio(Math.min(devicePixelRatio||1,1.5));
    renderer.setSize(stage.clientWidth,stage.clientHeight,false);
    previous=0;animate();
  }
  for (const pin of pins) pin.addEventListener("click",event=>{
    if (event.ctrlKey||event.metaKey||event.shiftKey||event.altKey) return;
    event.preventDefault();
    choose(pin.dataset.room);
  },events);
  canvas.addEventListener("keydown",event=>{
    if(event.ctrlKey||event.metaKey||event.altKey)return;
    if (/^(Arrow(Up|Left|Down|Right)|[wasd])$/.test(event.key)) {
      event.preventDefault();
      if (mode!=="manual") { clearSelection();mode="manual";path=[];status.textContent="방향키로 토리와 산책 중이에요."; }
      keys.add(event.key);animate();
    }
    if(event.key==="Enter" && atDoor){event.preventDefault();location.assign(atDoor.href);}
  },events);
  canvas.addEventListener("keyup",e=>keys.delete(e.key),events);
  canvas.addEventListener("blur",()=>keys.clear(),events);
  let down=null;
  canvas.addEventListener("pointerdown",e=>{down={x:e.clientX,y:e.clientY};},events);
  canvas.addEventListener("pointercancel",()=>{down=null;},events);
  canvas.addEventListener("pointerup",e=>{
    if(!down||Math.hypot(e.clientX-down.x,e.clientY-down.y)>9){down=null;return;}
    down=null;
    const rect=canvas.getBoundingClientRect();
    pointer.set(2*(e.clientX-rect.left)/rect.width-1,1-2*(e.clientY-rect.top)/rect.height);
    ray.setFromCamera(pointer,camera);
    const hit=ray.intersectObject(garden,false)[0];
    if(!hit)return;
    const room=houses.find(h=>h.id===garden.userData.zones[hit.faceIndex]);
    if(room){choose(room.id);return;}
    if(!walkable(hit.point.x,hit.point.z))return;
    clearSelection();mode="fetch";status.textContent="토리가 공을 쫓아가요!";
    throwBall({x:hit.point.x,z:hit.point.z});
  },events);
  const sizeObserver=new ResizeObserver(resize);sizeObserver.observe(stage);
  const visibility=new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;if(!visible)pause();else animate();});
  visibility.observe(stage);
  document.addEventListener("visibilitychange",()=>{if(document.hidden)pause();else animate();},events);
  reduced.addEventListener("change",animate,events);
  canvas.addEventListener("webglcontextlost",e=>{e.preventDefault();onLost();},events);
  function destroy() {
    dead=true;pause();clearSelection();controller.abort();sizeObserver.disconnect();visibility.disconnect();
    scene.traverse(o=>{if(o.isMesh){o.geometry.dispose();o.material.dispose();}});
    renderer.dispose();renderer.forceContextLoss();canvas.remove();
  }
  resize();
  try {play(0);renderer.render(scene,camera);} catch(error){destroy();throw error;}
  return {destroy,canvas,surprise};
}
