"""Orthographic teaching plates. Run with Python from maglev/manual."""
from pathlib import Path
import json, math, vtk, numpy as np, trimesh
from manifold3d import Manifold as M, Mesh
from vtk.util.numpy_support import numpy_to_vtk
from functools import lru_cache
from math import sin,cos,pi
from PIL import Image
A=Path('art');A.mkdir(exist_ok=True)
K='153751';S='708DA6';L='C4D9E7';W='EDF5FB';B='1976C9';T='00AA94';O='F36139';Y='FFBB35';C='DC713A';P='7257B5'
ren=vtk.vtkRenderer();win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren)
win.SetSize(1800,1200);win.SetMultiSamples(4);ren.SetBackground(1,1,1)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn()
ren.AutomaticLightCreationOff()
for pos,k in [((-.6,.8,1),.84),((.8,.2,.4),.29),((.3,.8,-.5),.65)]:
 light=vtk.vtkLight();light.SetLightTypeToCameraLight();light.SetPosition(*pos);light.SetIntensity(k);ren.AddLight(light)
def cube(x,y,z,l,w,h):return M.cube((l,w,h)).translate((x,y,z))
def cyl(x,y,z,r,h):return M.cylinder(h,r,quality=80).translate((x,y,z))
def soft(x,y,z,l,w,h,r):
 return (M.cube((l-2*r,w-2*r,h-2*r))+M()).minkowski_sum(M.sphere(r,quality=20)).translate((x+r,y+r,z+r))
@lru_cache(None)
def cad(n):
 t=trimesh.load('../'+n+'.stl')
 m=M(Mesh(np.array(t.vertices,dtype='f'),np.array(t.faces,dtype='uint32')))
 if n in ['shoe','shell','track','sharp/shell']:
  m=m.translate((0,0,-dict(shoe=71,track=75).get(n,87))).rotate((0,90,0))
 if n=='door':m=m.rotate((-90,0,0))
 assert not m.is_empty(),n
 return m
def actor(poly,col,shine=.1):
 mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(poly)
 a=vtk.vtkActor();a.SetMapper(mapper);p=a.GetProperty();p.SetColor(*[v/255 for v in bytes.fromhex(col)])
 p.SetAmbient(.34);p.SetDiffuse(.69);p.SetSpecular(shine);p.SetSpecularPower(32);p.SetInterpolationToPhong()
 ren.AddActor(a)
def put(m,col,edge=True):
 if m.is_empty():return
 q=m.to_mesh();p=vtk.vtkPoints();p.SetData(numpy_to_vtk(q.vert_properties[:,:3].copy(),deep=True))
 cells=vtk.vtkCellArray();cells.SetData(3,numpy_to_vtk(q.tri_verts.ravel().astype('int64'),deep=True))
 poly=vtk.vtkPolyData();poly.SetPoints(p);poly.SetPolys(cells)
 n=vtk.vtkPolyDataNormals();n.SetInputData(poly);n.SetFeatureAngle(42);n.Update()
 actor(n.GetOutput(),col)
 if edge:
  e=vtk.vtkFeatureEdges();e.SetInputData(poly);e.SetFeatureAngle(46);e.ManifoldEdgesOff();e.ColoringOff();e.Update()
  if e.GetOutput().GetNumberOfCells():
   actor(e.GetOutput(),K,0)
def tube(path,r,col):
 p=vtk.vtkPoints();lines=vtk.vtkCellArray();lines.InsertNextCell(len(path))
 for i,v in enumerate(path):p.InsertNextPoint(*v);lines.InsertCellPoint(i)
 poly=vtk.vtkPolyData();poly.SetPoints(p);poly.SetLines(lines)
 t=vtk.vtkTubeFilter();t.SetInputData(poly);t.SetNumberOfSides(16);t.SetRadius(r);t.CappingOn();t.Update()
 actor(t.GetOutput(),col,.24)
def vec(start,end,col,r=1):
 a=np.array(start);b=np.array(end);v=b-a;v=v/np.linalg.norm(v);u=b-v*5*r
 tube([a,u],r,col)
 cone=vtk.vtkConeSource();cone.SetResolution(32);cone.SetCenter(*((b+u)/2));cone.SetDirection(*v);cone.SetHeight(5*r);cone.SetRadius(2.4*r);cone.Update()
 actor(cone.GetOutput(),col)
