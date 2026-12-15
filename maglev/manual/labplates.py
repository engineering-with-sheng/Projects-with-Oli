from figures import *
def science():
 # A four-station magnet comparison
 for j in [0,1]:
  for i in [-1,1]:
   for k in [-1,1]:
    north=(k>0 if i<0 or j==1 else k<0)
    put(soft(i*44+k*15-15,-12,54-j*54,30,24,22,1.6),O if north else B)
   vec((i*35,-17,48-j*54),(i*(64 if not j else 6),-17,48-j*54),K,1.6)
 shot('poles3',(.18,-1,.27),[(s,x,y,(i*29,-12,z)) for i,s,x,y,z in [(-1,'N',.21,.9,65),(1,'N',.68,.86,65),(-1,'N',.18,.07,11),(1,'S',.7,.06,11)]],1.36)
 for n in range(5):
  x=26*(n-2)
  put(soft(x-12,-14,0,24,28,12,2),B if n<4 else T)
  put(cyl(x,0,12,7,4),Y)
 shot('masses',(.45,-1,.72),[('50 g',.08,.85,(-52,0,16)),('50 g',.77,.14,(52,-13,7))])
 put(soft(-18,-18,-3,36,36,5,1),S)
 put(M.hull_points([(x,y,z) for x,z in [(-12,0),(0,25),(12,0)] for y in (-10,10)]),K)
 put(M.cylinder(26,4,quality=40).rotate((90,0,0)).translate((0,13,24)),Y)
 for ang,nm in [(9,'torque')]:
  def tilt(m,col):put(m.rotate((0,ang,0)).translate((0,0,27)),col)
  tilt(cube(-66,-12,0,132,24,4),B)
  for i in range(-5,6):tilt(cube(i*10,-12.1,2,1,3,2.1),W)
  for x,y in [(-46,0),(46,6),(46,-6)]:
   tilt(cad('passenger').translate((x,y,4)),T if x<0 else O)
  vec((-46,0,72),(-46,0,56),T,1.25);vec((46,0,72),(46,0,40),O,1.25)
 shot('torque',(.27,-1,.38),[('Pivot',.35,.04,(0,-14,24))],1.15)
 # Coil axis X. Wire, core and field direction.
 for mode in ['coil3','induction3']:
  lo=-37 if mode=='coil3' else 0
  if mode=='coil3':
   put(M.cylinder(110,10,quality=60).rotate((0,90,0)).translate((-55,0,0)),S)
  points=[(lo+t*1.05,14*cos(t),14*sin(t)) for t in np.linspace(0,22*pi if lo else 14*pi,740)]
  tube(points,1.72,C)
  for x,y,z in [points[0],points[-1]]:tube([(x,y,z),(x,22,-21),(x,22,-28)],1.7,C)
  if mode=='coil3':
   for s in [1,-1]:
    tube([(69*cos(t),0,s*32*sin(t)) for t in np.linspace(.1,pi-.1,120)],.52,T)
    vec((6,0,s*32),(-8,0,s*32),T,1.06)
   vec((54,0,0),(83,0,0),T,1.25)
   shot(mode,(.55,-1,.37),[('Wire',.1,.92,(-25,-14,0)),('Field',.76,.08,(44,0,-24)),('Core',.8,.81,(52,-6,4))],1.24)
  else:
   for i in [0,1]:put(soft(-76+26*i,-10,-9,26,20,18,1.5),B if not i else O)
   vec((-64,0,19),(-20,0,19),K,1.6)
   tube([(0,22,-28),(-5,-21,-28),(22,-21,-28),(14*pi*1.05,-21,-28),(14*pi*1.05,22,-28)],1.2,K)
   shot(mode,(-.5,-1,.35),[('Magnet',.04,.15,(-49,-9,0)),('Coil',.71,.91,(32,-12,10)),('Loop',.77,.16,(36,-21,-28))],1.24)
 # Section of a conducting tube, with illustrative circulating currents
 pipe=cyl(0,0,0,24,106)-cyl(0,0,-1,20,108)
 put(pipe-cube(-16,-32,-2,48,32,112),C)
 for z,col in [(35,B),(53,O)]:put(cyl(0,0,z,12,18),col)
 for z,d in [(22,1),(85,-1)]:
  tube([(21*cos(t),21*sin(t),z) for t in np.linspace(0,2*pi,120)],1,T)
  vec((-d*5,-21,z),(d*6,-21,z),T,1.15)
 vec((-36,-12,77),(-36,-12,20),O,1.7);vec((37,-12,40),(37,-12,77),T,1.7)
 shot('pipe',(.32,-1,.3),[('Copper',.04,.89,(-15,0,101)),('Current',.69,.91,(10,-18,85)),('Fall',.05,.1,(-36,-12,22)),('Brake',.76,.21,(37,-12,55))],1.14)
 put(soft(-75,-32,-4,150,64,4,.8),S)
 for x,s in [(-24,1),(24,-1)]:
  for r in [8,13,18]:
   tube([(x+r*cos(t),r*sin(t),1) for t in np.linspace(0,2*pi,100)],.68,Y)
  vec((x-5*s,-18,1.4),(x+5*s,-18,1.4),Y,1)
 put(soft(-16,-10,10,32,20,17,2),O);put(soft(-16,-10,27,32,20,17,2),B)
 vec((-21,-10,20),(-65,-10,20),T,1.6);vec((18,0,42),(65,0,42),K,1.6)
 shot('brake3',(.35,-1,.62),[('Motion',.71,.93,(51,0,42)),('Drag',.04,.8,(-55,-10,20)),('Loops',.4,.04,(23,-18,1))],1.26)
 # Cutaway system concepts, not dimensions of real vehicles
 for n in ['ems3','eds3']:
  put(soft(-38,-32,40,100,64,30,8)^cube(-37,-50,30,64,100,48),B)
  put(cube(-37,-30,39,64,60,4),W)
  for side in [-1,1]:
   put(cube(-37,side*32-1,51,64,2,10),K)
   if n=='ems3':
    put(cube(-37,side*35-3,10,64,6,35),B)
    put(cube(-37,side*26-10,9,64,20,6),B)
    put(cube(-37,side*22-5,15,64,10,6),O)
    put(cube(-37,side*22-5,26,64,10,4),K)
    for x in [-33,-19,-5,9,23]:put(cube(x,side*22-5.2,15,1.1,10.4,6),Y)
    vec((32,side*22,16),(32,side*22,29),T,1.05)
   else:
    put(cube(-37,side*47-5,0,64,10,51),S)
    put(cube(-37,side*29-3,19,64,6,22),B)
    for x in [-23,6]:
     tube([(x+11*cos(t),side*41,28+15*sin(2*t)) for t in np.linspace(0,2*pi,160)],1.4,C)
     put(soft(x-13,side*33-2,21,26,4,16,1.5),O if x>0 else K)
    vec((38,side*28,6),(38,side*28,24),T,1.3)
    vec((34,side*46,31),(34,side*32,31),Y,1.15)
  if n=='ems3':
   put(cube(-37,-27,30,64,54,6),S);put(cube(-37,-10,-6,64,20,36),L)
   shot(n,(1,-.34,.26),[('Car',.11,.88,(12,-27,63)),('Steel',.79,.71,(27,22,28)),('Magnet',.025,.09,(23,-23,17)),('Beam',.75,.09,(27,7,8))],1.32)
  else:
   put(cube(-37,-52,-6,64,104,6),L)
   shot(n,(1,-.4,.33),[('Car',.08,.86,(12,-30,58)),('Coil',.79,.86,(3,41,39)),('Lift',.15,.08,(38,-28,17)),('Guide',.76,.12,(34,40,31))],1.32)
 for j in [0,1]:
  z=55*(1-j)
  put(cube(-82,-13,z,164,26,5),L)
  for i in range(8):
   col=[S,O,B,S][(i-j)%4]
   put(soft(-79+i*20,-12,z+5,18,24,6,2),col)
   for h in [-2,2]:put(cube(-70+i*20+h,-12.2,z+5,1,24.4,6),Y)
  x=-47+j*20
  put(soft(x,-12,z+15,55,24,22,7),K)
  for h in range(4):put(cube(x+8+10*h,-12.2,z+23,7,1.6,8),W)
  vec((x+60,0,z+26),(x+94,0,z+26),T,1.45)
 shot('motor3',(.26,-1,.48),[('First',.01,.89,(-34,-12,82)),('Next',.02,.11,(-16,-12,26))],1.18)
