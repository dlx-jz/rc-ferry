"""Triple-550 fast ferry, rev A. x=0 transom, +x forward, y port, z up from keel. mm."""
import cadquery as cq, numpy as np, math, os
from scipy.interpolate import PchipInterpolator as P
V=cq.Vector
T=2.4; DECK=92.0; RAIL=2.5; LOA=900.
X2D=os.environ.get('PRINTER','').lower()=='x2d'      # PRINTER=x2d: fewer, longer hull pieces for a 256 x 256 x 260 mm printer
SEG=[0,232,472,720,900] if X2D else [0,200,373,548,720,900]
J1=SEG[1]; BH=246 if X2D else 233                 # first joint, shaft bulkhead
def box(x0,x1,y0,y1,z0,z1): return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def cyl(p,d,r,h): return cq.Solid.makeCylinder(r,h,V(*p),V(*d))
def f(xs,ys): return P(xs,ys,extrapolate=True)
zk=f([0,620,660,700,740,780,820,860,885,900],[0,0,.6,4,13,29,53,85,108,122])
zc=f([0,150,300,450,550,650,720,780,840,880,900],[15.5,17,20,22,26,36,48,63,86,110,125.5])
bc=f([0,150,300,450,550,650,720,780,840,880,900],[85,88,90,88,80.5,63,46,30,13.5,4.5,1.6])
bs=f([0,150,300,450,550,650,720,780,840,880,900],[96,99.5,101,100.5,97,86,71,53.5,31,12.5,3])
zr=f([0,540,600,720,900],[96,96,99,110,131])
def zt(x):
    if x<=556: return 96.
    if x<=586: return 96+(x-556)/30*14
    return 110+(x-586)/314*21
def yside(x,z): return bc(x)+(bs(x)-bc(x))*(z-zc(x))/(zr(x)-zc(x))
def outer(x):
    k=float(zk(x)); c=(float(bc(x)),float(zc(x))); s=2.2*np.clip((x-200)/120,0,1)*np.clip((880-x)/120,0,1)
    L=math.hypot(c[0],c[1]-k); n=((c[1]-k)/L,-c[0]/L)
    a=(c[0]*.50,k+(c[1]-k)*.50); b=(c[0]*.57+n[0]*s,k+(c[1]-k)*.57+n[1]*s)
    t=zt(x); r=RAIL*min(1,max(.15,(905-x)/70)); y1=float(yside(x,t-4)); y2=float(yside(x,t))
    H=[(0,k),a,b,c,(y1,t-4),(y1+r,t-4+min(2,r)*.5),(y2+r,t)]
    return H+[(-y,z) for y,z in H[:0:-1]]
def inner(x,z1,t=T,z0=None):
    k=float(zk(x)); cx,cz=float(bc(x)),float(zc(x)); L=math.hypot(cx,cz-k); sx=float(yside(x,cz+10)-cx)/10
    ki=k+t*L/cx                                   # bottom line offset
    m=(cz-k)/cx; w=t*math.hypot(1,sx)             # side line: y=cx+sx(z-cz)-w ; bottom: z=ki+m*y
    z=(ki+m*(cx-w-sx*cz))/(1-m*sx); y=cx+sx*(z-cz)-w
    if z0 is not None: # region above z0 only (bulwark inside)
        q=[(cx+sx*(z0-cz)-w,z0),(cx+sx*(z1-cz)-w,z1)]; return q+[(-a,b) for a,b in q[::-1]]
    q=[(0,ki),(y,z),(cx+sx*(z1-cz)-w,z1)]; return q+[(-a,b) for a,b in q[:0:-1]]
