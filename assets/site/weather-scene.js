import * as T from "../three-r180/three.module.min.js";

const tau = Math.PI * 2;
function randomSequence() {
  let seed = 121;
  return () => (seed = Math.imul(1664525,seed)+1013904223 >>> 0)/4294967296;
}

// Batch the small architectural details by primitive, including the lights.
function village(festive,month) {
  const group = new T.Group(), rand = randomSequence();
  const box = new T.BoxGeometry(), sphere = new T.SphereGeometry(1,12,9);
  const cone = new T.ConeGeometry(1,1,12), drum = new T.CylinderGeometry(1,1,1,64);
  const taper = new T.CylinderGeometry(.36,1,1,12);
  const batches = new Map(), glow = [];
  const ivory = 0xfff1ce, gold = 0xffb63c, snow = 0xf5fcff, wood = 0x612f2f, ink = 0x192039;
  const frame = new T.Object3D(), part = new T.Object3D();
  function place(x=0,y=0,z=0,turn=0,s=1) {
    frame.position.set(x,y,z);
    frame.rotation.y = turn;
    frame.scale.setScalar(s);
    frame.updateMatrix();
  }
  function put(geo,color,x,y,z,w,h,d,angle=0,lit=false) {
    part.position.set(x,y,z);
    part.rotation.z = angle;
    part.scale.set(w,h,d);
    part.updateMatrix();
    const matrix = frame.matrix.clone().multiply(part.matrix);
    if (!batches.has(geo)) batches.set(geo,[[],[]]);
    batches.get(geo)[+lit].push({matrix,color});
  }
  const ball = (c,x,y,z,r,lit=false) => put(sphere,c,x,y,z,r,r,r,0,lit);
  function light(x,y,z,size) {
    const p = new T.Vector3(x,y,z).applyMatrix4(frame.matrix);
    glow.push(p.x,p.y,p.z,size*frame.scale.x);
  }
  const surface = festive ? snow : 0x77b8a0;
  place();
  for (const [y,r,h,c] of [[-2.45,2.75,.14,ink],[-2.34,2.84,.1,gold],[-2.13,2.74,.35,0x62282c],[-1.96,2.8,.056,0xffdb80],[-1.85,2.89,.14,wood],[-1.77,2.91,.06,gold],[-1.67,2.88,.17,surface]]) {
    put(drum,c,0,y,0,r,h,r);
  }
  for (let i=0;i<96;i++) {
    const a = i*tau/96;
    ball(gold,2.75*Math.sin(a),-2.13,2.75*Math.cos(a),i%4 ? .022 : .047,true);
  }
  const floor = -1.58;
  for (let i=0;i<35;i++) {
    const a = i*tau/35;
    put(sphere,surface,2.57*Math.sin(a),floor,2.57*Math.cos(a),.33,.04+rand()*.14,.32);
  }
  function shadow(r) {
    put(sphere,festive?0xadbed7:0x40907b,0,.008,0,r,.02,r*.75);
  }
  function cabin(x,z,rot,s,c) {
    place(x,floor,z,rot,s);
    shadow(1.12);
    put(box,c,0,.69,0,1.54,1.37,1.32);
    put(box,c,0,1.34,0,1.08,1.08,1.3,Math.PI/4);
    const roof = festive ? snow : 0x405578;
    for (const side of [-1,1]) {
      const a = -side*Math.PI/4;
      put(box,wood,.48*side,1.69,0,1.52,.16,1.77,a);
      put(box,roof,.51*side,1.8,0,1.53,.17,1.81,a);
      for (let i=0;i<8;i++) {
        const u = i*.126;
        ball(i%2?gold:ivory,u*side,2.14-u,.91,.038,true);
        light(u*side,2.14-u,.91,.32);
      }
      put(box,wood,side*.72,.66,.68,.11,1.34,.09);
      put(box,0xffc05b,side*.78,.78,0,.04,.53,.67,0,true);
      put(box,wood,side*.81,.78,0,.04,.55,.05);
      put(box,wood,side*.81,.78,0,.04,.045,.7);
      put(box,ivory,side*.48,.75,.68,.36,.55,.08,0,true);
      put(box,wood,side*.48,.75,.74,.04,.58,.04);
      put(box,wood,side*.48,.75,.74,.38,.04,.04);
      put(box,roof,side*.48,.45,.76,.43,.09,.18);
      light(side*.48,.77,.78,1.07);
    }
    put(box,wood,0,.5,.7,.47,1,.1);
    put(box,0xffb044,0,.75,.77,.27,.31,.04,0,true);
    ball(gold,.13,.39,.78,.038);
    put(box,wood,.51,1.96,-.33,.26,.86,.3);
    put(box,roof,.51,2.4,-.33,.35,.14,.39);
    ball(wood,0,1.58,.68,.242);
    ball(ivory,0,1.58,.82,.18,true);
    light(0,1.58,.9,.95);
  }
  function hanok(x,z,turn,scale) {
    place(x,floor,z,turn,scale);
    shadow(1.52);
    put(box,0x62718a,0,.12,0,2.64,.24,1.51);
    put(box,wood,0,.27,0,2.45,.1,1.4);
    put(box,ivory,0,.87,0,2.24,1.12,1.14,0,true);
    for(let i=-6;i<=6;i++) {
      const thick=i%3===0;
      put(box,wood,i*.185,.87,0,thick?.088:.025,1.18,1.21);
      if (thick && i<6) light((i+1.5)*.185,.89,.63,1.12);
    }
    for(const y of [.53,1.04,1.19,1.34]) put(box,wood,0,y,0,2.25,.034,1.2);
    for(let j=0;j<10;j++) {
      const t=j/9;
      put(box,j%2?0x344869:0x283a59,0,1.46+t*.24+t*t*.31,0,3.16-t*1.42,.095,1.97-t*1.77);
    }
    for(const sign of [-1,1]) {
      put(box,ink,sign*1.36,1.54,0,.63,.10,2.03,sign*.32);
      put(box,0x657992,sign*.93,2.05,0,.4,.105,.19,sign*.26);
      ball(0xff8a45,sign*1.27,1.23,.75,.145,true);
      light(sign*1.27,1.23,.8,.94);
    }
  }
  function garden() {
    hanok(-1.36,.02,.48,.79);
    hanok(1.43,-.18,-.46,.74);
    const leaves=month<3 ? [0xc1edee,0x6aacb1,0xd2edf1] : month<6 ?
      [0xff9eb8,0xfec1bc,0xffe2dd] : month<9 ? [0x5bb983,0x208974,0xaacf6f] : [0xe25538,0xffab36,0xffc666];
    place(0,floor,-1.43);
    put(drum,wood,0,1.25,0,.18,2.5,.18);
    for(let i=0;i<15;i++) {
      const a=i*2.4,r=.43+rand()*.96, x=Math.cos(a)*r,z=Math.sin(a)*r*.66;
      const y=3.78-r*.65+rand()*.45;
      put(drum,wood,x/2,2.12,z/2,.073,1.64,.073,-x*.65);
      for(let k=0;k<7;k++){
        const off=rand()-.5;
        ball(leaves[(i+k)%3],x+off*.67,y+rand()*.32,z+rand()*.44,.29+rand()*.24);
      }
      ball(ivory,x,y-.48,z,.059,true);
      light(x,y-.48,z,.65);
    }
    place(0,floor,.5);
    put(drum,0x3c91ad,0,.021,0,1.2,.045,.68);
    for(let i=0;i<13;i++){
      const a=i*tau/13;
      put(sphere,0x8f99a0,1.17*Math.sin(a),.04,.68*Math.cos(a),.21,.106,.157);
    }
    for(let i=0;i<21;i++){
      const a=rand()*tau,r=1.36+rand()*.28;
      const x=r*Math.sin(a),z=r*Math.cos(a)*.66;
      ball(0x20786b,x,.125,z,.19);
      ball(leaves[i%3],x,.298,z,.064);
    }
  }
  if (festive) {
    cabin(-1.56,.05,.46,.92,0xc54235);
    cabin(1.55,.22,-.5,.85,0x278b96);
    cabin(1.08,-1.58,-.2,.79,0xc46333);
    cabin(-1.03,-1.55,.17,.74,0x5089a0);
  } else garden();
  function pine(x,z,h,main=false) {
    place(x,floor,z,0,h);
    shadow(.29);
    put(drum,wood,0,.115,0,.044,.23,.044);
    const layers = main ? 6 : 4;
    for (let i=0;i<layers;i++) {
      const y=.14+i*(.64/(layers-1)), r=.291-.18*i/(layers-1), height=i===layers-1?.22:.27;
      const geo = i===layers-1? cone:taper;
      put(geo,i%2?0x197365:0x0d5652,0,y+height/2,0,r,height,r);
      if (festive) put(geo,snow,0,y+height/2+.042,0,r*(main?.81:.93),height*.84,r*(main?.81:.93));
      if (!main) continue;
      const n = Math.ceil(95*r);
      for (let k=0;k<n;k++) {
        const a = k*tau/n+i, u = Math.sin(a), v=Math.cos(a);
        const x=r*.99*u, z=r*.99*v, b=y+.021+.019*Math.cos(4*a);
        ball(k%3 ? 0xffd277 : 0xfffbe3,x,b,z,.009,true);
        light(x,b,z,.10);
        if (!(k%2)) ball([0xe21b38,0xffb322,0x3486d3,0xd83267][Math.floor(rand()*4)],x*.95,b+.035,z*.95,.018);
      }
    }
    if (main) {
      const star = new T.Shape();
      for (let i=0;i<10;i++) {
        const a = i*Math.PI/5, r=i%2?.038:.083;
        star[i?"lineTo":"moveTo"](Math.sin(a)*r,Math.cos(a)*r);
      }
      const shape = new T.ExtrudeGeometry(star,{depth:.012,bevelThickness:.007,bevelSize:.003,bevelSegments:1});
      put(shape,0xffe991,0,1.045,0,1,1,1,0,true);
      light(0,1.045,.05,.45);
    }
  }
  for (const p of [[-2.34,-.83,2.1],[-1.94,-1.49,2.5],[2.33,-.72,2.31],[1.95,-1.45,2.68],[-.44,-2.34,2.92],[.4,-2.35,2.35],[-2.18,1.03,1.05],[2.12,1.15,1.29]]) pine(...p);
  if (festive) pine(0,-.17,3.64,true);
  for (let i=0;festive && i<7;i++) {
    const a=rand()*tau;
    place(Math.cos(a)*1.11,floor,Math.sin(a)*.39+1.01,a,.17+.21*rand());
    put(box,i%2 ? 0xb81e3c : gold,0,.5,0,1,1,1);
    put(box,ivory,0,.51,0,1.01,1.02,.155);
    put(box,ivory,0,.51,0,.155,1.02,1.01);
  }
  for (const side of [-1,1]) {
    place(side*1.81,floor,1.46);
    shadow(.32);
    put(drum,ink,0,.63,0,.045,1.26,.045);
    put(drum,ink,0,.15,0,.097,.3,.097);
    put(drum,ink,0,1.15,0,.145,.085,.145);
    put(box,ivory,0,1.35,0,.22,.32,.22,0,true);
    put(cone,ink,0,1.59,0,.235,.23,.235);
    ball(gold,0,1.73,0,.045);
    light(0,1.35,.14,1.18);
    for (let i=0;i<6;i++) {
      const a = .92+.17*i;
      place(side*2.59*Math.sin(a),floor,2.59*Math.cos(a),side*a);
      put(box,wood,0,.24,0,.116,.48,.116);
      put(box,ivory,0,.49,0,.15,.08,.15);
      if (i<5) for (const y of [.16,.36]) put(box,wood,side*.22,y,-.017,.46,.065,.068);
    }
  }
  // Tori, the small brown poodle at the gate.
  place(-.35,floor,1.97,.32);
  shadow(.47);
  for (const x of [-.114,.114]) {
    for (const z of [-.13,.12]) ball(0x934926,x,.135,z,.116);
    put(sphere,0x723323,x*2,.5,.09,.13,.21,.136);
  }
  ball(0xae582a,0,.29,0,.224);
  put(drum,0xe63142,0,.392,0,.226,.087,.226);
  ball(0xc17539,0,.583,.132,.26);
  for (const x of [-.113,.113]) {
    ball(0x20151a,x,.604,.367,.046);
    ball(0xffffff,x+.009,.62,.405,.014,true);
  }
  ball(0xf9c787,0,.51,.381,.113);
  ball(0x20151a,0,.54,.478,.047);
  if (festive) {
    put(cone,0xd41734,-.05,.928,.13,.226,.38,.226,.32);
    put(drum,snow,0,.766,.13,.24,.095,.24);
    ball(snow,-.114,1.118,.13,.085);
  }
  for (const [geo,sets] of batches) sets.forEach((items,lit) => {
    if (!items.length) return;
    const material = lit ? new T.MeshBasicMaterial() : new T.MeshStandardMaterial({roughness:.65});
    const mesh = new T.InstancedMesh(geo,material,items.length);
    items.forEach(({matrix,color},i) => {
      mesh.setMatrixAt(i,matrix);
      mesh.setColorAt(i,new T.Color(color));
    });
    group.add(mesh);
  });
  group.add(lights(glow));
  return group;
}

