import os;os.makedirs("out",exist_ok=True)
import vtk,pickle,numpy as np,sys
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
D=pickle.load(open('mesh.pkl','rb'));M,K=D['parts'],D['kit']
GREY=(.66,.69,.72);COP=(.78,.42,.22);LT=(.80,.82,.84)
def act(m,c,o=1,sh=(0,0,0),sp=.25):
    pd=vtk.vtkPolyData();p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.asarray(m.vertices)+sh,deep=1));pd.SetPoints(p)
    f=np.hstack([np.full((len(m.faces),1),3),m.faces]).astype(np.int64).ravel();ca=vtk.vtkCellArray();ca.SetCells(len(m.faces),numpy_to_vtkIdTypeArray(f,deep=1));pd.SetPolys(ca)
    n=vtk.vtkPolyDataNormals();n.SetInputData(pd);n.SetFeatureAngle(28);n.SplittingOn();q=vtk.vtkPolyDataMapper();q.SetInputConnection(n.GetOutputPort());a=vtk.vtkActor();a.SetMapper(q);r=a.GetProperty();r.SetColor(*c);r.SetOpacity(o);r.SetSpecular(sp);r.SetSpecularPower(30);r.SetAmbient(.2);r.SetDiffuse(.8);return a
def pc(k):
    if k.startswith('hull') or k=='transom': return GREY
    if k.startswith(('cabin','wheel','roof','stern')): return LT
    return COP
def kc(k):
    for p,c in(('motor',(.75,.76,.78)),('coil',(.72,.38,.2)),('coupler',(.9,.9,.92)),('shaft',(.85,.85,.88)),('tube',(.7,.72,.75)),('prop',(.1,.1,.11)),('battery',(.3,.32,.75)),('esc',(.12,.12,.14)),('receiver',(.1,.35,.2)),('servo',(.12,.12,.13)),('rudder',(.85,.65,.15)),('pushrod',(.85,.85,.88))):
        if k.startswith(p): return c
def shot(fn,it,pos,foc,up=(0,0,1),par=None,size=(1600,1000),ang=25):
    r=vtk.vtkRenderer();r.SetBackground(.93,.95,.97);r.SetBackground2(.62,.72,.8);r.GradientBackgroundOn();[r.AddActor(a) for a in it]
    w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetMultiSamples(0);w.SetAlphaBitPlanes(1);r.SetMaximumNumberOfPeels(40);r.SetUseDepthPeeling(1);r.UseFXAAOn();w.SetSize(*size);w.AddRenderer(r);c=r.GetActiveCamera();c.SetPosition(*pos);c.SetFocalPoint(*foc);c.SetViewUp(*up)
    if par: c.ParallelProjectionOn();c.SetParallelScale(par)
    else: c.SetViewAngle(ang)
    
    hl=vtk.vtkLight();hl.SetLightTypeToHeadlight();hl.SetIntensity(.55);r.AddLight(hl)
    for q,i in(((600,-1500,2500),.62),((-1500,1500,1500),.25)):
        l=vtk.vtkLight();l.SetLightTypeToSceneLight();l.SetPosition(*q);l.SetFocalPoint(400,0,0);l.SetPositional(0);l.SetIntensity(i);r.AddLight(l)
    r.ResetCameraClippingRange();w.Render();g=vtk.vtkWindowToImageFilter();g.SetInput(w);g.ReadFrontBufferOff();x=vtk.vtkPNGWriter();x.SetFileName('out/'+fn);x.SetInputConnection(g.GetOutputPort());x.Write()
SUP=('cabin','wheel','roof','mast')
P=[k for k in M if not k.startswith('stand')]
full=lambda:[act(M[k],pc(k)) for k in P]+[act(m,kc(k)) for k,m in K.items()]
low=lambda skip=():[act(M[k],pc(k)) for k in P if not k.startswith(SUP+tuple(skip))]+[act(m,kc(k)) for k,m in K.items()]
V={'view-finished':lambda n:shot(n,full(),(1900,-1500,760),(425,0,55),ang=17,size=(1700,900)),
'view-inside':lambda n:shot(n,low(),(-900,-560,1350),(400,0,20),ang=21),
'view-stern':lambda n:shot(n,full(),(-1050,-620,140),(200,0,40),ang=17),
'view-side':lambda n:shot(n,full(),(420,-3000,70),(420,0,75),par=300,size=(1800,760)),
'view-stern-open':lambda n:shot(n,low(('stern_deck',)),(-420,-300,620),(200,0,20),ang=30),
'view-bottom':lambda n:shot(n,full(),(60,-300,-700),(140,0,0),ang=28),
'view-below':lambda n:shot(n,full(),(-500,-900,-650),(300,0,20)),
'view-exploded':lambda n:shot(n,[act(M[k],pc(k),1,((lambda c:((c[0]-425)*.16,0,190 if k.startswith(('cabin','wheel')) else 330 if k.startswith(('roof','mast')) else 110 if k=='stern_deck' else 0))(M[k].bounds.mean(0)))) for k in P if k.startswith(('hull','transom','stern')+SUP)],(1700,-2000,1100),(425,0,130))}
V[sys.argv[1]](sys.argv[1]+'.png')