def wire(x,pts): return cq.Wire.makePolygon([V(x,y,z) for y,z in pts],close=True)
def loft(xs,fn): return cq.Solid.makeLoft([wire(x,fn(x)) for x in xs],True)
ST=[0,75,150,225,300,375,450,510,548,556,571,586,620,650,680,700,720,740,760,780,800,820,840,855,870,885,900]
OUT=loft(ST,outer)
CX=[-1]+[s for s in ST if 0<s<822]+[822]
CAV=loft(CX,lambda x:inner(x,DECK-T))
def cav_off(o,z=DECK-T-.3): return loft([s for s in CX if s<=760],lambda x:inner(x,z,T+o))
ABOVE=loft([-1]+[s for s in ST if 0<s<846]+[846],lambda x:inner(x,150,T,DECK))
OPEN=[(-2,78),(600,78),(650,66),(697,48),(720,41)]
def yopen(x): return float(np.interp(x,[p[0] for p in OPEN],[p[1] for p in OPEN]))
def plan(pts,z0,z1):
    q=pts+[(x,-y) for x,y in pts[::-1]]
    return cq.Workplane('XY',origin=(0,0,z0)).polyline(q).close().extrude(z1-z0).val()
def grow(o,x0,x1):
    xs=[x0]+[p[0] for p in OPEN if x0<p[0]<x1]+[x1]; return [(x,yopen(x)+o) for x in xs]
_w=lambda p:cq.Workplane('XZ',origin=(0,130,0)).polyline(p).close().extrude(260).val()
CAV=CAV.cut(_w([(788,DECK-T),(830,DECK-T-42),(830,DECK+5),(788,DECK+5)]))
ABOVE=ABOVE.cut(_w([(812,DECK),(862,DECK+50),(862,DECK-9),(812,DECK-9)]))
hull=OUT.cut(CAV).cut(ABOVE).cut(plan(OPEN,DECK-20,DECK+30))
# thick screw lip under the stern deck, 45-degree lead-in so it prints without support
lip=cq.Workplane('XZ',origin=(0,120,0)).polyline([(0,DECK-T-7),(116,DECK-T-7),(124,DECK-T),(124,DECK-T+.5),(0,DECK-T+.5)]).close().extrude(240).val()
lip=lip.intersect(cav_off(-1.0,DECK-T+.4)).cut(plan(OPEN,0,150)); hull=hull.fuse(lip)
SCR=[(x,s*(yside(x,DECK)-T-9.5)) for x in(12,60,104) for s in(1,-1)]
for x,y in SCR: hull=hull.cut(cyl((x,y,DECK-T-6),(0,0,1),1.3,12))
coam=plan(grow(2,121.4,720),DECK-1,DECK+8).cut(plan(grow(0,100,721),DECK-2,DECK+9)); hull=hull.fuse(coam)
hull=hull.fuse(CAV.intersect(box(720,720+T,-120,120,0,DECK))).fuse(box(720,720+T,-43,43,DECK-1,DECK+8))
for x in(200+25,480):
    for s in(1,-1): hull=hull.cut(cyl((x,s*70,DECK+5),(0,s,0),1.6,16))
# ---- drivetrain ----
D=dict(o=dict(x=35,z=-16,a=11.0,shaft=290,tube=(18,258)),c=dict(x=35,z=-20,a=9.5,shaft=350,tube=(18,318)))
OY=40.0
LINE={'port':(OY,D['o']),'stbd':(-OY,D['o']),'centre':(0.,D['c'])}
def ax(d): a=math.radians(d['a']); return (math.cos(a),0,math.sin(a))
def pt(y,d,s): u=ax(d); return (d['x']+u[0]*s,y,d['z']+u[2]*s)
def face(d): return d['shaft']+13
kit={}
for n,(y,d) in LINE.items():
    u=ax(d); s0=62
    sl=cyl(pt(y,d,s0),u,6.6,150).fuse(cq.Solid.makeCone(5,6.6,8,V(*pt(y,d,s0-8)),V(*u)))
    hull=hull.fuse(sl.intersect(box(0,J1-.01,-90,90,-60,60)))
for n,(y,d) in LINE.items(): hull=hull.cut(cyl(pt(y,d,10),ax(d),4.15,300))
def blade(k,sgn,R=18):
    ws=[]
    for r,c,tw in((3,9,62),(8,14,52),(13,15,42),(R,6,34)):
        a=math.radians(tw)*sgn; h=[(-c/2,0),(0,.8),(c/2,0),(0,-.5)]
        ws.append(cq.Wire.makePolygon([V(X*math.sin(a)*1+Z*math.cos(a), X*math.cos(a)-Z*math.sin(a), r) for X,Z in h],close=True))
    return cq.Solid.makeLoft(ws,True).rotate(V(0,0,0),V(1,0,0),120*k)