meta={}
def shot(name,eye=(.45,-1,.6),labels=[],margin=1.15):
 cam.SetFocalPoint(0,0,0);cam.SetPosition(*eye);cam.SetViewUp(0,0,1 if eye[2]>=0 else -1)
 v=np.array(eye)/np.linalg.norm(eye);right=np.cross(-v,cam.GetViewUp());right/=np.linalg.norm(right);up=np.cross(v,right)
 from vtk.util.numpy_support import vtk_to_numpy
 pts=np.concatenate([vtk_to_numpy(a.GetMapper().GetInput().GetPoints().GetData()) for a in ren.GetActors()])
 basis=np.array([right,up,v]);uv=pts@basis.T;mn=uv.min(0);mx=uv.max(0);center=(mn+mx)/2@basis
 cam.SetFocalPoint(*center);cam.SetPosition(*(center+v*1400));cam.SetParallelScale(max((mx-mn)[0]/1.5,(mx-mn)[1])*.5*margin)
 ren.ResetCameraClippingRange();win.Render()
 cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.ReadFrontBufferOff();cap.Update()
 wr=vtk.vtkPNGWriter();wr.SetInputConnection(cap.GetOutputPort());wr.SetFileName(str(A/(name+'.png')));wr.Write()
 meta[name]=[]
 for label,x,y,pt in labels:
  ren.SetWorldPoint(*pt,1);ren.WorldToDisplay();a,b,_=ren.GetDisplayPoint()
  meta[name].append([label,x,y,a/1800,b/1200])
 ren.RemoveAllViewProps();print(name,flush=True)
def section_lines(m,x,col):
 # Intersect diagonal stripes with a planar mesh cut in Y,Z, then draw them
 # in camera space on the exposed face. Even-odd crossings preserve holes.
 loops=m.rotate((0,-90,0)).rotate((0,0,-90)).slice(x-.002).to_polygons()
 if not loops:return
 angle=-1 if col in (T,L,C,O) else 1
 pts=np.vstack(loops)
 span=pts[:,1]-angle*pts[:,0]
 pitch=.95 if col in (B,Y,T) else 1.45
 for k in np.arange(min(span)+.35,max(span),pitch):
  hits=[]
  for poly in loops:
   h=poly[:,1]-angle*poly[:,0]
   idx=np.where((h>k)!=(np.roll(h,1)>k))[0]
   for i in idx:
    a,b=poly[i-1],poly[i]
    hits.append(a[0]+(k-h[i-1])/(h[i]-h[i-1])*(b[0]-a[0]))
  hits.sort()
  for a,b in zip(hits[::2],hits[1::2]):
   if b-a>.08:tube([(x+.013,a,k+angle*a),(x+.013,b,k+angle*b)],.034,'354E62')
def train(gap=1.8,cut=None,roof=True,load=True,beam=True,exp=0,dx=0,split=False):
 z=27.2+gap
 def draw(m,col):
  clipped=m if cut is None else m^cut
  put(clipped,col)
  if cut is not None and col!=K and not clipped.is_empty():
   section_lines(clipped,cut.bounding_box()[3],col)
 if beam:
  draw(cad('track'),S)
  for y in [-23,0,23]:draw(cube(-75,y-6.35,18,150,12.7,3.048),Y if y else T)
 def car(m,col,h=0):draw(m.translate((dx,0,z+h)),col)
 car(cad('shoe'),L)
 for y in [-23,0,23]:
  car(cube(-67.5 if y else -35.5,y-6.35,-3.048,132 if y else 70,12.7,3.048),Y if y else T,exp*.42)
 for s in [-1,1]:
  for x in [-60,60]:
   y=36.75*s
   car(cad('roller').translate((x,y,-12.7)),T,-exp*.28)
   car(cyl(x,y,-12.8,1.5,12)+cyl(x,y,-14.9,2.8,2.1),K,-exp*.6)
  for x in [-52,52]:car(cyl(x,13.4*s,-3.2,1,6)+cyl(x,13.4*s,2.8,1.9,1.4),K,exp*1.65)
  if roof:
   panel=cad('door')
   if s<0:panel=panel.mirror((0,1,0))
   car(panel.translate((0,s*exp*.68,0)),T,exp)
 car(cad('deck'),W,exp)
 if load:
  for s in [-1,1]:
   car(cad('crate').translate((42*s,0,2.8)),Y,exp*1.4)
   for t in [-1,1]:car(cad('passenger').translate((20*s,t*11,4.6)),O if s==1 else T,exp*1.45)
 if roof:
  m=cad('shell')
  if split:m-=cube(-120,-60,-10,159,64,75)
  car(m,B,exp*2.3)
