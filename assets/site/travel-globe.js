// A near-side perspective view of a unit sphere. The camera is close enough
// for the horizon to frame both East and Southeast Asia. The local world atlas supplies the coastlines.
const rad=Math.PI/180, distance=1.155, horizon=1/distance, scale=Math.sqrt(distance**2-1);
const radius=350, center=390, centerLat=21;
const sin=Math.sin, cos=Math.cos;
function xyz([lon,lat]){
  const a=lon*rad,b=lat*rad;
  return [sin(a)*cos(b),sin(b),cos(a)*cos(b)];
}
function camera(lon,lat){
  const a=lon*rad,b=lat*rad, ca=cos(a),sa=sin(a),cb=cos(b),sb=sin(b);
  return ([x,y,z])=>{
    const w=x*sa+z*ca, depth=w*cb+y*sb;
    const k=radius*scale/(distance-depth);
    return [center+k*(x*ca-z*sa),center-k*(y*cb-w*sb),depth];
  };
}
function circle(g,x,y,r,fill,stroke){
  g.beginPath();g.arc(x,y,r,0,Math.PI*2);
  if(fill){g.fillStyle=fill;g.fill();}
  if(stroke){g.strokeStyle=stroke;g.lineWidth=1.5;g.stroke();}
}
function line(g,points,color,width,fill){
  g.beginPath();
  points.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));
  if(fill){g.fillStyle=fill;g.fill();}
  g.strokeStyle=color;g.lineWidth=width;g.stroke();
}
function gradient(g,stops,x=320,y=245){
  const grad=g.createRadialGradient(x,y,5,center,center,radius);
  stops.forEach(([t,c])=>grad.addColorStop(t,c));
  return grad;
}
// Convert the polygon atlas to a land mask only once. Inverse perspective
// samples the visible surface at every pixel, including near the curved limb.
function surface(countries){
  const mask=document.createElement('canvas');
  mask.width=1800;mask.height=1440;
  const pen=mask.getContext('2d');
  for(const c of countries){
    for(const ring of c.rings){
      if(!ring.some(([x,y])=>x>57&&x<172&&y>-18&&y<72)) continue;
      const outline=ring.map(([x,y])=>[(x-58)*16,(72-y)*16]);
      line(pen,outline,'#89aea5',1.2,['China','Malaysia'].includes(c.name)?'#44796f':'#315e60');
    }
  }
  const pixels=pen.getImageData(0,0,mask.width,mask.height).data;
  const base=document.createElement('canvas');
  base.width=base.height=center*2;
  const g=base.getContext('2d'), dest=g.createImageData(base.width,base.height);
  const tilt=centerLat*rad;
  for(let j=-radius;j<=radius;j++) for(let i=-radius;i<=radius;i++){
    const r2=(i*i+j*j)/(radius*radius);
    if(r2>1)continue;
    const t=(distance-Math.sqrt(1-r2))/(1+r2/(scale*scale));
    const x=i*t/(radius*scale),y=-j*t/(radius*scale),z=distance-t;
    const lon=114+Math.atan2(x,z*cos(tilt)-y*sin(tilt))/rad;
    const lat=Math.asin(y*cos(tilt)+z*sin(tilt))/rad;
    const src=4*(Math.floor((72-lat)*16)*mask.width+Math.floor((lon-58)*16));
    const off=4*((j+center)*base.width+i+center);
    const spec=Math.max(0,1-Math.min(Math.abs(lon-5*Math.round(lon/5)),Math.abs(lat-5*Math.round(lat/5)))*14);
    const light=.86-.29*i/radius-.23*j/radius-.23*r2;
    for(let n=0;n<3;n++){
      const col=pixels[src+3]>100?pixels[src+n]:[18,61,81][n];
      dest.data[off+n]=col*light+spec*17+Math.pow(r2,13)*45;
    }
    dest.data[off+3]=255;
  }
  g.putImageData(dest,0,0);
  circle(g,center,center,radius,gradient(g,[[0,'#add7d512'],[.91,'#10394800'],[1,'#83edef60']]),'#9acaca');
  return base;
}
function arc(a,b){
  const start=xyz(a),end=xyz(b);
  const angle=Math.acos(Math.min(1,start.reduce((sum,x,i)=>sum+x*end[i],0)));
  return Array.from({length:81},(_,i)=>{
    const t=i/80, h=1+sin(Math.PI*t)*Math.min(.062,angle*.26);
    return start.map((x,n)=>h*(x*sin(angle*(1-t))+end[n]*sin(angle*t))/sin(angle));
  });
}
export function mount(canvas,pause,trips,places,countries,reduced,advance){
  const ctx=canvas.getContext('2d'), base=surface(countries), project=camera(114,centerLat);
  const nodes=Object.fromEntries(Object.entries(places).map(([name,p])=>[name,project(xyz(p))]));
  const paths=trips.map(t=>t.route.slice(1).map((name,j)=>arc(places[t.route[j]],places[name]).map(project)));
  let visible=false,paused=reduced.matches,timer=0,last=0,frame=0,index=0;
  function draw(){
    ctx.clearRect(0,0,780,780);
    ctx.save();ctx.shadowColor='#88eaf67a';ctx.shadowBlur=24;ctx.drawImage(base,0,0);ctx.restore();
    const trip=trips[index],segments=paths[index], total=segments.length;
    const phase=Math.min(.9999,timer/8500);
    const durations=segments.map(p=>Math.max(95,Math.hypot(p[0][0]-p[80][0],p[0][1]-p[80][1])));
    let offset=phase*durations.reduce((a,b)=>a+b,0),active=0;
    while(active<total-1&&offset>durations[active]) offset-=durations[active++];
    const step=Math.min(79,Math.floor(offset/durations[active]*80));
    ctx.setLineDash([6,7]);
    for(const route of paths) line(ctx,route[0],'#cae8df73',2);
    ctx.setLineDash([]);
    segments.forEach((p,i)=>{
      line(ctx,p,'#ffcf8177',3);
      if(i<=active)line(ctx,i===active?p.slice(0,step+1):p,'#ffdf92',4);
    });
    const focus=trip.labels || trip.route.slice(0,2);
    for(const name of new Set(trip.route)){
      const [x,y,z]=nodes[name];
      if(z<horizon)continue;
      circle(ctx,x,y,7,'#ffdb96','#ffefc7');
      if(!focus.includes(name))continue;
      circle(ctx,x,y,14+3*sin(timer/280),'#ffce6c20','#ffce6c99');
      const east=name==='인천'||name==='쿠알라룸푸르';
      const up=['청두','다롄','인천','페낭'].includes(name);
      const tx=x+(east?20:-21), ty=y+(up?-22:41);
      ctx.font='bold 30px "Noto Sans KR",sans-serif';ctx.textAlign=east?'left':'right';
      ctx.strokeStyle='#112f39';ctx.lineWidth=8;ctx.lineJoin='round';
      ctx.strokeText(name,tx,ty);ctx.fillStyle='#ffffed';ctx.fillText(name,tx,ty);
    }
    const p=segments[active], [x,y]=p[step], [nx,ny]=p[step+1];
    ctx.save();ctx.translate(x,y);ctx.rotate(Math.atan2(ny-y,nx-x));
    ctx.shadowColor='#0009';ctx.shadowBlur=6;
    line(ctx,[[23,0],[3,-4],[-8,-21],[-13,-21],[-8,-4],[-17,-3],[-21,-9],[-24,-9],[-23,0],[-24,9],[-21,9],[-17,3],[-8,4],[-13,21],[-8,21],[3,4],[23,0]],'#c78a45',1.4,'#fff4d6');
    ctx.restore();
  }
  function loop(now){
    if(last&&now-last>32){
      timer+=Math.min(now-last,100);last=now;
      if(timer>=9500)advance();
      else draw();
    } else if(!last)last=now;
    frame=requestAnimationFrame(loop);
  }
  function sync(){
    cancelAnimationFrame(frame);last=0;
    pause.hidden=false;pause.textContent=paused?'▶ 자동 재생':'Ⅱ 일시 정지';
    if(visible&&!paused&&!document.hidden)frame=requestAnimationFrame(loop);
  }
  const stop=()=>{paused=true;sync();};
  pause.onclick=()=>{paused=!paused;sync();};
  reduced.addEventListener('change',e=>{if(e.matches)stop();});
  document.addEventListener('visibilitychange',sync);
  new IntersectionObserver(([e])=>{visible=e.isIntersecting;sync();}).observe(canvas);
  return {stop,setTrip(n){index=n;timer=paused?2300:0;draw();}};
}