function lights(points) {
  const geometry = new T.BufferGeometry();
  const buffer = new T.InterleavedBuffer(new Float32Array(points),4);
  geometry.setAttribute("position",new T.InterleavedBufferAttribute(buffer,3,0));
  geometry.setAttribute("diameter",new T.InterleavedBufferAttribute(buffer,1,3));
  return new T.Points(geometry,new T.ShaderMaterial({
    transparent:true,depthWrite:false,blending:T.AdditiveBlending,
    uniforms:{pixels:{value:1},time:{value:0}},
    vertexShader:`
      attribute float diameter;
      uniform float pixels,time;
      varying float pulse;
      void main(){
        pulse=.8+.2*sin(time*2.+position.x*8.+position.y*21.);
        gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
        gl_PointSize=diameter*pixels;
      }`,
    fragmentShader:`
      varying float pulse;
      void main(){
        float r=length(gl_PointCoord-.5);
        gl_FragColor=vec4(1.,.55,.14,pulse*pow(max(0.,1.-2.*r),3.));
      }`
  }));
}

function glass() {
  const globe = new T.Mesh(new T.SphereGeometry(3.36,88,50,0,tau,0,2.12),
    new T.ShaderMaterial({
      transparent:true,depthWrite:false,side:T.DoubleSide,
      vertexShader:`
        varying vec3 n;
        void main(){
          n=normalMatrix*normal;
          gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
        }`,
      fragmentShader:`
        varying vec3 n;
        void main(){
          vec3 v=normalize(n);
          float rim=pow(1.-abs(v.z),3.);
          vec2 p=v.xy;
          float glint = smoothstep(.91,.96,length(p))*(1.-smoothstep(.96,.98,length(p)));
          glint*=pow(max(0.,dot(normalize(p),vec2(-.72,.694))),35.);
          float shine=pow(max(0.,dot(v,normalize(vec3(-.56,.71,.43)))),70.);
          float strip=pow(max(0.,dot(v,normalize(vec3(.91,.20,.36)))),38.);
          gl_FragColor=vec4(mix(vec3(.42,.74,1.),vec3(1.),rim+glint+shine),
            .04+rim*.54+glint*.55+shine*.31+strip*.23);
        }`
    }));
  globe.renderOrder=5;
  return globe;
}