def prop(sgn): 
    p=cyl((-6,0,0),(1,0,0),4,12)
    for k in range(3): p=p.fuse(blade(k,sgn))
    return p
for n,(y,d) in LINE.items():
    u=ax(d); s=face(d); a=d['a']
    kit['motor_'+n]=cyl(pt(y,d,s),u,18,57).fuse(cyl(pt(y,d,s-4),u,6.5,4))
    kit['coil_'+n]=[cq.Solid.makeTorus(19.5,1.5,V(*pt(y,d,s+9+3.2*i)),V(*u)) for i in range(7)]
    kit['coupler_'+n]=cyl(pt(y,d,s-30),u,9.5,25)
    kit['shaft_'+n]=cyl(pt(y,d,0),u,2,d['shaft'])
    kit['tube_'+n]=cyl(pt(y,d,d['tube'][0]),u,4,d['tube'][1]-d['tube'][0])
    kit['prop_'+n]=prop(-1 if n=='port' else 1).rotate(V(0,0,0),V(0,1,0),-a).translate(V(*pt(y,d,8)))
C2=cav_off(.35)
prt={}
def mount(y,d,w=42):
    s=face(d); u=ax(d); a=d['a']; p=V(*pt(y,d,s))
    b=box(-4.5,0,-w/2,w/2,-60,0).fuse(cyl((-4.5,0,0),(1,0,0),w/2,4.5))
    for q in(-1,1): 
        g=cq.Workplane('XZ',origin=(0,q*(w/2-2)+2,0)).polyline([(-.1,-60),(48,-60),(48,-27),(16,-23),(-.1,-4)]).close().extrude(4).val(); b=b.fuse(g)
    b=b.fuse(box(-.1,48,-w/2,w/2,-60,-27))
    b=b.cut(cyl((-9,0,0),(1,0,0),7,20)).cut(cyl((.02,0,0),(1,0,0),21.6,60))
    for q in(-1,1): b=b.cut(cyl((-9,q*12.5,0),(1,0,0),1.65,20)).cut(cyl((-9,0,q*12.5),(1,0,0),1.65,20))
    b=b.rotate(V(0,0,0),V(0,1,0),-a).translate(p)
    return b.intersect(C2)
_f=box(200,360.6,-120,120,-80,160); prt['motor_mount_port']=mount(OY,D['o']).intersect(_f); prt['motor_mount_starboard']=mount(-OY,D['o']).intersect(_f); prt['motor_mount_centre']=mount(0,D['c'])
bh=box(BH,BH+5,-56,56,0,44).intersect(C2)
for n,(y,d) in LINE.items(): bh=bh.cut(cyl(pt(y,d,100),ax(d),4.2,200))
prt['shaft_bulkhead']=bh
# joint rings
def ring(x0,x1):
    q=.7 if x0>700 else .35; r=cav_off(q).intersect(box(x0,x1,-120,120,-5,DECK-T-.3)).cut(cav_off(q+2.6,DECK).intersect(box(x0-1,x1+1,-120,120,-5,DECK+5)))
    return r.cut(box(x0-1,x1+1,-79,79,DECK-T-12,DECK+9))
RINGS={'joint_ring_1':(220,244),'joint_ring_2':(460,484),'joint_ring_3':(708,719.9),'joint_ring_stern':(.1,10)} if X2D else {'joint_ring_1':(188,212),'joint_ring_2':(361,385),'joint_ring_3':(536,560),'joint_ring_4':(708,719.9),'joint_ring_stern':(.1,10)}
RB=(219.5,244.5) if X2D else (360.5,385.5)         # ring that passes the battery trays
for k,(a,b) in RINGS.items():
    r=ring(a,b)
    if k=='joint_ring_1':
        for n,(y,d) in LINE.items(): r=r.cut(cyl(pt(y,d,100),ax(d),7.2,200))
    if k=='joint_ring_stern': r=r.cut(box(-1,11,-120,120,DECK-T-7.5,DECK))
    prt[k]=r
