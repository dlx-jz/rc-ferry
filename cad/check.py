import pickle,numpy as np,trimesh,math,os
D=pickle.load(open('mesh.pkl','rb')); M,K,O=D['parts'],D['kit'],D['outer']
# masses g : PETG 1.27, LW-PLA foamed .6 ; thin shells solid, thick slabs = 2 walls + infill
PET,LW=1.27,.60; I=[]
def add(n,m,c): I.append((n,m,np.array(c)))
for k,m in M.items():
    if k.startswith('stand'): continue
    v=m.volume/1000; a=m.area/100; lw=k.startswith(('cabin','wheel','roof','mast')); d=LW if lw else PET
    shell=min(v,a*(.084 if lw else .126)); g=d*(shell+.15*(v-shell)); add(k,g,m.center_mass if not k.startswith('hull') else m.center_mass)
for k,m in K.items():
    c=m.bounds.mean(0); w=next((w for p,w in [('motor',220),('coil',35),('coupler',22),('shaft_c',35),('shaft',29),('tube_c',55),('tube',45),('prop',8),('servo_horn',3),('servo',55),('battery',370),('esc',45),('receiver',15),('rudder_p',9),('rudder_t',4),('pushrod',5)] if k.startswith(p)),0); add(k,w,c)
add('glue, wiring, screws, hoses',250,(330,0,45))
W=sum(i[1] for i in I); G=sum(i[1]*i[2] for i in I)/W
pr=sum(i[1] for i in I if i[0] in M); lwm=sum(i[1] for i in I if i[0].startswith(('cabin','wheel','roof','mast')))
print(f'mass {W:.0f} g  printed {pr:.0f} (cabin set {lwm:.0f})  CG x{G[0]:.0f} y{G[1]:.1f} z{G[2]:.1f}')
import manifold3d as mf,sys
MO=mf.Manifold(mf.Mesh(np.asarray(O.vertices-G,np.float32),np.asarray(O.faces,np.uint32)))
def cen(m):
    q=m.to_mesh(); t=trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts,process=False); return t.center_mass
def fl(trim,heel):          # degrees; +trim = bow up. body rotated about CG, water stays level
    r=MO.rotate([heel,-trim,0]); lo,hi=-60,60
    for _ in range(22):
        z=(lo+hi)/2; v=r.trim_by_plane([0,0,-1],-z).volume()/1000
        lo,hi=(z,hi) if v<W else (lo,z)
    return z,cen(r.trim_by_plane([0,0,-1],-z))
def bal(heel):              # trim angle where buoyancy sits under the CG
    lo,hi=-8,8
    for _ in range(14):
        t=(lo+hi)/2; z,c=fl(t,heel); lo,hi=(t,hi) if c[0]>0 else (lo,t)
    return t,z,c
if sys.argv[1]=='float':
    assert abs(MO.volume()/1000-O.volume/1000)<5
    z,c=fl(0,0); print('level: draft',round(z+G[2],1),'LCB',round(c[0]+G[0]),'LCG',round(G[0]))
    for sgn in(-3,3): print('check trim',sgn,'buoyancy fore/aft of CG',round(fl(sgn,0)[1][0],1))
    t,z,c=bal(0); print('at rest: trim deg (bow up +)',round(t,2),'waterline above keel at CG',round(z+G[2],1))
    for h in(5,10,20,30,45,60,75): t2,z2,c2=bal(h); print('heel',h,'righting arm mm',round(-c2[1] if 0 else c2[1],1))
    print('hull outer ml',round(O.volume/1000)); sys.exit()
# collisions
A={**M,**K}; keys=[k for k in A if not k.startswith('stand')]
ok=[('coupler','shaft'),('tube','shaft'),('shaft','coupler'),('prop','shaft'),('coil','motor'),('coupler','motor'),('rudder_post','rudder_tube'),('servo','servo_horn'),('servo_horn','pushrod')]
n=0
for i,a in enumerate(keys):
    for b in keys[i+1:]:
        x,y=A[a].bounds,A[b].bounds
        if (x[0]>y[1]).any() or (y[0]>x[1]).any() or any((a.startswith(p) and b.startswith(q)) or (a.startswith(q) and b.startswith(p)) for p,q in ok): continue
        try: v=trimesh.boolean.intersection([A[a],A[b]],engine='manifold').volume
        except Exception as e: v=-1
        if abs(v)>12: print('HIT',a,b,round(v)); n+=1
print('collisions',n)
for k,m in M.items():
    e=sorted(m.extents); 
    if e[2]>(250 if os.environ.get('PRINTER','').lower()=='x2d' else 218): print('TOO BIG',k,e)
