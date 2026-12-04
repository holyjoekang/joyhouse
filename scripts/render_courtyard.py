"""Regenerate the garden's fast first frame from the same mesh as Three.js.
Artist/build utility: Python with Pillow and NumPy, and Node. Not needed to serve the site.
"""
import json
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
module = (ROOT / "assets/site/garden-model.js").as_uri()
code = f'import {{view,stops,spawn,dogScale,makeGarden,makeTori}} from {json.dumps(module)};console.log(JSON.stringify({{view,stops,spawn,dogScale,world:makeGarden(),dog:makeTori()}}));'
world = json.loads(subprocess.check_output(["node", "--input-type=module", "-e", code], encoding="utf-8"))
view = world["view"]
width, height = 1458, 900
buffer = np.zeros((height,width,3), np.uint8)
def rgb(value):
    return tuple(int(value[i:i+2],16) for i in (1,3,5))
buffer[:]=rgb(view["sky"])
zbuffer=np.full((height,width), -np.inf)
origin=np.array(view["target"])
forward=np.array(view["eye"])-origin
forward=forward/np.linalg.norm(forward)
right=np.cross([0,1,0],forward)
right=right/np.linalg.norm(right)
up=np.cross(forward,right)
def project(points):
    pts=np.array(points)-origin
    scale=width/view["width"]
    return np.stack([width/2+pts@right*scale,height/2-pts@up*scale,pts@forward],axis=1)
def triangle(a,b,c,color):
    lo=np.maximum(np.floor(np.minimum(np.minimum(a,b),c)[:2]).astype(int),[0,0])
    hi=np.minimum(np.ceil(np.maximum(np.maximum(a,b),c)[:2]).astype(int),[width-1,height-1])
    x,y=lo;xx,yy=hi
    if xx<x or yy<y: return
    den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
    if abs(den)<1e-7: return
    gy,gx=np.ogrid[y:yy+1,x:xx+1]
    u=((b[1]-c[1])*(gx+.5-c[0])+(c[0]-b[0])*(gy+.5-c[1]))/den
    v=((c[1]-a[1])*(gx+.5-c[0])+(a[0]-c[0])*(gy+.5-c[1]))/den
    w=1-u-v
    depth=u*a[2]+v*b[2]+w*c[2]
    target=zbuffer[y:yy+1,x:xx+1]
    mask=(u>=-1e-7)&(v>=-1e-7)&(w>=-1e-7)&(depth>=target)
    target[mask]=depth[mask]
    buffer[y:yy+1,x:xx+1][mask]=color
for face in world["dog"]:
    for pt in face["points"]:
        pt[:] = [v * world["dogScale"] for v in pt]
        pt[0]+=world["spawn"]["x"];pt[2]+=world["spawn"]["z"];pt[1]+=.08
for face in [*world["world"],*world["dog"]]:
    pts=project(face["points"])
    for i in range(1,len(pts)-1):
        triangle(pts[0],pts[i],pts[i+1],rgb(face["color"]))
out=ROOT/"assets/site/courtyard.webp"
poster=Image.fromarray(buffer).convert("RGBA")
poster.putalpha(Image.fromarray((np.isfinite(zbuffer)*255).astype(np.uint8)))
poster.resize((1166,720),Image.Resampling.LANCZOS).save(out,quality=83,method=6)
destinations=[]
for house in world["stops"]:
    x,y,_=project([[house["x"],house["pinHeight"],house["z"]]])[0]
    destinations.append({"id":house["id"],"title":house["name"],"href":house["href"],"left":round(x/width*100,2),"top":round(y/height*100,2)})
(ROOT/"content/courtyard.json").write_text(json.dumps(destinations,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(f"{out.name}: {out.stat().st_size:,} bytes; {len(world['world'])} garden faces")
