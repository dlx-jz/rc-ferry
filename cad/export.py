import pickle,trimesh,numpy as np,os,json
from trimesh.transformations import rotation_matrix as R
D=pickle.load(open('mesh.pkl','rb'));M=D['parts'];H=np.pi/2
X2D=os.environ.get('PRINTER','').lower()=='x2d'; B,BZ=(250,250) if X2D else (216,218); OUT='out/print-parts-x2d' if X2D else 'out/print-parts'
os.makedirs(OUT,exist_ok=True)
up=R(-H,[0,1,0]); dn=R(H,[0,1,0]); fl=R(np.pi,[1,0,0]); I=np.eye(4)
def ori(k):
    if k in('hull_1','transom'): return dn
    if k.startswith(('hull','joint','shaft_b','battery','stand','mast')): return up
    if k.startswith('motor_mount'): return up@R(np.radians(9.5 if 'centre' in k else 11.),[0,1,0])
    if k.startswith(('rudder','servo','electronics')): return fl
    if k=='roof_shelter': return R(H,[1,0,0])
    return I
grey,cop,lw=0,0,0
for k,m in sorted(M.items()):
    q=m.copy(); q.apply_transform(ori(k)); 
    if q.volume<0: q.invert()
    q.apply_translation(-q.bounds[0]); e=q.extents
    n=q.face_normals[:,2]; zc=q.triangles_center[:,2]; bad=(n<-.77)&(zc>.4); a=q.area_faces
    base=a[(n<-.99)&(zc<.05)].sum()/100
    l=k.startswith(('cabin','wheel','roof')); d=.6 if l else 1.27; v=m.volume/1000; sh=min(v,m.area/100*(.084 if l else .126)); g=d*(sh+.15*(v-sh))
    if l: lw+=g
    elif k.startswith(('hull','transom','stern')): grey+=g
    else: cop+=g
    pre='LWPLA_grey__' if l else 'PETG_grey__' if k.startswith(('hull','transom','stern')) else 'PETG_copper__'
    q.export(f'{OUT}/{pre}{k}.stl')
    fit=e[0]<=B and e[1]<=B and e[2]<=BZ
    print(f'{k:32s} {e[0]:6.1f} {e[1]:6.1f} {e[2]:6.1f} base {base:6.1f}cm2 overhang>50deg {a[bad].sum()/100:6.1f}cm2 {"" if fit else "NOFIT"} {"" if m.is_watertight else "OPEN"}')
print(f'filament g: grey PETG {grey:.0f} copper PETG {cop:.0f} LW-PLA {lw:.0f}')
allp=[m for k,m in M.items() if not k.startswith('stand')]
trimesh.util.concatenate(allp+list(D['kit'].values())).export(f'out/rc-ferry-rev-A-complete{"-x2d" if X2D else ""}.stl')