# rudders, blocks, tillers, servo
RX,RY=13.5,49.
zin=lambda x,y: float(zk(x))+T*1.02+(float(zc(x))-float(zk(x)))*abs(y)/float(bc(x))
for s,n in((1,'port'),(-1,'starboard')):
    y=s*RY; zo=float(zc(RX))*RY/float(bc(RX))
    b=box(RX+-2.9-.0,RX+13,y-10,y+10,0,40).fuse(cyl((RX,y,0),(0,0,1),6.5,40)).intersect(C2).cut(prt['joint_ring_stern'].translate(V(.2,0,0)),box(-5,10.3,-100,100,-1,zin(8,RY-12)+2.9)) 
    prt['rudder_block_'+n]=b.cut(cyl((RX,y,-20),(0,0,1),3.05,90))
    hull=hull.cut(cyl((RX,y,-20),(0,0,1),3.05,60)); prt['joint_ring_stern']=prt['joint_ring_stern'].cut(cyl((RX,y,-20),(0,0,1),3.3,60))
    secs=[]
    for z,le,te in((zo-3.2,12,-24),(-43,9,-19)):
        ch=le-te; t=6.4
        secs.append(cq.Wire.makePolygon([V(RX+le,y,z),V(RX+le-ch*.12,y+t*.36,z),V(RX+le-ch*.33,y+t/2,z),V(RX+te,y+.6,z),V(RX+te,y-.6,z),V(RX+le-ch*.33,y-t/2,z),V(RX+le-ch*.12,y-t*.36,z)],close=True))
    prt['rudder_'+n]=cq.Solid.makeLoft(secs,True).cut(cyl((RX,y,-32),(0,0,1),2.05,60))
    kit['rudder_post_'+n]=cyl((RX,y,-32),(0,0,1),2,86)
    kit['rudder_tube_'+n]=cyl((RX,y,zo-2),(0,0,1),3,40-zo+3)
    tl=cyl((RX,y,45),(0,0,1),6,9).fuse(box(RX-3.5,RX+3.5,y,y+s*24,45,49) if s>0 else box(RX-3.5,RX+3.5,y-24,y,45,49)).fuse(cyl((RX,y+s*24,45),(0,0,1),3.5,4))
    prt['tiller_'+n]=tl.cut(cyl((RX,y,40),(0,0,1),2.05,30),cyl((RX,y+s*24,40),(0,0,1),1.1,30),cyl((RX,y+s*18,40),(0,0,1),1.1,30),cyl((RX,y,51.7),(1,0,0),1.25,10))
SX0,SX1=66,107
sv=box(SX0,SX1,-10.2,10.2,6,43).fuse(box(SX0-7,SX1+7,-10,10,32,35)).fuse(cyl((SX0+10.5,0,43),(0,0,1),3,5)); kit['servo']=sv
kit['servo_horn']=cyl((SX0+10.5,0,46),(0,0,1),6,3).fuse(box(SX0+7.5,SX0+13.5,-20,20,46,48))
sm=box(SX0-10,SX1+10,-14,14,0,31.8).cut(box(SX0-.6,SX1+.6,-10.7,10.7,-9,60)).cut(box(SX0+8,SX1-8,-20,20,12,60)).intersect(C2)
for x in(SX0-4.2,SX1+4.2):
    for y in(-5,5): sm=sm.cut(cyl((x,y,20),(0,0,1),1.2,20))
prt['servo_mount']=sm
for s,n in((1,'port'),(-1,'starboard')):
    A=V(SX0+10.5,s*17,49);B=V(RX,s*(RY+24),50); kit['pushrod_'+n]=cq.Solid.makeCylinder(1,(B-A).Length,A,B-A)
