import * as THREE from "../three-r180/three.module.min.js";

// Paint the far landscape once per resize. Only the fireflies and doorstep light move.
export function nightGarden(scene, stops) {
  const sky=document.createElement("canvas");
  const backdrop=new THREE.CanvasTexture(sky);
  backdrop.colorSpace=THREE.SRGBColorSpace;
  backdrop.generateMipmaps=false;
  backdrop.minFilter=THREE.LinearFilter;
  scene.background=backdrop;
  function resize(width,height) {
    const scale=Math.min(1,1500/Math.max(width,height));
    sky.width=Math.max(1,Math.round(width*scale));sky.height=Math.max(1,Math.round(height*scale));
    const w=sky.width,h=sky.height,ctx=sky.getContext("2d");
    let seed=1729;
    const random=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;};
    const grad=ctx.createLinearGradient(0,0,0,h);
    for(const [at,color] of [[0,"#10223d"],[.32,"#334f70"],[.57,"#887d99"],[.69,"#d2a59a"],[.83,"#8298a4"],[1,"#314d66"]])grad.addColorStop(at,color);
    ctx.fillStyle=grad;ctx.fillRect(0,0,w,h);
    const mx=w*.785,my=h*.266,r=Math.min(w,h)*.045;
    const halo=ctx.createRadialGradient(mx,my,r*.8,mx,my,r*4.8);
    halo.addColorStop(0,"rgba(255,218,164,.42)");halo.addColorStop(1,"rgba(255,214,171,0)");
    ctx.fillStyle=halo;ctx.fillRect(mx-5*r,my-5*r,10*r,10*r);
    for(let i=0;i<135;i++){
      const x=random()*w,y=random()*h*.61,rr=.3+random()*1.15;
      ctx.globalAlpha=.25+.62*random();ctx.fillStyle=i%5?"#fff3d8":"#a8e9ec";
      ctx.beginPath();ctx.arc(x,y,rr,0,Math.PI*2);ctx.fill();
      if(i%17===0){ctx.fillRect(x-rr*3,y-.46,rr*6,.92);ctx.fillRect(x-.46,y-rr*3,.92,rr*6);}
    }
    ctx.globalAlpha=1;ctx.fillStyle="#ffecbf";ctx.beginPath();ctx.arc(mx,my,r,0,Math.PI*2);ctx.fill();
    ctx.save();ctx.clip();ctx.fillStyle="#e7cba277";
    for(let i=0;i<13;i++){ctx.beginPath();ctx.arc(mx+(random()*2-1)*r,my+(random()*2-1)*r,(.035+random()*.13)*r,0,2*Math.PI);ctx.fill();}
    ctx.restore();
    // Layered mountain silhouettes leave a clear skyline around the floating house.
    for(const [level,amplitude,color,phase] of [[.72,.085,"#958ba3",1.4],[.77,.065,"#778497",.2],[.84,.069,"#5c7988",2.8],[.94,.067,"#405f73",1.8]]){
      ctx.beginPath();ctx.moveTo(0,h);
      for(let i=0;i<=96;i++){
        const u=i/96, ridge=Math.sin(u*11+phase)*.44+Math.sin(u*23+phase*3)*.27+Math.sin(u*39+phase)*.16+random()*.09;
        ctx.lineTo(u*w,(level+ridge*amplitude)*h);
      }
      ctx.lineTo(w,h);ctx.closePath();ctx.fillStyle=color;ctx.fill();
    }
    backdrop.needsUpdate=true;
  }
  const dot=document.createElement("canvas");dot.width=dot.height=32;
  const dc=dot.getContext("2d"),fade=dc.createRadialGradient(16,16,0,16,16,16);
  fade.addColorStop(0,"#fffde9");fade.addColorStop(.16,"#fff8bc");fade.addColorStop(.4,"#ffd077aa");fade.addColorStop(1,"#ffd07700");
  dc.fillStyle=fade;dc.fillRect(0,0,32,32);
  const glow=new THREE.CanvasTexture(dot);
  const count=32,xyz=new Float32Array(count*3);
  const geo=new THREE.BufferGeometry(),attribute=new THREE.BufferAttribute(xyz,3);
  geo.setAttribute("position",attribute);
  const motes=new THREE.Points(geo,new THREE.PointsMaterial({map:glow,color:"#ffe9a5",size:8,sizeAttenuation:false,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));
  motes.frustumCulled=false;
  const haloRing=new THREE.Mesh(new THREE.RingGeometry(.43,.5,36),new THREE.MeshBasicMaterial({color:"#ffe1a0",transparent:true,opacity:.78,depthWrite:false,side:THREE.DoubleSide}));
  haloRing.rotation.x=-Math.PI/2;haloRing.visible=false;
  scene.add(motes,haloRing);
  function update(time,room,reduced) {
    const t=reduced?0:time;
    for(let i=0;i<count;i++){
      const stop=stops[i%stops.length],a=i*2.41+t*.26;
      xyz[3*i]=stop.gate[0]+Math.cos(a)*(.38+(i%5)*.23);
      xyz[3*i+1]=.45+(i%7)*.18+Math.sin(i*1.7+t*1.12)*.26;
      xyz[3*i+2]=stop.gate[1]+Math.sin(a)*.76;
    }
    attribute.needsUpdate=true;
    haloRing.visible=Boolean(room);
    if(room){haloRing.position.set(room.gate[0],room.id==="learn" ? .36 : .095,room.gate[1]);haloRing.scale.setScalar(1.18+.13*Math.sin(t*2.5));}
  }
  function dispose(){backdrop.dispose();glow.dispose();motes.geometry.dispose();motes.material.dispose();}
  return {resize,update,dispose};
}