def mechanical():
 train(split=True)
 shot('hero',(.59,-1,.58),[('Shell',.08,.89,(4,8,55)),('Cargo',.06,.13,(-42,-8,41)),('Roller',.77,.08,(60,-40,21))])
 train(beam=False,exp=33)
 shot('stack',(.48,-1,.46),[('1 shell',.04,.91,(0,-26,133)),('Deck',.83,.54,(43,-28,63)),('Shoe',.06,.2,(-52,-27,27)),('Axle',.83,.09,(60,-37,-4))])
 train(cut=cube(-90,-60,-10,110,120,110))
 shot('section',(1,-.33,.32),[('Rider',.06,.91,(20,-11,41)),('Roof',.77,.9,(13,5,60)),('Hook',.04,.1,(19,-31,9)),('Beam',.76,.1,(20,10,8))])
 train(cut=cube(-8,-51,-5,10,102,34),roof=False,load=False)
 shot('suspension',(1,-.001,.07),[('Hook',.03,.07,(2,-27,10)),('Beam',.76,.09,(2,11,6)),('Shoe',.06,.91,(2,-30,26))],1.32)
 train(cut=cube(48,-53,2,12,37,27),roof=False,load=False)
 shot('wheelcut',(1,-.37,.22),[('M3 axle',.035,.9,(60,-36.75,26)),('Wheel',.04,.1,(60,-39,18)),('Rail',.81,.26,(60,-23,16))],1.25)
 train(cut=cube(-8,-52,-1,8,52,31),roof=False,load=False)
 shot('gapcut',(1,-.22,.14),[('Hook',.05,.08,(0,-28,9)),('Air',.78,.85,(0,-19,23.5)),('Stem',.78,.1,(0,-11,9))],1.28)
 train(beam=False,roof=False,load=False)
 shot('underside',(.11,-.48,-1),[('Roller',.04,.92,(60,37,18)),('Hook',.6,.06,(-18,-31,9))],1.22)
 train(roof=False)
 shot('plan',(.001,-.01,1),[(a,x,y,(i,j,24)) for a,x,y,i,j in [('A',.04,.91,-67,23),('B',.88,.91,67,23),('C',.04,.05,-67,-23),('D',.88,.05,67,-23)]],1.21)
 for n,g in [('low',.7),('high',3.4)]:
  train(g,cut=cube(-6,-45,-2,6,90,31),roof=False,load=False);shot(n,(1,-.001,.01))
 train(beam=False)
 shot('whole',(.28,-1,.18),margin=1.04)
 train(beam=False,roof=False,load=False)
 put(soft(-44,-26,46.8,88,52,2,.8),S)
 for i in [-1,1]:
  put(soft(-34,12*i-10,49,68,20,15,6),Y)
  for x in (-20,20):put(cube(x,12*i-10.2,48,4,20.4,16.4),K)
 shot('weights',(.58,-1,.73),[('Sand',.06,.9,(-18,-9,63)),('Tray',.79,.86,(44,-8,48)),('Base',.15,.08,(-25,-33,27))])
 train(beam=False)
 put(soft(-95,-49,-12,190,98,20,6),K);put(soft(-84,-44,8,168,88,4,1.8),S)
 put(soft(-52,-71,-12,104,25,16,4),L);put(cube(-35,-69,4,70,20,.3),K)
 shot('scale',(.34,-1,.55),[('Scale',.06,.1,(-62,-49,0))])
 for loaded in [False,True]:
  put(soft(-177,-57,-9,354,114,9,3),L)
  for x in [-75,75]:put(cad('track').translate((x,0,0)),S)
  for x in [-163,150]:put(cube(x,-51,0,13,102,46),O)
  if loaded:train(beam=False)
  else:
   for y in (23,0,-23):put(cube(-148,y-6,22.7,296,12,1),Y if y else T)
  shot('testcar' if loaded else 'rig',(.28,-1,.8),[('Stop',.03,.85,(-152,-12,43)),('Stop',.8,.06,(155,-42,23))] if loaded else [('150 mm',.12,.9,(-63,19,24)),('150 mm',.69,.82,(77,19,24)),('Join',.4,.1,(0,-32,20))])
if __name__=='__main__':
 mechanical()
 Path('art/labels.json').write_text(json.dumps(meta))
