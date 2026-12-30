import os;os.makedirs("out",exist_ok=True)
from cad import *
G=cq.Color(.66,.69,.72);C=cq.Color(.78,.42,.22);L=cq.Color(.82,.84,.86);B=cq.Color(.2,.2,.23)
a=cq.Assembly(name='rc_ferry_rev_A')
for k,s in prt.items(): a.add(cq.Workplane(obj=s),name=k,color=G if k.startswith(('hull','transom')) else L if k.startswith(('cabin','wheel','roof','stern')) else C)
for k,s in kit.items(): a.add(cq.Workplane(obj=cq.Compound.makeCompound(s) if isinstance(s,list) else s),name='BUY_'+k,color=B)
a.export('out/rc-ferry-rev-A.step')
