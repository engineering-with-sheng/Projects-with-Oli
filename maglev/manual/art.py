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
def frame():
    part('frame',G,0,0,1.6,180)
def cab(c=G,z=1.6):part('cabin',c,0,0,z)
def noses(c=G,z=1.6):
    for i in (-1,1):part('nose',c,i*50,0,z,0,0,0 if i>0 else 180)
def walls(c=G,gap=0):
    for i in (-1,1):part('wall',c,0,i*(32+gap),0,-90,0,0 if i>0 else 180)
def glass(c=G,gap=0):
    for i in (-1,1):part('windshield',c,i*50,0,25.6+gap,0,math.degrees(math.atan2(17,37)),0 if i>0 else 180)
def car():
    frame();cab();noses();walls();glass()
def rail(x=0):part('track',G,x,0,18,180)
def doorbits(a,b,c):

    for n in ('door','door-mirror'):part(n,Y,0,-b,0,-90,0,180)
    part('bezel',T,0,-c,0,-90,0,180)
part('gauge',B)
part((10,12.7,3.048),Y,0,0,16)
screw(10,0,17)
shot('fit',(.35,-1,.85),[((0,0,14),(0,0,8)),((10,0,11),(10,0,8))])
part('pad',B)
part((48,12.7,3.048),Y,0,0,13)
shot('pad',(.35,-1,.69),[((x,0,11),(x,0,2)) for x in (-15,15)])
frame()
for x in [-34,34]:
    for y in (-23,23):
        part('pad',T,x,y,-15)
        part((48,12.7,3.048),Y,x,y,-12.8)
shot('four',(-.28,1,-1),[((x,y,-15),(x,y,-2)) for x in [-34,34] for y in (-23,23)])
frame();cab(B)
for x in (-61,-7,7,61):
    for y in (-23,23):
        screw(x,y,17)
shot('wash',(.17,-1,1.55),[((x,y,11),(x,y,5)) for x in (-61,-7,7,61) for y in (-23,23)])
frame()
for i in (-1,1):
    part('keeper',B,-60*i,25.2*i,-28,0,0,0 if i>0 else 180)
    for x in (-57,0,57):screw(x,34.7*i,-39,'bottom')
shot('keepers',(-.22,1,-.86),[((x,y,-33),(x,y,-28)) for x in (-57,0,57) for y in (-34.7,34.7)])
frame()
cab(T,24)
shot('seats',(.35,-1,.75),[((x,0,23),(x,0,2)) for x in (-36,36)])
frame();cab();noses(B,15)
for x in (-77,77):
    for y in (-8,8):screw(x,y,-12,'bottom')
shot('noses',(.3,-1,.84),[((x,0,15),(x,0,2)) for x in (-77,77)])
part('wall',G,0,-32,0,-90,0,180)
doorbits(49,56,78)
shot('door',(.81,-1,.71),[((0,-v,12),(0,-v+12,12)) for v in (55,76)])
part('wall',G,0,-32,0,-90,0,180);doorbits(33.6,33.95,35.6)
for x in (-29.6,29.6):
    for z in (7,21):screw(x,-52,z,'front')
shot('bezel',(.49,-1,.47),[((x,-46,z),(x,-39,z)) for z in (7,21) for x in (-29.6,29.6)])
frame();noses();cab();walls(B,17)
for x in (-46,46):
    for z in (6,23):screw(x,-62,z,'front')
shot('wall',(.38,-1,.74),[((0,-49,13),(0,-32,13)),((0,49,13),(0,32,13))])
frame();noses();walls();cab();glass(T,19)
for x in (-70,70):
    for y in (-17.5,17.5):screw(x,y,50)
shot('glass',(.35,-1,.85),[((x,0,36),(x,0,17)) for x in (-70,70)])
cab()
for x in (-43,43):part('crate',B,x,0,20)
for x in (-20,20):
    for y in (-12,12):part('passenger',T,x,y,19)
shot('cargo',(.32,-1,.8),[((x,y,19),(x,y,4)) for x,y in [(-43,0),(43,0),(-20,-12),(20,-12)]])
car();part('roof',B,0,0,49)
for x in (-47.8,47.8):
    for y in (-26.3,26.3):screw(x,y,66)
shot('roof',(.4,-1,.67),[((x,0,48),(x,0,26)) for x in (-36,36)])
rail()
for y in (-23,23):part((146,12.7,3.048),Y,0,y,28)
part('cap-end',B,0,0,54,180)
for x in (-52,0,52):
    for y in (-11.6,11.6):screw(x,y,67)
shot('test',(.31,-1,.76),[((0,y,48),(0,y,31)) for y in (-23,23)])
for i in (-225,-75,75,225):
    rail(i)
    part('cap-end' if abs(i)>100 else 'cap',B if abs(i)>100 else T,i,0,103,180,0,180 if i< -100 else 0)
for y in (-23,23):part((596,12.7,3.048),Y,0,y,55)
shot('long',(.53,-1,1.25),[((x,0,96),(x,0,60)) for x in (-225,-75,75,225)])

# Render approach separately with car already level above an adjacent rail.
r.RemoveAllViewProps()
car();part('roof',B,0,0,25.6)
for i in (-1,1):part('keeper',T,-60*i,25.2*i,-19,0,0,0 if i>0 else 180)
part('track',G,-190,0,-9.6,180);part('cap',K,-190,0,-5.6,180)
shot('slide',(-.58,-1,.52),[((-58,0,43),(-151,0,43))])
part('pivot',G);part('lever',B,0,0,42)
screw(0,0,72,length=35,rad=2);screw(0,-18,72,length=20,rad=2)
shot('pivot',(.96,-.53,.67),[((0,19,41),(0,19,29))])
for i in (-225,-75,75,225):
    rail(i);part('cap',L,i,0,22,180)
for i in (-1,1):
    part('buffer',R,i*301,5 if i>0 else 29,0,0,0,0 if i>0 else 180)
    part('pivot',K,i*264,-64,0)
    part('lever',Y,i*264,-64,28)
part('platform',T,-237,-39,25,180)
shot('station',(.25,-1,1.5))
for i in (-1,1):
    part('pivot',G,i*82,0,0)
    part('lever',B,i*82,0,28,0,0,90 if i>0 else 0)
    screw(i*82,0,36,length=35,rad=2)
    screw(i*82-(18 if i>0 else 0),0 if i>0 else -18,36,length=20,rad=2)
shot('gates',(.18,-1,2.2))
for x in (-75,75):
    rail(x)
    part('cap-end',B,x,0,60,180,0,0 if x>0 else 180)
for y in (-23,23):part((296,12.7,3.048),Y,0,y,35)
shot('short',(.43,-1,1.1),[((x,0,54),(x,0,37)) for x in (-75,75)])
part('frame',G,0,0,1.6,180)
noses(B)
for x in (-77,77):
    for y in (-8,8):screw(x,y,-15,'bottom')
shot('under',(-.25,1,-1.5),[((x,y,-9),(x,y,0)) for x in (-77,77) for y in (-8,8)])
Path('art/points.json').write_text(json.dumps(marks))
# Print inventory thumbnails, fit orientation matched to slicer.
for f in D.glob('*.stl'):
    part(f.stem,B)
    shot('part-'+f.stem,(.36,-1,1.3))
