// Coordinates are in garden metres. Both the poster and WebGL use this model.
export const view = {eye:[11,13,17],target:[0,0.95,0],width:19.8,aspect:1.62,sky:"#243957"};
export const houses = [
  {id:"about", name:"소개 · 사랑채", href:"about.html", x:-2.9,z:-2.35,w:4.2,d:2.5,roof:"#425a62",accent:"#bc6044"},
  {id:"work",name:"작업실",href:"work.html",x:3.6,z:-2.25,w:3.25,d:2.2,roof:"#59726d",accent:"#446e68"},
  {id:"library",name:"서재와 글",href:"journal.html",x:-4.4,z:2.05,w:2.65,d:1.8,roof:"#655e62",accent:"#a17549"}
];
// Each stop has a visible landmark, an approach point on the footpath and a pin above it.
export const stops = [
  ...houses.map(h=>({...h,gate:[h.x,h.z+h.d/2+.64],pinHeight:2.55})),
  {id:"travel",name:"여행·중국",href:"travel.html",x:-1.55,z:3.76,gate:[-1.52,3.35],pinHeight:1.67},
  {id:"lab",name:"AI 실험실",href:"lab.html",x:4.62,z:2.65,gate:[2.65,2.15],pinHeight:2.05}
];
export const spawn = {x:0.35,z:2.45};
export const dogScale = 2.45;

function tint(hex, k) {
  const n=parseInt(hex.slice(1),16);
  return "#" + [n>>16,(n>>8)&255,n&255].map(v=>Math.max(0,Math.min(255,Math.round(v*k))).toString(16).padStart(2,"0")).join("");
}
export function builder(){
  const faces=[];
  let zone="";
  function face(points,color){faces.push({points,color,zone});}
  function block(x,y,z,w,h,d,c) {
    const X=w/2,Z=d/2;
    const base=[[-X,-Z],[X,-Z],[X,Z],[-X,Z]];
    prism(x,y,z,base,h,c);
  }
  function prism(x,y,z,outline,h,c) {
    const low=outline.map(([a,b])=>[x+a,y,z+b]),high=low.map(([a,b,c])=>[a,b+h,c]);
    face(high,c);
    for(let i=0;i<low.length;i++){const j=(i+1)%low.length;
      const dx=low[j][0]-low[i][0],dz=low[j][2]-low[i][2];
      const light=.83+.09*(dx-dz)/(Math.hypot(dx,dz)||1);
      face([low[i],low[j],high[j],high[i]],tint(c,light));
    }
  }
  function oval(x,y,z,rx,rz,c,height=.018,segments=12){
    prism(x,y,z,Array.from({length:segments},(_,i)=>[rx*Math.cos(i*2*Math.PI/segments),rz*Math.sin(i*2*Math.PI/segments)]),height,c);
  }
  function crown(x,y,z,r,h,color,rotation=0) {
    const rings=[[0,0],[.70,.15],[1,.43],[.83,.72],[.36,.94],[0,1]].map(([rad,l],j)=>
      Array.from({length:7},(_,i)=>{const a=i*2*Math.PI/7+rotation+(j%2)*.17;return [x+r*rad*Math.cos(a),y+h*l,z+r*rad*Math.sin(a)];}));
    for(let j=0;j<rings.length-1;j++)for(let i=0;i<7;i++){const k=(i+1)%7;
      const light=.83+.14*j/4+.09*Math.cos(i*.90+rotation);
      face([rings[j][i],rings[j][k],rings[j+1][k]],tint(color,light));face([rings[j][i],rings[j+1][k],rings[j+1][i]],tint(color,light+.025));
    }
  }
  return {faces,face,block,prism,oval,crown,setZone(value){zone=value;}};
}