# batteries + trays
BX=(247,387) if X2D else (216,356)      # X2D: just ahead of joint ring 1
for s,n in((1,'port'),(-1,'starboard')):
    y0,y1=62.9,87.9; g=lambda a,b,c,d,e,h:(box(a,b,c,d,e,h) if s>0 else box(a,b,-d,-c,e,h))
    kit['battery_'+n]=g(BX[0]+1,BX[1]-1,y0+.3,y1-.3,28.5,72)
    t=g(BX[0]-2,BX[1]+2,61.2,100,0,37).cut(g(BX[0]-.5,BX[1]+.5,y0-.2,y1+6,28,60)).cut(g(BX[0]+12,BX[1]-12,40,100,31.5,60))
    for x in(BX[0]+28,BX[0]+94): t=t.cut(g(x,x+18,50,100,24,26.5))
    t=t.intersect(C2)
    prt['battery_tray_'+n]=t.cut(cav_off(.0).cut(cav_off(3.1,DECK)).intersect(box(RB[0],RB[1],-120,120,0,60)))
# electronics tray
C3=cav_off(.7); et=box(440,532,-120,120,27,29.6).intersect(C3).cut(box(439,533,-3,3,20,24))
for x in(450,506):
    for y in(-52,-18,18,52): et=et.cut(box(x,x+16,y-1.6,y+1.6,20,40))
for y in(-35,35): et=et.fuse(box(440,532,y-1.2,y+1.2,0,27.2).intersect(C3))
if X2D: et=et.cut(cav_off(.0).cut(cav_off(3.3,DECK)).intersect(box(459.5,484.5,-120,120,0,60)))   # clears joint ring 2
prt['electronics_tray']=et
for i,y in enumerate((-35,0,35)): kit[f'esc_{i+1}']=box(462,498,y-14,y+14,29.8,48)
kit['receiver']=box(505,531,-23.5,23.5,29.8,45)
# transom + curved gussets
tr=wire(0,[p for p in outer(0)]); tr=cq.Solid.extrudeLinear(tr,[],V(-4,0,0)).intersect(box(-5,1,-120,120,-5,DECK))
for y in(-84,-42,0,42,84):
    g=cq.Workplane('XZ',origin=(0,y+1.5,0)).moveTo(-3.9,DECK).lineTo(-56,DECK).lineTo(-56,DECK-5).threePointArc((-21,DECK-21),(-3.9,DECK-50)).close().extrude(3).val(); tr=tr.fuse(g)
prt['transom']=tr
# stern deck, removable
def yin(x,o=.5): return float(yside(x,DECK+2))-T*1.02-o
top=[(-60,92),(-54,98.3),(-.4,98.3)]
sd=plan(top,DECK,DECK+4).fuse(plan([(-.5,yin(0)),(75,yin(75)),(118.2,yin(118.2))],DECK,DECK+4))
bl=plan([(-57,88),(-51.5,94),(0,94),(112,94.)],DECK+3.9,DECK+28).cut(plan([(-54.6,86.6),(-50.2,91.6),(0,91.6),(113,91.6)],DECK+3,DECK+30))
bl=bl.cut(cq.Workplane('XZ',origin=(0,120,0)).polyline([(70,DECK+30),(114,DECK+30),(114,DECK+12)]).close().extrude(240).val())
for x in(8,34): bl=bl.cut(box(x,x+16,-120,120,DECK+10,DECK+20))
for y in(-60,-20,20): bl=bl.cut(box(-70,-40,y,y+40-22,DECK+4,DECK+8))   # freeing ports
sd=sd.fuse(bl).fuse(box(115.4,118.2,-76,76,DECK+3.9,DECK+10))
for x,y in SCR: sd=sd.cut(cyl((x,y,DECK-1),(0,0,1),1.7,40)).cut(cq.Solid.makeCone(1.7,3.2,1.6,V(x,y,DECK+2.41),V(0,0,1))).cut(cyl((x,y,DECK+4),(0,0,1),3.4,30))
prt['stern_deck']=sd
# ---- superstructure ----
W=2.0; HY=82.4; ZM=162.; ZA=134.; ZS=152.; X1,X2,X3=118.6,332.,540.
def quadwin(a,b,c,d,u0,u1,v0,v1,dep=7):
    a,b,c,d=[np.array(p,float) for p in(a,b,c,d)]   # a,b bottom; c,d top (b->c, a->d)
    q=lambda u,v:(1-v)*((1-u)*a+u*b)+v*((1-u)*d+u*c)
    n=np.cross(b-a,d-a); n/=np.linalg.norm(n); pts=[q(u0,v0),q(u1,v0),q(u1,v1),q(u0,v1)]
    return cq.Solid.makeLoft([cq.Wire.makePolygon([V(*(p+k*n)) for p in pts],close=True) for k in(-dep,dep)],True)
