import vtk, math, json
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
from PIL import Image
from functools import lru_cache
D=Path('..')
Path('art').mkdir(exist_ok=True)
W,H=1560,940
win=vtk.vtkRenderWindow()
win.SetOffScreenRendering(1)
win.SetSize(W,H)
win.SetMultiSamples(4)
r=vtk.vtkRenderer()
win.AddRenderer(r)
r.SetBackground(1,1,1)
B='247BC2';G='ADC3D4';T='00AF98';Y='FFB52D';R='FC593B';K='254565';L='E8F1F8'
@lru_cache(None)
def geo(n):
    if type(n)==str:
        a=vtk.vtkSTLReader();a.SetFileName(str(D/(n+'.stl')))
    elif len(n)==3:
        a=vtk.vtkCubeSource();a.SetXLength(n[0]);a.SetYLength(n[1]);a.SetZLength(n[2])
    else:
        a=vtk.vtkCylinderSource();a.SetRadius(n[0]);a.SetHeight(n[1]);a.SetResolution(36)
    a.Update()
    normals=vtk.vtkPolyDataNormals();normals.SetInputConnection(a.GetOutputPort());normals.SetFeatureAngle(36);normals.Update()
    e=vtk.vtkFeatureEdges();e.SetInputConnection(a.GetOutputPort());e.SetFeatureAngle(48);e.ManifoldEdgesOff();e.Update()
    return normals.GetOutput(),e.GetOutput()
def part(n,c=G,x=0,y=0,z=0,rx=0,ry=0,rz=0):
    for i,data in enumerate(geo(n)):
        if i and not isinstance(n,str):continue
        m=vtk.vtkPolyDataMapper();m.SetInputData(data);m.ScalarVisibilityOff()
        a=vtk.vtkActor();a.SetMapper(m);a.SetPosition(x,y,z)
        a.RotateZ(rz);a.RotateY(ry);a.RotateX(rx)
        p=a.GetProperty();p.SetColor(*[v/255 for v in bytes.fromhex('294363' if i else c)])
        if i:p.SetLineWidth(1.8);p.LightingOff()
        else:p.SetAmbient(.35);p.SetDiffuse(.68)
        r.AddActor(a)
def screw(x,y,z,axis='top',length=6,rad=1):
    d={'top':(0,0,1),'bottom':(0,0,-1),'front':(0,-1,0)}[axis]
    for radius,h,pos,c in [(rad,length,-length/2,K),(rad*2,rad*1.6,rad*.8,R)]:
        part((radius,h),c,x+d[0]*pos,y+d[1]*pos,z+d[2]*pos,90 if axis!='front' else 0)
marks={}
def shot(name,eye=(.45,-1,.68),arrows=[]):
    camera=r.GetActiveCamera()
    camera.SetFocalPoint(0,0,0);camera.SetPosition(*eye);camera.SetViewUp(0,0,1 if eye[2]>=0 else -1)
    camera.ParallelProjectionOn()
    r.ResetCamera()
    # Fit projected vertices, allowing margins for callouts.
    import numpy as np
    vec=np.array(eye);vec=vec/np.linalg.norm(vec)
    right=np.cross(-vec,camera.GetViewUp());right/=np.linalg.norm(right)
    up=np.cross(vec,right)
    pts=[]
    for a in r.GetActors():
        pp=vtk_to_numpy(a.GetMapper().GetInput().GetPoints().GetData())
        mat=a.GetMatrix()
        pts.append(pp@np.array([[mat.GetElement(i,j) for j in range(3)] for i in range(3)]).T+np.array(a.GetPosition()))
    pts=np.concatenate(pts)
    uv=pts@np.array([right,up,vec]).T
    mn,mx=uv.min(0),uv.max(0)
    center=(mn+mx)/2@np.array([right,up,vec])
    camera.SetFocalPoint(*center);camera.SetPosition(*(center+vec*1500))
    camera.SetParallelScale(max((mx-mn)[0]*H/W,(mx-mn)[1])*.56)
    r.ResetCameraClippingRange();win.Render()
    cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.ReadFrontBufferOff();cap.Update()
    wr=vtk.vtkPNGWriter();wr.SetInputConnection(cap.GetOutputPort());wr.SetFileName('art/'+name+'.png');wr.Write()
    def point(x):
        r.SetWorldPoint(*x,1);r.WorldToDisplay();return r.GetDisplayPoint()[:2]
    marks[name]=[[point(a),point(b)] for a,b in arrows]
    r.RemoveAllViewProps()
    print(name,flush=True)