export function makeGarden(){
  const b=builder(),{block,prism,oval,crown,face}=b;
  const island=[[-7.8,-4.25],[-6.9,-5.1],[6.8,-5.1],[7.8,-4.2],[7.8,4.1],[6.85,5.1],[-6.75,5.1],[-7.8,4.12]];
  // Taper the floating rock into faceted strata visible along the front edge.
  const layers=[[1,.02],[1,-.25],[.92,-.63],[.72,-1.04],[.44,-1.28]];
  const slate=["#568476","#45696d","#374e66","#38465b"];
  for(let j=0;j<layers.length-1;j++){
    const [a,y0]=layers[j],[c,y1]=layers[j+1];
    for(let i=0;i<island.length;i++){
      const p=island[i],q=island[(i+1)%island.length];
      face([[p[0]*a,y0,p[1]*a],[q[0]*a,y0,q[1]*a],[q[0]*c,y1,q[1]*c],[p[0]*c,y1,p[1]*c]],tint(slate[j],.78+.045*i));
    }
  }
  prism(0,-.08,0,island,.10,"#82a68a");
  block(.4,.012,.13,13.1,.033,1.05,"#d8bd98");block(.37,.016,2.4,1.1,.04,4.9,"#d8bd98");
  for(let i=0;i<6;i++)oval(.36+Math.sin(i*2)*.08,.06,.72+i*.72,.39,.20,i%2?"#bfbaa9":"#cdc8b5",.04,7);
  const pond=[[0,-1.28],[1.7,-1.16],[2.18,-.3],[1.66,1.13],[.15,1.55],[-1.65,1.2],[-2.1,.1],[-1.47,-.98]];
  prism(4.18,.015,2.38,pond,.07,"#899c84");prism(4.18,.087,2.38,pond.map(([x,z])=>[x*.90,z*.87]),.012,"#48acba");
  for(let i=0;i<5;i++)block(3.25+(i%3)*.76,.107,2.02+(i>>1)*.45,.45,.01,.035,"#b9dad0");
  // A small wooden crossing on the rim of the pond.
  for(let i=0;i<9;i++)block(2.63,.19+Math.sin(i*Math.PI/8)*.10,1.18+i*.21,1,.12,.198,"#b38862");
  for(const x of [2.14,3.13]){block(x,.51,2.02,.06,.06,1.92,"#865e43");for(const z of [1.15,2.03,2.88])block(x,.18,z,.09,.42,.09,"#885e43");}
  for(const h of houses){
    const {x,z,w,d,roof,accent}=h; b.setZone(h.id);
    block(x+.20,.018,z+.16,w+.72,.025,d+.78,"#92a57b");
    block(x,.046,z,w+.42,.21,d+.46,"#b8b3a0");block(x,.25,z,w+.23,.13,d+.29,"#d4c6a8");
    block(x,.38,z,w,1.30,d,"#e7d9b9");
    block(x,.39,z+d/2+.16,w+.20,.115,.45,"#99744f");
    block(x,.06,z+d/2+.58,w*.40,.12,.48,"#beb9a5");
    block(x,.17,z+d/2+.43,w*.42,.12,.4,"#cfc8b2");
    const front=z+d/2+.026;
    for(let i=0;i<4;i++)block(x-w/2+i*w/3,.38,front,.11,1.38,.15,"#885d45");
    for(let bay=0;bay<3;bay++){const cx=x-w/2+(bay+.5)*w/3,ww=w*.25;
      block(cx,.60,front+.014,ww,.82,.038,bay===1?accent:"#ffd797");
      for(let n=-1;n<=1;n++)block(cx+n*ww*.26,.65,front+.045,.035,.7,.037,"#d6c29e");
      for(const y of [.87,1.15])block(cx,y,front+.047,ww,.045,.035,"#dbc9a6");
    }
    for(const side of [-1,1])for(const end of [-1,1])block(x+side*w*.49,.37,z+end*d*.49,.12,1.40,.12,"#805440");
    for(const depth of [-.3,.3])block(x+w/2+.012,.73,z+d*depth,.045,.61,d*.21,"#95a39b");
    block(x,1.62,z,w+.18,.11,d+.18,accent);
    // Separate roof panels give the eave a curved silhouette and a visible ridge.
    const H=2.48, half=w/2+.45, deep=d/2+.48,ridge=w*.38;
    for(const side of [-1,1]){
      const row=t=>Array.from({length:13},(_,i)=>{const a=i/6-1;return [x+a*(ridge+(half-ridge)*t),H-.94*t+.25*t*t+.16*Math.pow(Math.abs(a),4)*t,z+side*deep*t];});
      for(let band=0;band<4;band++){const p=row(band/4),q=row((band+1)/4);
        for(let i=0;i<12;i++)face([p[i],p[i+1],q[i+1],q[i]],tint(roof,(side===1?1.08:.91)+(i%2)*.055-band*.018));
      }
      const q=row(1);
      for(let i=0;i<12;i++)face([q[i],q[i+1],[q[i+1][0],q[i+1][1]-.11,q[i+1][2]],[q[i][0],q[i][1]-.11,q[i][2]]],tint(roof,.70));
    }
    for(const side of [-1,1])face([[x+side*ridge,H,z],[x+side*half,1.95,z+deep],[x+side*half,1.95,z-deep]],tint(roof,.84));
    block(x,H-.025,z,ridge*2+.22,.115,.16,tint(roof,1.19));
    b.setZone("");
  }
  // Garden wall, trees, stone lamps and a cluster of glazed jars.
  block(-.25,.03,-4.58,12.2,.61,.20,"#ddd1b5");block(-.25,.64,-4.58,12.34,.13,.37,"#76817a");
  for(const x of [-6,-4,-2,0,2,4,5.8])block(x,.05,-4.58,.13,.62,.23,"#a88c6f");
  const trees=[[-6.55,-3.2,1.15,"#639578"],[-5.7,-4.25,.76,"#809966"],[-.55,-4.15,1.06,"#db9d6b"],[6.25,-2.9,1.06,"#63886a"],[6.7,.1,.8,"#95ab6a"],[-6.45,2.2,.83,"#cd8896"],[5.7,3.55,.70,"#829b62"]];
  for(const [x,z,r,c] of trees){
    oval(x+.18,.025,z+.14,r,r*.67,"#8ca477",.023);
    block(x,.02,z,r*.23,r*1.55,r*.21,"#846d4d");
    crown(x,r*.9,z,r*.9,r*1.55,c,.22);crown(x-r*.43,r*.94,z+.1,r*.64,r*.91,tint(c,.96),1);
    crown(x+r*.38,r*1.24,z-.03,r*.65,r,c,.7);
  }
  for(const [x,z] of [[-1.48,.68],[1.14,-.44],[-5.6,.28],[1.12,3.65]]){
    block(x,.04,z,.26,.13,.26,"#aaa895");block(x,.17,z,.14,.40,.14,"#c2bda7");
    block(x,.55,z,.32,.22,.32,"#fff1af");block(x,.77,z,.42,.10,.42,"#64766c");
  }
  for(const [x,z,r] of [[6.12,1.7,.4],[5.65,3.33,.33],[1.98,3.37,.28],[-6.28,3.68,.28],[-6,3.49,.20]])crown(x,.028,z,r,r*.95,"#a4a398");
  for(const [x,z,r] of [[4.8,-.75,.2],[5.28,-.65,.27],[5.01,-.31,.19]]){crown(x,.04,z,r,r*1.85,"#8e6953");oval(x,.04+r*1.7,z,r*.65,r*.65,"#6d5143",.05);}
  // A moon gate frames the path. Each stone is a separate visible facet.
  const gx=-1.55,gz=3.76;
  b.setZone("travel");
  oval(gx,.03,gz,.84,.44,"#8e9e97",.12,12);
  for(let j=0;j<16;j++){
    const a=(j/16)*2*Math.PI,c=((j+1)/16)*2*Math.PI;
    const p=(t,r,z)=>[gx+Math.cos(t)*r,1.02+Math.sin(t)*r,z];
    const front=gz+.12,back=gz-.12;
    face([p(a,.83,front),p(c,.83,front),p(c,.61,front),p(a,.61,front)],j%4===0?"#ffdd9b":"#eac895");
    face([p(a,.83,back),p(c,.83,back),p(c,.83,front),p(a,.83,front)],"#b69984");
    face([p(a,.61,front),p(c,.61,front),p(c,.61,back),p(a,.61,back)],"#b09578");
  }
  // An open book and a lantern on a small timber deck over the pond.
  b.setZone("lab");
  const px=4.62,pz=2.65;
  for(let j=0;j<8;j++)block(px-.88+j*.25,.18,pz,.24,.13,1.55,"#ab7859");
  for(const x of [px-.77,px+.77])for(const z of [pz-.59,pz+.59])block(x,.07,z,.14,.24,.14,"#815d53");
  block(px,.31,pz,.24,.64,.22,"#855f4e");block(px,.92,pz,1.05,.10,.66,"#a27254");
  face([[px-.60,1.25,pz-.36],[px,1.06,pz-.36],[px,1.06,pz+.36],[px-.60,1.25,pz+.36]],"#f8ddaa");
  face([[px,1.06,pz-.36],[px+.60,1.23,pz-.36],[px+.60,1.23,pz+.36],[px,1.06,pz+.36]],"#fff2cb");
  for(const dir of [-1,1])for(let i=0;i<3;i++){
    const z=pz-.18+i*.15;
    face([[px+dir*.13,1.109,z],[px+dir*.48,1.215,z],[px+dir*.48,1.215,z+.027],[px+dir*.13,1.109,z+.027]],"#b38b6e");
  }
  b.setZone("");
  // Amber paper lanterns and violet mineral seams carry the twilight palette onto the island.
  for(const [x,z] of [[-5.15,.01],[1.48,.31],[6.03,2.35],[-2.57,3.83]]){
    block(x,.06,z,.064,1.52,.064,"#775c52");block(x+.16,1.54,z,.38,.055,.055,"#89684e");
    block(x+.32,1.41,z,.025,.14,.025,"#bd9776");
    oval(x+.32,1.13,z,.16,.16,"#ffcd85",.29,8);oval(x+.32,1.39,z,.16,.16,"#9c6354",.044,8);
  }
  for(const [x,y,z,r] of [[-5,-.52,4.46,.20],[4.8,-.46,4.58,.16],[7.20,-.35,1.6,.23],[-5.45,-.42,4.39,.12]]){
    crown(x,y-.54,z,r,.72,"#9e9cce");
  }
  return b.faces;
}

