import time;t00=time.time()
from cad import *
import trimesh,pickle
def mesh(s,tol=.06):
    v,f=s.tessellate(tol,.25); m=trimesh.Trimesh([p.toTuple() for p in v],f); m.merge_vertices(digits_vertex=5); return m
M={k:mesh(s) for k,s in prt.items()}
K={}
for k,s in kit.items():
    K[k]=trimesh.util.concatenate([mesh(q,.1) for q in s]) if isinstance(s,list) else mesh(s,.1)
for k,m in M.items():
    e=m.extents; b=len(m.split(only_watertight=False)); print(f'{k:24s} {e[0]:6.1f}{e[1]:7.1f}{e[2]:7.1f} vol {m.volume/1000:7.1f} area {m.area/100:7.0f} wt {m.is_watertight} bodies {b}{"  <<<" if b>1 or not m.is_watertight or not prt[k].isValid() else ""}')
sec=lambda m,x,y:min(p[0][2]+(y-p[0][1])/(p[1][1]-p[0][1])*(p[1][2]-p[0][2]) for p in trimesh.intersections.mesh_plane(m,[1,0,0],[x,0,0]) if (p[0][1]-y)*(p[1][1]-y)<0)
for x in(100,170):
    for y in(20.3,58.3): print('skin x',x,'y',y,'model',round(sec(M['hull_1'],x,y),2),'intended',round(float(zk(x))+(float(zc(x))-float(zk(x)))*y/float(bc(x)),2))
print('air volumes ml: bow sealed',round(CAV.intersect(box(723,900,-120,120,0,100)).Volume()/1000),' forward bay 562-718',round(CAV.intersect(box(562,718,-120,120,0,100)).Volume()/1000),' whole cavity',round(CAV.Volume()/1000))
pickle.dump(dict(parts=M,kit=K,outer=mesh(OUT)),open('mesh.pkl','wb')); print('t',time.time()-t00)
