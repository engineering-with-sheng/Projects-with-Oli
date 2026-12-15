"""Vector section geometry shared by the books and ANSI B sheets."""
from figures import cad,cube,cyl,M
from reportlab.lib.colors import HexColor
from math import hypot
def loops(m,x=0):
 # View from +X. Sheet right = +Y and sheet up = +Z.
 return m.rotate((0,-90,0)).rotate((0,0,-90)).slice(x).to_polygons()
def hatch(c,polys,ink='143753',base='EAF3FA',pitch=5,sign=1,stroke=.7,thin=.35):
 pts=[p for poly in polys for p in poly]
 if not pts:return
 path=c.beginPath()
 for poly in polys:
  path.moveTo(*poly[0])
  for pt in poly[1:]:path.lineTo(*pt)
  path.close()
 c.saveState();c.setStrokeColor(HexColor('#'+ink));c.setFillColor(HexColor('#'+base))
 c.drawPath(path,stroke=0,fill=1,fillMode=0)
 c.saveState();c.clipPath(path,stroke=0,fillMode=0);c.setLineWidth(thin)
 lo=min(x for x,y in pts);hi=max(x for x,y in pts)
 a=min(y for x,y in pts);b=max(y for x,y in pts);d=b-a
 x=lo-d
 while x<hi+d:
  c.line(x,a,x+sign*d,b);x+=pitch
 c.restoreState();c.setLineWidth(stroke);c.drawPath(path,fill=0,stroke=1)
 c.restoreState()
def section(c,kind,cx,cy,scale,gap=2,style=1):
 z=27.2+gap
 mid,base=0,16
 pos=0
 if kind=='wheel':mid,base,pos=-32,20,60
 if kind=='bolt':mid,base,pos=-36.75,22,60
 if kind=='body':base,pos=30,20
 if kind=='gate':mid,base=0,20
 if kind=='guide':base=15
 def draw(m,color,spacing=5,direction=1,solid=False):
  polys=[[(cx+(y-mid)*scale,cy+(h-base)*scale) for y,h in poly] for poly in loops(m,pos)]
  if solid:
   c.setFillColor(HexColor('#'+color))
   for poly in polys:
    p=c.beginPath();p.moveTo(*poly[0])
    for xy in poly[1:]:p.lineTo(*xy)
    p.close();c.drawPath(p,fill=1,stroke=0)
  else:hatch(c,polys,'173E59',color,spacing*style,direction,.7*style,.36*style)
 if kind=='gate':
  draw(cad('pivot'),'D9EAF6')
  draw(cad('lever').translate((0,0,28)),'81C8F3',6,-1)
  draw(cyl(0,0,36,4.5,.8),'ECB21A',solid=True)
  draw(M.cylinder(3.2,4.1,quality=6).translate((0,0,1.8)),'FA7950',solid=True)
  draw(cyl(0,0,1.8,2,35)+cyl(0,0,36.8,4,3),'243852',solid=True)
  return
 def car(m,*args,**kw):draw(m.translate((0,0,z)),*args,**kw)
 if kind!='bolt':
  draw(cad('track'),'CEE1F1',5)
  for y in [-23,0,23]:
   col='FFCA55' if y else '63D7C1'
   draw(cube(-75,y-6.35,18,150,12.7,3.048),col,3.6,-1)
   car(cube(-67.5 if y else -35.5,y-6.35,-3.048,132 if y else 70,12.7,3.048),col,3.6)
 car(cad('shoe'),'9DCBED',5.6,-1)
 if kind=='body':
  car(cad('deck'),'D2E6F4',5)
  car(cad('shell'),'7BBDE8',5,-1)
  for y in [-11,11]:car(cad('passenger').translate((20,y,4.6)),'FFA580',4.4,-1)
 if kind in ('wheel','bolt'):
  car(cad('roller').translate((60,-36.75,-12.6)),'75DCCB',4)
  car(cyl(60,-36.75,-12.8,1.5,12)+cyl(60,-36.75,-14.9,2.8,2.1),'233C54',solid=True)