// Weather moves through the full viewport, in front of and behind the glass.
function particles() {
  const rand = randomSequence(), positions = [];
  for (let i=0;i<1450;i++) positions.push(rand(),rand(),rand());
  const g = new T.BufferGeometry();
  g.setAttribute("position",new T.Float32BufferAttribute(positions,3));
  const points = new T.Points(g,new T.ShaderMaterial({
    transparent:true,depthWrite:false,depthTest:false,
    uniforms:{time:{value:0},scale:{value:1},mode:{value:0},wind:{value:0},count:{value:1}},
    vertexShader:`
      uniform float time,scale,mode,wind,count;
      varying float alpha;
      void main(){
        vec3 p=position;
        float speed=.13+p.z*.28;
        bool rain=mode==2.;
        float fall=rain ? speed*2.6 : mode==1. ? speed*.23 : -.003;
        float dx=mode==0. ? 0. : -time*wind*.0015+sin(time*.8+p.z*20.)*(rain?.002:.017);
        vec2 xy=fract(p.xy+vec2(dx,-time*fall));
        alpha=(.24+.64*p.z)*(.7+.3*sin(p.x*200.+time*1.5));
        if (mode==0. && p.z<.9) xy=p.xy;
        if (mode==0. && xy.y<.35) alpha*=.24;
        if (float(gl_VertexID)>count) alpha=0.;
        gl_Position=vec4(xy*2.-1.,0.,1.);
        gl_PointSize=scale*(rain ? 16. : mode==1. ? 1.+6.*p.z*p.z : 1.+2.*p.z+step(.976,p.z)*9.);
      }`,
    fragmentShader:`
      uniform float mode;
      varying float alpha;
      void main(){
        vec2 p=gl_PointCoord-.5;
        if(mode==2.) p.x=(p.x+p.y*.17)*13.;
        float r=length(p);
        float a=mode==1. ? 1.-smoothstep(.15,.5,r) : max(0.,1.-2.*r);
        if (mode==0.) a+=max(0.,1.-min(abs(p.x),abs(p.y))*32.)*max(0.,1.-r*2.);
        gl_FragColor=vec4(1.,.98,.9,alpha*a);
      }`
  }));
  points.frustumCulled=false;
  points.renderOrder=10;
  return points;
}