export function makeTori() {
  const b = builder();
  const {crown, block, face} = b;
  const fur = "#d89953", cream = "#f0c488", dark = "#342820";
  // Mark rigid parts so the live figure can wag and trot; the poster uses the resting pose.
  crown(0,.16,-.06,.225,.39,fur);
  crown(0,.19,.09,.218,.37,cream,.3);
  for (const [side,x] of [["L",-.14],["R",.14]]) {
    for (const [end,z] of [["back",-.17],["front",.16]]) {
      b.setZone(end+side);
      block(x,.075,z,.092,.18,.104,fur);
      crown(x,.018,z+.016,.084,.135,cream);
    }
  }
  b.setZone("tail");
  crown(0,.36,-.257,.080,.16,fur);
  crown(0,.458,-.294,.105,.16,cream,.4);
  b.setZone("");
  crown(0,.38,.20,.24,.40,cream,.1);
  for (const x of [-.19,.19]) {
    crown(x,.33,.195,.103,.286,"#b87742");
    crown(x,.32,.22,.093,.14,"#c98b50",.2);
  }
  crown(0,.63,.20,.187,.17,"#edbc79");
  crown(0,.45,.386,.129,.159,"#f5d29e",.1);
  block(0,.545,.496,.084,.056,.047,dark);
  for (const x of [-.102,.102]) {
    block(x,.588,.377,.049,.055,.043,dark);
    block(x+.009,.622,.401,.013,.013,.009,"#fff7e6");
  }
  block(0,.466,.434,.051,.046,.026,"#d78179");
  block(0,.389,.103,.429,.09,.117,"#178879");
  face([[-.128,.411,.291],[.138,.411,.291],[.022,.226,.318]],"#078d85");
  return b.faces;
}
