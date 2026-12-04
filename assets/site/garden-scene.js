import * as THREE from "../three-r180/three.module.min.js";
import {makeGarden,makeTori,view,houses,spawn} from "./garden-model.js";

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

export function mountGarden(stage, onLost) {
  const renderer = new THREE.WebGLRenderer({alpha:false,antialias:true,powerPreference:"low-power"});
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(view.sky);
  const camera=new THREE.OrthographicCamera(-view.width/2,view.width/2,view.width/view.aspect/2,-view.width/view.aspect/2,.1,80);
  camera.position.fromArray(view.eye);camera.lookAt(...view.target);camera.updateMatrixWorld();
  const garden=batch(makeGarden()), dog=batch(makeTori());
  dog.position.set(spawn.x,.09,spawn.z);
  scene.add(garden,dog);
  const canvas=renderer.domElement;
  canvas.tabIndex=0;
  canvas.setAttribute("role","group");canvas.setAttribute("aria-label","토리와 정원 산책");
  canvas.setAttribute("aria-describedby","garden-help");
  stage.prepend(canvas);
  const controller=new AbortController(), events={signal:controller.signal};
  const keys=new Set(),ray=new THREE.Raycaster(),pointer=new THREE.Vector2();
  const status=document.getElementById("garden-status");
  let path=[],raf=0,previous=0,visible=true,lastRoom=null,dead=false;
  const validKey=/^(Arrow(Up|Left|Down|Right)|[wasd])$/;
  const wake=()=>{if(!raf&&!dead&&visible&&!document.hidden)raf=requestAnimationFrame(frame);};
  function stop() {keys.clear();path=[];cancelAnimationFrame(raf);raf=0;previous=0;}
  function nearest() {
    return houses.find(h=>Math.hypot(dog.position.x-h.x,dog.position.z-h.z-h.d/2-.48)<1.12);
  }
  function frame(now) {
    raf=0;
    const dt=previous?Math.min((now-previous)/1000,.06):1/60;previous=now;
    let dx=0,dz=0;
    if(keys.size) {
      const sx=Number(keys.has("ArrowRight")||keys.has("d"))-Number(keys.has("ArrowLeft")||keys.has("a"));
      const sy=Number(keys.has("ArrowDown")||keys.has("s"))-Number(keys.has("ArrowUp")||keys.has("w"));
      dx=sx*.84+sy*.54; dz=-sx*.54+sy*.84;
    } else if(path.length) {dx=path[0].x-dog.position.x;dz=path[0].z-dog.position.z;}
    const distance=Math.hypot(dx,dz);
    if(distance) {
      const length=keys.size?dt*3.35:Math.min(distance,dt*3.35);
      const x=dog.position.x+dx/distance*length,z=dog.position.z+dz/distance*length;
      if(walkable(x,dog.position.z))dog.position.x=x;
      if(walkable(dog.position.x,z))dog.position.z=z;
      dog.rotation.y=Math.atan2(dx,dz);
      if(!keys.size && (distance<=length+.002 || Math.hypot(x-dog.position.x,z-dog.position.z)>.01))path.shift();
    } else if(path.length)path.shift();
    dog.position.y=Math.abs(dog.position.x-2.63)<.5 && dog.position.z>1 && dog.position.z<3.02?.38:.09;
    const room=nearest();
    if((room?.id||"")!==lastRoom){
      if(lastRoom!==null)status.textContent=room?room.name+" 입구입니다. Enter로 들어가세요.":"정원을 산책하고 있습니다.";
      lastRoom=room?.id||"";
    }
    renderer.render(scene,camera);
    if(keys.size||path.length)wake();else previous=0;
  }
  function resize(){const width=stage.clientWidth,height=stage.clientHeight;if(!width||!height)return;
    renderer.setPixelRatio(Math.min(devicePixelRatio||1,1.5));renderer.setSize(width,height,false);wake();}
  canvas.addEventListener("keydown",e=>{
    if(e.ctrlKey||e.metaKey||e.altKey)return;
    if(validKey.test(e.key)){e.preventDefault();keys.add(e.key);path=[];wake();}
    if(e.key==="Enter" && nearest()){e.preventDefault();location.assign(nearest().href);}
  },events);
  canvas.addEventListener("keyup",e=>{keys.delete(e.key);},events);
  canvas.addEventListener("blur",stop,events);
  let down=null;
  canvas.addEventListener("pointerdown",e=>{down={x:e.clientX,y:e.clientY};},events);
  canvas.addEventListener("pointercancel",()=>{down=null;},events);
  canvas.addEventListener("pointerup",e=>{
    if(!down||Math.hypot(e.clientX-down.x,e.clientY-down.y)>9){down=null;return;}down=null;
    const rect=canvas.getBoundingClientRect();
    pointer.set(2*(e.clientX-rect.left)/rect.width-1,1-2*(e.clientY-rect.top)/rect.height);
    ray.setFromCamera(pointer,camera);
    const hit=ray.intersectObject(garden,false)[0];if(!hit)return;
    const h=houses.find(h=>h.id===garden.userData.zones[hit.faceIndex]);
    if(h){location.assign(h.href);return;}
    path=pathTo(dog.position,hit.point);wake();
  },events);
  const sizeObserver=new ResizeObserver(resize);sizeObserver.observe(stage);
  const visibility=new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;if(!visible)stop();else wake();});
  visibility.observe(stage);
  document.addEventListener("visibilitychange",()=>{if(document.hidden)stop();else wake();},events);
  canvas.addEventListener("webglcontextlost",e=>{e.preventDefault();onLost();},events);
  function destroy(){dead=true;stop();controller.abort();sizeObserver.disconnect();visibility.disconnect();
    for(const m of [garden,dog]){m.geometry.dispose();m.material.dispose();}
    renderer.dispose();renderer.forceContextLoss();canvas.remove();}
  resize();
  try {renderer.render(scene,camera);}catch(e){destroy();throw e;}
  return {destroy,canvas};
}