def sidewins(s,xs,w,z0,z1):
    for x in xs: s=s.cut(box(x,x+w,-100,100,z0,z1))
    return s
# aft cabin with raised shelter
prof=lambda e:cq.Workplane('XZ',origin=(0,120,0)).polyline([(X1+e,DECK-(e>0)),(X2+(e>0)*5,DECK-(e>0)),(X2+(e>0)*5,ZA+(e>0)*50),(186+0*e,ZA+(e>0)*50),(186,ZA),(166,ZS),(166,ZS+(e>0)*50),(X1+e,ZS+(e>0)*50)] if e else [(X1,DECK),(X2,DECK),(X2,ZA),(186,ZA),(166,ZS),(X1,ZS)]).close().extrude(240).val()
ca=prof(0).intersect(box(0,400,-HY,HY,0,200)).cut(box(X1+W,X2+9,-HY+W,HY-W,0,200))
ca=sidewins(ca,[193+i*11.6 for i in range(11)],7.6,DECK+18,DECK+32); ca=sidewins(ca,[136],18,DECK+18,DECK+46)
ca=ca.cut(box(100,125,-14,14,DECK+13,DECK+50)).cut(box(100,125,24,60,DECK+30,DECK+46),box(100,125,-60,-24,DECK+30,DECK+46))
prt['cabin_aft']=ca
cb=box(X2,X3,-HY,HY,DECK,ZM).cut(box(X2+W,X3+1,-HY+W,HY-W,0,300))
cb=cb.cut(box(X2-1,X2+W+1,77.4,80.4,DECK-1,DECK+9.5),box(X2-1,X2+W+1,-80.4,-77.4,DECK-1,DECK+9.5))
cb=sidewins(cb,[372+i*24 for i in range(7)],17,DECK+38,DECK+60)
dl=lambda y:box(343,361,y-.6,y+.6,DECK+6,DECK+61).cut(box(344,360,y-2,y+2,DECK+7,DECK+60)); cb=cb.cut(dl(HY),dl(-HY)); cb=sidewins(cb,[346.5],11,DECK+38,DECK+56)
for q in(-1,1):
    tb=box(X3-12,X3+5,HY-W-2.4,HY-W-.5,DECK+10,ZM-1); tb=tb.fuse(box(X3-12,X3-4,HY-W-1.2,HY-W+.2,DECK+10,ZM-1)); cb=cb.fuse(tb if q>0 else tb.mirror('XZ'))
prt['cabin_main']=cb
LV=[(DECK,[(X3,82.4),(602,82.4),(653,71),(700,54),(740,38)]),(DECK+9,[(X3,82.4),(602,82.4),(653,71),(700,54),(740,38)]),
    (ZA,[(X3,82.4),(600,80.5),(642,69),(682,51),(714,33)]),(ZM,[(X3,82.4),(606,82.4),(653,71),(697,55),(734,36)])]
def lvw(z,p,o=0):
    q=p+[(x,-y) for x,y in p[::-1]]
    if o:   # mitre offset of a convex outline, clockwise in plan
        n=len(q); L=[]
        for i in range(n):
            a,b=np.array(q[i]),np.array(q[(i+1)%n]); d=(b-a)/np.linalg.norm(b-a); L.append((a+o*np.array([d[1],-d[0]]),d))
        r=[]
        for i in range(n):
            (a,d),(b,e)=L[i-1],L[i]; t=np.linalg.solve(np.array([d,-e]).T,b-a); r.append(tuple(a+t[0]*d))
        q=[(X3-3 if abs(x-X3)<4 else x,y) for x,y in r]
    return cq.Wire.makePolygon([V(x,y,z) for x,y in q],close=True)
wh=None;wi=None
for (z0,p0),(z1,p1) in zip(LV[:-1],LV[1:]):
    a=cq.Solid.makeLoft([lvw(z0,p0),lvw(z1,p1)],True); b=cq.Solid.makeLoft([lvw(z0,p0,W),lvw(z1,p1,W)],True)
    wh=a if wh is None else wh.fuse(a); wi=b if wi is None else wi.fuse(b)