export function mount(host, festive, paused) {
  const renderer = new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:"low-power"});
  const canvas = renderer.domElement;
  const scene = new T.Scene(), camera = new T.OrthographicCamera(-5,5,5,-5,.1,60);
  camera.position.set(0,4.2,16);
  camera.lookAt(0,0,0);
  const month = new Date(Date.now()+32400000).getUTCMonth()+1;
  const town = village(festive,month), shell = glass(), bits = particles();
  const glow = town.children.at(-1).material.uniforms, drops = bits.material.uniforms;
  const light = new T.DirectionalLight(0xffebcf,2.25);
  light.position.set(4,7,5);
  const ambient = new T.HemisphereLight(0xddeaff,0xffbbcc,1.65);
  const back = new T.DirectionalLight(0x98cdff,2);
  back.position.set(-4,3,-5);
  scene.add(town,shell,bits,ambient,light,back);
  let width,height,visible=true,failed=false,frame=0,last=0,time=0,drag=null,yaw=0,target=0,rest=0;
  function draw() {
    town.rotation.y=yaw+.105*Math.sin(time*.44);
    glow.time.value=drops.time.value=time;
    renderer.render(scene,camera);
  }
  function size() {
    width=host.clientWidth; height=host.clientHeight;
    if (!width || !height || failed) return;
    const ratio=Math.min(devicePixelRatio,1.65,1750/Math.max(width,height));
    renderer.setPixelRatio(ratio);
    renderer.setSize(width,height,false);
    const compact=matchMedia("(max-width: 760px), (max-aspect-ratio: 10/11)").matches;
    const px=compact ? Math.min(width*.129,height*.058) : Math.min(width*.073,height*.099);
    const cx=width*(compact?.5:.718), cy=height*(compact?.326:.514);
    Object.assign(camera,{left:-cx/px,right:(width-cx)/px,top:cy/px,bottom:(cy-height)/px});
    camera.updateProjectionMatrix();
    glow.pixels.value=ratio*px;
    drops.scale.value=ratio*(compact?.8:1);
    draw();
  }
  function tick(now) {
    frame=0;
    if (!visible || paused || document.hidden || failed) return;
    if (now-last>=32) {
      time+=Math.min(.08,(now-last)/1000);
      last=now;
      yaw+=(target-yaw)*.14;
      draw();
    }
    frame=requestAnimationFrame(tick);
  }
  function start() {
    if (!frame && visible && !paused && !document.hidden && !failed) frame=requestAnimationFrame(tick);
  }
  const observer = new IntersectionObserver(([e])=>{visible=e.isIntersecting;start();});
  observer.observe(host);
  document.addEventListener("visibilitychange",start);
  const resize = new ResizeObserver(size);
  resize.observe(host);
  canvas.addEventListener("webglcontextlost",()=>{
    failed=true;
    host.classList.remove("live");
    canvas.remove();
    observer.disconnect();
    resize.disconnect();
  });
  canvas.addEventListener("pointerdown",e=>{
    drag={x:e.clientX,yaw:target};
    canvas.setPointerCapture(e.pointerId);
  });
  canvas.addEventListener("pointermove",e=>{
    if (drag) target=drag.yaw+(e.clientX-drag.x)*.009;
    else if (e.pointerType==="mouse" && !paused) target=rest+.6*(e.clientX/width-.68);
    if (paused && drag) {yaw=target;draw();}
  });
  canvas.addEventListener("lostpointercapture",()=>{drag=null;rest=target;});
  size();
  host.append(canvas);
  host.classList.add("live");
  start();
  return {
    pause(value) {paused=value;start();},
    setWeather(sky,phase,wind) {
      const rain = sky==="rain" || sky==="storm";
      drops.mode.value=rain?2:sky==="snow"?1:0;
      drops.wind.value=Math.min(35,wind);
      drops.count.value=rain?1450:sky==="snow"?900:sky==="clear"?530:160;
      ambient.color.set(rain?0xa3c4fe:sky==="fog"?0xffffff:0xddeaff);
      light.color.set(phase==="dusk"?0xffbb85:rain?0xb6d8ff:0xffebcf);
      light.intensity=phase==="day"?2.45:1.87;
      if (!failed) draw();
    }
  };
}