def rail(x=0,z=0):part('track',G,x-75,0,z,0,90)
def lower():part('shoe',G,-71,0,0,0,90)
def doors(y,z):
    for side in (-1,1):
        # Both door panels are symmetric across their thickness.
        part('door',B,0,y if side>0 else -y-3.2,z,-90)
def lid(z):part('shell',B,-87,0,z,0,90)
lower()
for x in (-60,60):
    for y in (-36.75,36.75):
        part('roller',T,x,y,-26)
        screw(x,y,-36,'bottom',12,1.5)
shot('axles',(.3,-1,-.85),[((x,y,-17),(x,y,-5)) for x in (-60,60) for y in (-36.75,36.75)])
lower()
for y in (-23,0,23):part((132 if y else 70,12.7,3.048),Y if y else T,-1.5 if y else -.5,y,20)
shot('strip',(.28,-1,.86),[((x,y,17),(x,y,0)) for x in (-29,29) for y in (-23,0,23)])
lower();part('deck',T,0,0,25)
for x in (-52,52):
    for y in (-13.4,13.4):screw(x,y,43)
shot('deck',(.3,-1,1.35),[((x,0,23),(x,0,2)) for x in (-40,40)])
part('deck',G)
for x in (-42,42):part('crate',B,x,0,25)
for x in (-20,20):
    for y in (-11,11):part('passenger',T,x,y,25)
shot('cargo',(.32,-1,.84),[((x,y,24),(x,y,8)) for x,y in [(-42,0),(42,0),(-20,-11),(20,-11)]])
part('deck',G);doors(28,29)
shot('door',(.28,-1,.95),[((0,y,30),(0,y,4)) for y in (-29,29)])
part('deck',G);lower();doors(28,0);lid(50)
shot('shell',(.4,-1,.57),[((x,0,50),(x,0,8)) for x in (-52,52)])
rail()
for y in (-23,0,23):part((89,12.7,3.048),Y if y else T,126,y,19.52)
shot('feed',(1,-.7,.58),[((102,y,19),(75,y,19)) for y in (-23,0,23)])
part('deck',G);lower();doors(28,0);lid(0);rail(-183,-28)
shot('slide',(-.58,-1,.52),[((-60,0,44),(-151,0,44))])
part('pivot',G);part('lever',B,0,0,42)
screw(0,0,72,length=35,rad=2);screw(0,-18,72,length=20,rad=2)
shot('pivot',(.96,-.53,.67),[((0,19,41),(0,19,29))])
for i in (-225,-75,75,225):
    rail(i)
for i in (-1,1):
    part('buffer' if i>0 else 'buffer-left',R,i*301,5,0)
    part('pivot',K,i*264,-69,0)
    part('lever',Y,i*264,-69,28)
part('platform',T,-237,-45,25,180)
shot('station',(.25,-1,1.5))
for i in (-1,1):
    part('pivot',G,i*82,0,0)
    part('lever',B,i*82,0,28,0,0,90 if i>0 else 0)
    screw(i*82,0,36,length=35,rad=2)
    screw(i*82-(18 if i>0 else 0),0 if i>0 else -18,36,length=20,rad=2)
shot('gates',(.18,-1,2.2))
Path('art/points.json').write_text(json.dumps(marks))
# Print inventory thumbnails, fit orientation matched to slicer.
for f in D.glob('*.stl'):
    part(f.stem,B)
    shot('part-'+f.stem,(.36,-1,1.3))