def manufacturing():
 # Magnified nozzle, extruded roads, staggered layers
 for j in range(5):
  for k in range(6):
   if j==4 and k>2:continue
   tube([(-42,k*6,j*3.3),(6 if j==4 and k==2 else 42,k*6,j*3.3)],2,B if j%2 else T)
 put(M.cylinder(15,2.5,13,quality=64).translate((6,12,16)),Y)
 put(M.cylinder(10,16,quality=6).translate((6,12,31)),Y)
 put(cyl(6,12,41,9,11),K)
 vec((23,6,30),(47,6,30),O,1.4)
 shot('nozzle',(.6,-1,.55),[('Nozzle',.03,.87,(-3,12,32)),('Layers',.06,.1,(-24,0,6)),('New line',.68,.07,(6,12,14))],1.3)
 # Actual print orientation, semi-finished model and top layer
 m=cad('shell').rotate((0,-90,0)).translate((0,0,87))
 put(m^cube(-60,-60,-1,120,120,113),B)
 put(m^cube(-60,-60,112,120,120,1.5),Y)
 put(soft(-68,-54,-4,99,108,4,1.4),K)
 for i in range(-5,6):
  put(cube(-68,i*9,.02,99,.3,.15),S)
  put(cube(-19+i*9,-54,.02,.3,108,.15),S)
 put(cube(-25,-39,.2,28,78,.4),T)
 vec((6,24,19),(6,24,88),T,1.9)
 shot('print3',(.84,-1,.45),[('Layer',.1,.93,(-25,-14,113)),('Up',.73,.78,(6,24,73)),('Brim',.04,.13,(-12,-37,.6))],1.19)
 for j in range(9):
  for side in [-1,1]:
   put(soft(side*(35-j*4)-2.7,-12,j*4,5.4,24,4,.9),T if j==8 else B)
 put(cube(-45,-14,-4,90,28,4),S)
 shot('arch3',(.35,-1,.38),[('Tip',.1,.91,(-3,-12,34)),('Overlap',.7,.86,(20,-12,19))],1.25)
 # Functional section through a nylon axle at X = 60
 train(cut=cube(56,-44,13,4,11,16.2),beam=False,roof=False,load=False)
 shot('fit3',(1,-.26,.23),[('Tab',.07,.9,(60,-39,27)),('Axle',.79,.87,(60,-36.75,23)),('Wheel',.025,.25,(60,-39,20)),('Head',.76,.09,(60,-36.75,15))],1.26)
 # Gate assembly, lever and vertical cut through pivot
 for full in [True,False]:
  def gate(m,col):
   part=m if full else m^cube(-26,-26,-1,26,52,50)
   put(part,col)
   if not full and col in [B,L]:section_lines(part,0,col)
  gate(cad('pivot'),L);gate(cad('lever').translate((0,0,28)),B)
  gate(cyl(0,0,1.8,2,35)+cyl(0,0,36.8,4,3),K)
  gate(cyl(0,0,36,4.5,.8)-cyl(0,0,35,2,4),Y)
  gate(M.cylinder(3.2,4.1,quality=6).translate((0,0,1.8))-cyl(0,0,0,2,6),O)
  if full:
   gate(cyl(0,-18,16,2,20)+cyl(0,-18,36,4,3),O)
   shot('gate3',(1,.34,.83),[('Stop',.06,.85,(0,-48,36)),('Pivot',.37,.91,(0,0,39)),('Pin',.21,.06,(0,-18,39)),('Handle',.78,.15,(0,64,36))],1.29)
  else:shot('pivotcut',(1,-.26,.29),[('Washer',.01,.89,(0,-3,36.4)),('Bolt',.79,.76,(0,0,22)),('Nut',.11,.08,(0,-3,3))],1.32)
if __name__=='__main__':
 data=json.loads((A/'labels.json').read_text())
 science();manufacturing()
 for f in sorted(Path('..').rglob('*.stl')):
  key=f.relative_to('..').with_suffix('').as_posix()
  solid=cad(key)
  if key.startswith('buffer') or key=='lever':solid=solid.rotate((0,0,-90))
  put(solid,B if key not in ['lever','roller','roller-close','roller-loose'] else T)
  shot('iso-'+key.replace('/','-'),(1,-1,1),margin=1.04)
 (A/'labels.json').write_text(json.dumps(data|meta))