wh=wh.cut(wi).cut(box(X3-9,X3+W+.5,-HY+W,HY-W,0,200))
(z0,p0),(z1,p1)=LV[2],LV[3]
def fw(s,i,j,u0,u1): 
    g=lambda p,k:(p[k][0],p[k][1]) if k<5 else (p[9-k][0],-p[9-k][1])
    a,b,c,d=g(p0,i),g(p0,j),g(p1,j),g(p1,i); return s.cut(quadwin((*a,z0),(*b,z0),(*c,z1),(*d,z1),u0,u1,.14,.84))
for i in(1,2,3,5,6,7): wh=fw(wh,i,i+1,.09,.91)
for u in((.05,.32),(.365,.635),(.68,.95)): wh=fw(wh,4,5,*u)
wh=sidewins(wh,[552,576],17,DECK+38+6,DECK+60+5)
prt['wheelhouse']=wh
for x,k in((225,'cabin_aft'),(480,'cabin_main')):
    for s in(1,-1): prt[k]=prt[k].cut(cyl((x,s*76,DECK+5),(0,s,0),1.7,10))
def rplan(pts,z0,z1,fil=0):
    s=plan(pts,z0,z1); 
    return cq.Workplane(obj=s).faces('>Z').edges().chamfer(fil).val() if fil else s
th=np.linspace(0,np.pi/2,14)
front=lambda o:[(600+(152-o)*math.sin(t)**.92 if t>0 else 600.,(88-o)*max(math.cos(t),0)**.62 if t<np.pi/2-1e-6 else 6.) for t in th]
r1=plan([(X3,88)]+front(0),ZM,ZM+3).fuse(rplan([(X3,79)]+front(10),ZM+2.9,ZM+7,1.5)); prt['roof_wheelhouse']=r1
prt['roof_main']=plan([(327,88),(X3-.1,88)],ZM,ZM+3).fuse(rplan([(336,79),(X3-.1,79)],ZM+2.9,ZM+7,1.5))
prt['roof_aft']=plan([(187.6,85),(X2-.2,85)],ZA,ZA+3)
prt['roof_shelter']=cq.Workplane('XZ',origin=(0,85,0)).polyline([(113,ZS),(166,ZS),(186.2,ZA),(187.3,ZA),(187.3,ZA+3.2),(167.4,ZS+3),(113,ZS+3)]).close().extrude(170).val()
ms=cq.Workplane('YZ',origin=(590,0,ZM+7)).polyline([(-20,0),(-13,0),(-6,34),(6,34),(13,0),(20,0),(9,46),(26,46),(26,50),(2.5,50),(2.5,72),(-2.5,72),(-2.5,50),(-26,50),(-26,46),(-9,46)]).close().extrude(6).val(); prt['mast']=ms
# stand
for i,x in enumerate((290,610)):
    s=box(x,x+8,-75,75,-62,34).cut(loft([x-2,x+10],lambda q:[(y*1.012,z-.8) for y,z in outer(q)])).cut(box(x-1,x+9,-48,48,-52,-14))
    for y in(-60,60): s=s.cut(cyl((x-1,y,-50),(1,0,0),4.1,12))
    prt[f'stand_{"aft" if i==0 else "fwd"}']=s
for i,(a,b) in enumerate(zip(SEG[:-1],SEG[1:])): prt[f'hull_{i+1}']=hull.intersect(box(a,b+(5 if b==900 else 0),-130,130,-80,160))
if not X2D:    # the shaft sleeves cut ring 1 into sides and floors here; at the X2D joint they pass above it and it stays whole
    _r=prt.pop('joint_ring_1'); prt['joint_ring_1_port']=_r.intersect(box(100,300,0,130,-10,120)); prt['joint_ring_1_starboard']=_r.intersect(box(100,300,-130,0,-10,120))
    for k in('joint_ring_1_port','joint_ring_1_starboard'):
        b=sorted(prt.pop(k).Solids(),key=lambda q:-q.Volume()); prt[k+'_side'],prt[k+'_floor']=b[0],b[1]
