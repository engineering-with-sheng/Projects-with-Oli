"""Rebuild with python -X utf8 drawings.py after labplates.py."""
from sections import *
from pathlib import Path
import numpy as np, trimesh
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from math import atan2,sin,cos,pi
for f,n in [('arial','R'),('arialbd','B')]:pm.registerFont(TTFont(n,'C:/Windows/Fonts/'+f+'.ttf'))
out=Path('../../robot-sim/public/oliver/Engineering-Drawings.pdf')
c=canvas.Canvas(str(out),pagesize=(17*72,11*72));c.setTitle('Oliver Express | Mechanical drawing set');c.setAuthor('Sheng Qi and Oliver')
ink='102D43';blue='125985';light='B8CDDA';accent='007567';white='FFFFFF'
def col(t):return HexColor('#'+t)
def txt(x,y,s,h=3.25,b='R',k=ink,align=0,limit=390):
 c.setFillColor(col(k));s=str(s)
 h=min(h,h*limit/max(.1,pm.stringWidth(s,b,h)))
 c.setFont(b,h);[c.drawString,c.drawCentredString,c.drawRightString][align](x,y,s)
def line(x,y,u,v,w=.22,k=ink):
 c.setStrokeColor(col(k));c.setLineWidth(w);c.line(x,y,u,v)
def rect(x,y,w,h,k=ink,fill=False):
 c.setLineWidth(.28);c.setFillColor(col(k));c.setStrokeColor(col(k));c.rect(x,y,w,h,stroke=int(not fill),fill=int(fill))
def symbol(x,y):
 for r in (3,6):
  c.setLineWidth(.35);c.setStrokeColor(col(ink));c.circle(x,y,r)
 for a,b,u,v in [(10,3,22,6),(10,-3,22,-6),(10,3,10,-3),(22,6,22,-6)]:line(x+a,y+b,x+u,y+v,.36)
 center(x-8,y,x+25,y);center(x,y-8,x,y+8)
def center(x,y,u,v):
 c.saveState();c.setDash([6,1,1,1],0);line(x,y,u,v,.18,blue);c.restoreState()
def head(x,y,t,size=2.8):
 p=c.beginPath();p.moveTo(x,y)
 for j in [-.17,.17]:p.lineTo(x+size*cos(t+j),y+size*sin(t+j))
 p.close();c.setFillColor(col(ink));c.drawPath(p,fill=1,stroke=0)
def dim(x1,x2,y,d,value):
 lo,hi=sorted((x1,x2));sg=1 if d>0 else -1;v=y+d
 for x in (lo,hi):line(x,y+sg,x,v+sg*1.6,.18)
 small=hi-lo<15
 line(lo-(5 if small else 0),v,hi+(13 if small else 0),v,.2)
 head(lo,v,pi if small else 0);head(hi,v,0 if small else pi)
 txt(hi+7 if small else (hi+lo)/2,v+1.3,value,3.6,'B',align=1)
def vert(y1,y2,x,d,t):
 c.saveState();c.translate(x,0);c.rotate(90);dim(y1,y2,0,-d,t);c.restoreState()
def fmt(v):return ('%.2f'%v).rstrip('0').rstrip('.')
def page(i,title,scale='NTS',qty='—',file='ASSEMBLY REFERENCE'):
 c.bookmarkPage('s'+str(i));c.addOutlineEntry('OE-%03d   '%i+title,'s'+str(i))
 c.saveState();c.scale(mm,mm)
 rect(9,9,413.8,261.4);line(9,38,422.8,38,.45)
 for j in range(6):
  x=9+413.8*(j+.5)/6
  txt(x,272,6-j,2.9,align=1)
 for j in range(4):txt(4,65+j*53,'ABCD'[j],3,'B')
 symbol(21,24);txt(13,12,'THIRD ANGLE',3.05,'B')
 for x in (50,171,239,365):line(x,9,x,38)
 txt(55,31,'Design by Sheng Qi and Oliver',4.4,'B',blue)
 txt(55,24,'For educational purposes only.',3.5,'B')
 txt(55,17,'Not for use on a real engineering project.',3.5,'B')
 txt(175,31,'UNITS   mm       SIZE   B',3.25,'B')
 txt(175,24,'SCALE   '+scale+'       QTY   '+str(qty),3.15,'B',limit=61)
 txt(175,16,'DO NOT SCALE DRAWING',3.1,'B')
 txt(243,31,'OLIVER EXPRESS    /    MAGNETIC RAILWAY',3.3,'B',accent)
 txt(243,22,title.upper(),5.3,'B',limit=117)
 txt(243,14,file,3.25,'R',blue,limit=118)
 txt(369,31,'PROTOTYPE    /    REV  R3',3.35,'B')
 txt(369,22,'OE-%03d'%i,6,'B')
 txt(369,14,'SHEET   %02d   OF   22'%(i+1),3.25)
def done():c.restoreState();c.showPage()
def image(name,x,y,w,h):c.drawImage('art/'+name+'.png',x,y,w,h,preserveAspectRatio=True,anchor='c')
def sectionLabel(x,y,s):txt(x,y,s,3.25,'B',blue,1)
def edges(m,axes):
 # Exact clipping against projected front triangles. Split each crease at its
 # visibility transitions. Smooth tessellation edges are intentionally omitted.
 mesh=m.to_mesh()
 t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts,process=False)
 v=t.vertices@np.array(axes).T
 tri=v[t.faces];n=t.face_normals@np.array(axes).T
 adj=t.face_adjacency
 nz=n[adj,2]
 sharp=(t.face_adjacency_angles>.27)|((nz.min(axis=1)<=1e-7)&(nz.max(axis=1)>1e-7))
 ids=t.face_adjacency_edges[sharp]
 front=tri[n[:,2]>1e-7]
 mn=front.min(1);mx=front.max(1)
 p=front[:,0];u=front[:,1]-p;w=front[:,2]-p
 det=u[:,0]*w[:,1]-u[:,1]*w[:,0]
 mat=np.column_stack([w[:,1],-w[:,0],-u[:,1],u[:,0]]).reshape(-1,2,2)/det[:,None,None]
 out=[[],[]]
 for i,j in ids:
  a,b=v[i],v[j];d=b-a
  if np.linalg.norm(d[:2])<.012:continue
  mask=(np.minimum(a[:2],b[:2])<mx[:,:2]+1e-6).all(1)&(np.maximum(a[:2],b[:2])>mn[:,:2]-1e-6).all(1)&(mx[:,2]>min(a[2],b[2])+.001)
  if not mask.any():out[0].append((a[:2],b[:2]));continue
  def tests(point):
   delta=point-p[mask]
   aa,bb=np.einsum('ijk,ik->ij',mat[mask],delta[:,:2]).T
   return np.array([aa+1e-7,bb+1e-7,1-aa-bb+1e-7,aa*u[mask,2]+bb*w[mask,2]-delta[:,2]-.001])
  start=tests(a);stop=tests(b);inc=stop-start
  cross=-start/np.where(abs(inc)>1e-11,inc,1)
  lo=np.maximum(0,np.where(inc>1e-11,cross,-1).max(0))
  hi=np.minimum(1,np.where(inc< -1e-11,cross,2).min(0))
  ok=(hi>lo)&~((abs(inc)<=1e-11)&(start<0)).any(0)
  at=0
  def seg(z,q,h):
   if (q-z)*np.linalg.norm(d[:2])>.01:out[h].append(((a+d*z)[:2],(a+d*q)[:2]))
  for l,r in sorted(zip(lo[ok],hi[ok])):
   if r<=at:continue
   seg(at,l,0);seg(max(l,at),r,1);at=r
  seg(at,1,0)
 return out
def view(m,mode,x,y,s):
 axes=[[[1,0,0],[0,1,0],[0,0,1]],[[1,0,0],[0,0,1],[0,-1,0]],[[0,1,0],[0,0,1],[1,0,0]]][mode]
 visible,hidden=edges(m,axes)
 for lines,weight,clr in [(hidden,.19,'536A7C'),(visible,.42,ink)]:
  c.saveState();c.setLineWidth(weight);c.setStrokeColor(col(clr))
  if lines is hidden:c.setDash([2.4,1],0)
  path=c.beginPath()
  for a,b in lines:
   path.moveTo(x+a[0]*s,y+a[1]*s);path.lineTo(x+b[0]*s,y+b[1]*s)
  c.drawPath(path);c.restoreState()
def part(num,key,title,qty,notes,offset=0):
 m=cad(key)
 if key.startswith('buffer') or key=='lever':m=m.rotate((0,0,-90))
 bb=np.array(m.bounding_box()).reshape(2,3);a,b,h=bb[1]-bb[0];m=m.translate(tuple(-bb.mean(0)))
 scale=next(k for k in [6,5,4,3,2,1.5,1,.75,.5] if k*(a+b)<213 and k*b<86 and k*h<64)
 q=scale
 sc={.75:'3:4',1.5:'3:2',.5:'1:2'}.get(q,fmt(q)+':1')
 page(num,title,sc,qty,('Sharp/' if '/' in key else 'Curved/' if key=='shell' else 'Optional-fit/' if 'roller-' in key else 'Shared/')+key.split('/')[-1]+'.stl')
 print(num,key,sc,flush=True)
 line(278,38,278,270,.27);line(278,175,423,175);line(278,108,423,108)
 image('iso-'+key.replace('/','-'),283,186,135,79);sectionLabel(350,179,'ISOMETRIC    /    NTS')
 x=142-(b*q+30)/2;r=x+(a+b)*q/2+30;yt=209;yf=95
 view(m,0,x,yt,q);view(m,1,x,yf,q);view(m,2,r,yf,q)
 w=a*q/2;d=b*q/2;z=h*q/2
 if key.startswith('roller') or key=='passenger':
  dim(x-w,x+w,yf+z,11,'Ø'+('%.2f'%a)+' ±'+('0.05' if key.startswith('roller') else '0.10'))
 else:
  dim(x-w,x+w,yt+d,11,fmt(a));vert(yt-d,yt+d,x-w,-11,('64.00 ±0.10' if key=='track' else '3.20 ±0.10' if key=='door' else fmt(b)))
 vert(yf-z,yf+z,x-w,-11,fmt(h))
 sectionLabel(x,yt-d-15,'TOP');sectionLabel(x,yf-z-13,'FRONT');sectionLabel(r,yf-z-13,'RIGHT SIDE')
 # Transverse cutting plane looking towards negative X.
 xp=x+offset*q
 c.saveState();c.setDash([8,1,1,1,1,1],0);line(xp,yt-d-5,xp,yt+d+5,.37,ink);c.restoreState()
 for yy in [yt-d-5,yt+d+5]:
  line(xp,yy,xp+9,yy,.43);head(xp,yy,0,3.6);txt(xp+10,yy-1.25,'A',3.7,'B')
 for u,v,diam in holes.get(key,[]):
  xx=x+q*u;yy=yt+q*v;rr=q*diam*.5+2.5;center(xx-rr,yy,xx+rr,yy);center(xx,yy-rr,xx,yy+rr)
 if key.startswith('roller') or key=='passenger':center(x,yf-z-3,x,yf+z+3);center(r,yf-z-3,r,yf+z+3)
 if key in ('deck','shoe','track','platform','lever','pivot') or key.startswith('buffer'):
  u,v,dist=patterns[key]
  for j in (u,v):
   yy=min(b for a,b,dia in holes[key] if a==j)
   center(x+j*q,yt+yy*q,x+j*q,yt-d-1.5)
  dim(x+u*q,x+v*q,yt-d,-24,fmt(dist))
 if key.startswith('roller'):
  xx=x+1.65*q*.707;yy=yt+1.65*q*.707
  line(xx,yy,x+w+6,yt+d);line(x+w+6,yt+d,x+w+35,yt+d);head(xx,yy,atan2(yt+d-yy,x+w+6-xx))
  txt(x+w+7,yt+d+1.5,'Ø3.30 THRU',3.7,'B')
 polys=loops(m,offset)
 assert len(polys),key
 # Draw the section in the same direction as the right-side view.
 pts=np.vstack(polys);ctr=(pts.min(0)+pts.max(0))/2
 factor=next(v for v in [5,4,3,2,1.5,1,.75,.5] if max(np.ptp(pts,axis=0)*v/[115,48])<1)
 hatch(c,[((poly-ctr)*factor+np.array([350,145])).tolist() for poly in polys],ink,'FFFFFF',2.5,1,.39,.15)
 sectionLabel(350,112,'SECTION A–A     /     '+{.75:'3:4',1.5:'3:2',.5:'1:2'}.get(factor,fmt(factor)+':1'))
 txt(284,99,'FEATURE NOTES',3.6,'B',accent)
 y=91
 for i,n in enumerate(notes):
  txt(284,y,str(i+1)+'.',3.35,'B',blue)
  for st in simpleSplit(n,'R',3.4,123):
   txt(290,y,st,3.4);y-=4.6
  y-=1.1
 assert y>38,(key,y)
 txt(16,47,'UNLESS NOTED    /    LINEAR ≤100 ±0.20    •    >100 ±0.30    •    ANGULAR ±1°',3.1,'B',blue)
 txt(16,41,'FIT LIMITS TAKE PRIORITY    /    OE-020 AND OE-021',3.1,'B',blue)
 done()

holes={k:[(0,0,3.3)] for k in ['roller','roller-close','roller-loose']}
holes.update(passenger=[(0,0,8.9)],shoe=[(x,y,3) for x in [-60,60] for y in [-36.75,36.75]]+[(x,y,1.7) for x in [-52,52] for y in [-13.4,13.4]],deck=[(x,y,2.5) for x in [-52,52] for y in [-13.4,13.4]],track=[(x,11.5,2.48) for x in [-45,45]],platform=[(-50,0,2.5),(50,0,2.5)],lever=[(-9,0,4.6),(-27,0,4.8)],pivot=[(0,0,4.5),(0,-18,4.8),(-18,0,4.8),(18,0,4.8),(-15,12,2.5),(15,12,2.5)])
for k in ['buffer','buffer-left']:holes[k]=[(x,2 if k.endswith('left') else -2,2.5) for x in (10.5,22.5)]
patterns={'deck':(-52,52,104),'shoe':(-60,60,120),'track':(-45,45,90),'platform':(-50,50,100),'lever':(-27,-9,18),'pivot':(-15,15,30),'buffer':(10.5,22.5,12),'buffer-left':(10.5,22.5,12)}
shellnotes=['Choose ONE shell for the car. Print vertically on the nose.','3 nominal roof and side profile offsets. Use supplied STL for contoured surfaces and vents.','4 locating slots. Match to the deck keys at ±42 from mid-length.','Lift vertically to remove. Support the deck for handling.']
wheelnotes=['4 identical rollers per build. Print flat, bore vertical.','Finish bore with a 3.3 drill. Remove burrs. Do not tap the wheel.','M3 × 12 nylon pan head axle. Set 0.20 axial play. Check free rotation.']
parts=[
 ('shell','Curved shell','1 ALT',shellnotes,20),
 ('sharp/shell','Faceted shell','1 ALT',shellnotes,20),
 ('deck','Cabin deck',1,['4X Ø2.5 THRU on 104 × 26.8 centred pattern.','4X Ø9.7 seat recess. Centres at ±20 longitudinal and ±11 transverse from deck centre.','2 cargo wells, 18 × 14 each. Floor thickness 2.8.','Use 4X M2 × 6 tapping screws into shoe.'],20),
 ('door','Sliding door',2,['Finger slot 22 × 7 with 2X R3.5 ends. Centre 8.8 from top edge.','Print flat. Install one on each side, slot high.','Confirm 20 travel before fitting cover.'],0),
 ('shoe','Magnetic shoe',1,['4X M3 × 0.5 THRU outer tabs. Drill Ø2.5 before tapping. Centred 120 × 73.5 pattern.','4X square pilots 1.7 across flats. Centred 104 × 26.8 pattern.','3 pockets 13.4 wide × 3.4 deep at 23 pitch. Integral skin 1.2.','Hook opening 66. Do not mix with prior two-lane shoe.'],0),
 ('roller','Guide roller · standard','4',['Ø9 OD. Centred side gap 0.25 nominal.']+wheelnotes,0),
 ('roller-loose','Guide roller · loose fit','4 ALT',['Ø8.7 OD. Centred side gap 0.40 nominal.']+wheelnotes,0),
 ('roller-close','Guide roller · close fit','4 ALT',['Ø9.2 OD. Centred side gap 0.15 nominal.']+wheelnotes,0),
 ('passenger','Passenger',4,['Ø8.9 base × 4 high. Ø7.3 body. Spherical head R4.','Fit in Ø9.7 seat recess. Nominal diametral clearance 0.8.','Print upright. Supervise small parts.'],0),
 ('crate','Cargo basket',2,['Inside 13.6 × 11.6. Bottom 2 thick. Walls 2.2 thick.','6 wide finger opening. Print open side up.','Use a matched pair for balance.'],0),
 ('track','Three-lane beam',4,['3X 13.4 × 3.4 THRU tunnels at 23 pitch. Centre lane on mid-width. Top skin 1.2.','2X square pilots 2.48 across flats. Centres 30 from ends, 11.5 from centre towards rear.','Stem width 36. Head thickness 8.6. Print on end.','Joint faces must sit flush. Use continuous strips.'],0),
 ('platform','Boarding platform',1,['2X Ø2.5 THRU on centreline, 15 from each end.','Print open side up. Turn over for installation.','Platform face 2 thick. Board coordinates on OE-017.'],-50),
 ('pivot','Gate pivot block',2,['Ø4.5 THRU centred. Underside Ø10 recess 5 deep with tapered runout.','3X Ø4.8 THRU for lock pin on radius 18 at 90° intervals.','2X Ø2.5 THRU board pilots, 12 behind centre, 30 apart.','Fit M4 nut into underside recess.'],0),
 ('lever','Gate lever',2,['Ø4.6 THRU pivot 54 from wide end on centreline.','Ø4.8 THRU lock pin 18 towards wide end from pivot.','Blade width 10. Paddle 18 wide × 28 long.','Fit M4 × 35 pivot and removable M4 × 20 pin.'],-9),
 ('buffer-left','Left end stop',1,['2X Ø2.5 THRU pilots on 12 pitch, 14 from outer stop face.','Foot 24 × 24 × 9. End wall 4 thick.','Low wing covers three tunnel ends. Install on left.'],10.5),
 ('buffer','Right end stop',1,['2X Ø2.5 THRU pilots on 12 pitch, 14 from outer stop face.','Foot 24 × 24 × 9. End wall 4 thick.','Low wing covers three tunnel ends. Install on right.'],10.5)]
def heading(y,title,small):
 txt(17,y,title,8.3,'B');txt(415,y,small,3.6,'B',accent,2)
 line(16,y-5,416,y-5,.32)
def index():
 page(0,'General arrangement','NTS','1','OE-001 TO OE-021    /    CAD REFERENCE')
 heading(253,'Oliver Express','DRAWING REGISTER     /     SHENG QI AND OLIVER')
 image('stack',15,67,205,172)
 txt(116,63,'EXPLODED CAR    /    CURVED OPTION',3.6,'B',blue,1)
 txt(20,48,'SHARED PARTS    +    1 COVER    +    4 MATCHING ROLLERS',3.3,'B')
 for i,(key,title,qty,notes,off) in enumerate(parts+[('','Board and hole coordinates',1,[],0),('','Magnet cuts and hardware',1,[],0),('','Assembly sections and fits',1,[],0),('','Fit and tolerance schedule',1,[],0),('','Worst-case fit checks',1,[],0)]):
  x=229+95*(i//11);y=234-(i%11)*8.35
  txt(x,y,'OE-%03d'%(i+1),3.5,'B',blue);txt(x+21,y,title,3.45,limit=68)
  c.linkRect('', 's'+str(i+1),(x,y-1,x+90,y+5),relative=1,thickness=0)
 txt(229,138,'DRAWING BASIS',4.1,'B',accent)
 for j,t in enumerate(['Third-angle orthographic projection. ANSI B, 17 × 11 in.','ASME Y14.3 and Y14.5 conventions used as educational references.','General linear ±0.20 up to 100, ±0.30 above 100. Angles ±1°.','STLs govern freeform profiles. Fit limits on OE-020 take priority.','PLA Basic or PETG HF. Use one material. Remove burrs before assembly.','ALT means choose one option. Do not combine different roller sizes.','Views show assembly axes. Use the supplied STL orientation for printing.']):
  txt(229,128-j*7.6,t,3.5)
 for i,(s,dash) in enumerate([('VISIBLE',[]),('HIDDEN',[2.4,1]),('CENTRE',[6,1,1,1])]):
  x=229+i*61;c.saveState();c.setDash(dash,0);line(x,62,x+24,62,.42 if not i else .2);c.restoreState();txt(x+27,61,s,3.15,'B')
 txt(229,48,'A–A   Cut faces hatched. Longitudinal fasteners shown unsectioned.',3.45)
 done()
def extras():
 page(17,'Baseboard hole layout','1:2','1','TOP VIEW    /    BOARD STOCK    /    12–13 THICK')
 heading(254,'Baseboard drilling plan','ORIGIN   /   FRONT LEFT CORNER')
 x=35;y=101
 rect(x,y,360,130);center(x-3,y+65,x+363,y+65)
 dim(x,x+360,y+130,10,'720');vert(y,y+130,x,-10,'260')
 sets=[('T','Track',[90,180,240,330,390,480,540,630],[141.5]),('G','Gates',[81,111,609,639],[73]),('P','Platform',[138,238],[61]),('B','Buffers',[45,675],[141,153])]
 for i,(code,name,xs,ys) in enumerate(sets):
  for xx in xs:
   for yy in ys:
    u=x+xx/2;v=y+yy/2
    c.setLineWidth(.32);c.setStrokeColor(col(ink));c.circle(u,v,1);center(u-2.4,v,u+2.4,v);center(u,v-2.4,u,v+2.4)
    txt(u+3,v-1,code,3.2,'B',blue)
  h=77-i*8
  txt(18,h,code+'    '+name,3.5,'B');txt(64,h,'   /   '.join(map(str,xs)),3.6);txt(194,h,'   /   '.join(map(str,ys)),3.6)
 for u,s in [(18,'GROUP'),(64,'X    FROM LEFT'),(194,'Y    FROM FRONT')]:txt(u,86,s,3.2,'B',accent)
 line(18,83,244,83)
 txt(36,95,'0, 0',3.5,'B');txt(215,94,'FRONT    /    PLATFORM SIDE',3.45,'B',blue,1)
 txt(264,85,'18X   Ø4 THRU    /    SEE OE-020',4,'B',accent)
 for i,t in enumerate(['Each X pairs with every Y in the same row.','Countersink underside to seat #6 heads flush.','Check actual printed parts against marks before drilling.','Use full-size templates in the build book, pages 18–20.']):txt(264,75-i*8,t,3.6)
 done()
 page(18,'Magnet and hardware schedule','NTS','1 SET','PURCHASED ITEMS    /    THREE-LANE VERSION')
 heading(254,'Cut and purchase schedule','LENGTHS IN mm    /    CHECK ACTUAL STOCK')
 txt(18,235,'MAGNETIC STRIP    /    12.7 WIDE × 3.048 THICK',4.3,'B',accent)
 for i,(n,t,x,qty) in enumerate([('M1','Outer car',132,2),('M2','Centre car',70,1),('M3','Test beam pair',296,3),('M4','Full guideway',596,3)]):
  yy=213-i*25;txt(19,yy,n+'    '+t,3.5,'B');rect(62,yy-1,147*x/596,3.17,blue if i!=1 else accent,True)
  txt(212,yy,str(qty)+'X  '+str(x),3.7,'B')
 txt(18,115,'Total 3,010 from one 3,048 roll. Allow 12 for a fit sample. Limits on OE-020.',3.8)
 txt(18,104,'Mark one broad face A and the other B before cutting.',3.8)
 txt(18,93,'Across the car, facing down     A   /   B   /   A',3.8,'B')
 txt(18,82,'Across the track, facing up      A   /   B   /   A',3.8,'B')
 txt(18,66,'Same faces oppose across each gap. Centre the continuous strips.',3.6)
 txt(18,54,'Use either test or full track strips. Never stack them.',3.6)
 txt(249,235,'FASTENERS    /    ONE COMPLETE MODEL',4.3,'B',accent)
 for i,(code,qty,label,loc) in enumerate([('H1',4,'M2 × 6 Phillips tapping screw','Deck to shoe'),('H2',4,'M3 × 0.5 × 12 nylon pan screw','Roller axles'),('H3',18,'#6 × 3/4 in flat head wood screw','Board'),('H4',2,'M4 × 0.7 × 35 pan screw','Pivots'),('H5',2,'M4 hex nut, 0.7 pitch','Pivot bases'),('H6',2,'M4 thin washer','Under pivot heads'),('H7',2,'M4 × 0.7 × 20 pan screw','Removable pins')]):
  y=214-i*20;line(249,y+12,414,y+12,.18,light)
  txt(249,y,code,3.5,'B',blue);txt(265,y,str(qty)+'X',3.5,'B');txt(280,y,label,3.6);txt(370,y,loc,3.6)
 txt(249,65,'Check screw tip clearance before use. No adhesive required.',3.6)
 txt(249,54,'Adult control required for magnets and all loose hardware.',3.6)
 done()
 page(19,'Assembly sections','AS SHOWN','1','TRANSVERSE CUTS    /    STATIC REFERENCE')
 heading(254,'Assembly interfaces','HATCHED AREAS    /    SECTIONED MATERIAL')
 section(c,'body',112,164,2,gap=1,style=.5)
 sectionLabel(112,90,'TRANSVERSE AT SEAT    /    2:1')
 c.saveState();p=c.beginPath();p.rect(245,106,155,126);c.clipPath(p,stroke=0)
 section(c,'wheel',310,163,5,gap=1,style=.55);c.restoreState()
 sectionLabel(320,90,'LOCAL SECTION AT AXLE    /    5:1')
 for i,(a,b) in enumerate([('Rail head 64 wide. Hook opening 66. Side clearance 1 each.','Ø3 axle inside Ø3.3 roller bore. Radial clearance 0.15 nominal.'),('Outer lane centres 46 apart. Middle lane at beam centre.','Axle pitch 73.5 across beam. Roller Ø9 leaves 0.25 each side.'),('Air gap shown at 1 for illustration. Verify all four corners.','Axial play 0.20 total. Spin wheel with screw stationary.')]):
  txt(21,74-i*10,a,3.7);txt(230,74-i*10,b,3.7)
 done()
 # Proposed functional limits are measured after cooling and finishing.
 page(20,'Fit and tolerance schedule','NTS','1 SET','INSPECTION    /    ALL LIMITS IN mm')
 heading(253,'Functional limits','PROPOSED INSPECTION PLAN    /    NOT PRODUCTION QUALIFIED')
 for x,s in [(18,'SHEET'),(53,'FEATURE'),(147,'REQUIRED SIZE OR LIMIT'),(257,'CHECK AFTER PRINTING')]:txt(x,234,s,3.6,'B',accent)
 for i,(ref,name,spec,test) in enumerate([
 ('001 / 002','Shell to four deck keys','0.15–0.55 local free gap per face','All four seat together. Shell lifts without a tool.'),
 ('003 / 004','Door thickness  /  clear channel','3.20 ±0.10   /   3.60 ±0.10','Check both sides through 20 travel with shell fitted.'),
 ('003 / 005','Deck through holes  /  matching error','Ø2.50 ±0.10   /   0.15 MAX radial','M2 shank clears all four. Pilot flats 1.70 ±0.05.'),
 ('005','Inside wall to shoe midplane','33.00 ±0.10 each side','Keep parallel along the entire guide.'),
 ('005','Axle centre to shoe midplane','36.75 ±0.05 each side','Check at wheel height. Screw must stay square.'),
 ('005 / 011','Magnet bed or tunnel, width × depth','13.40 ±0.10 × 3.40 ±0.10','Use actual strips no wider than 13.00 or thicker than 3.15.'),
 ('005 / 011','Barrier thickness  /  lane pitch','1.20 ±0.10   /   23.00 ±0.10','No breaks. Both magnetic arrays must line up.'),
 ('006–008','Bore  /  nylon screw major diameter','Ø3.30 +0.05/−0.00   /   Ø2.80–3.00','Check bore after clearing. Measure each axle.'),
 ('006–008','Wheel OD  /  end play','As shown ±0.05   /   0.20 ±0.05','Free spin. Screw head retains wheel without clamping.'),
 ('009 / 003','Rider base  /  seat pocket','Ø8.90 ±0.10   /   Ø9.70 ±0.10','Seat fully. Remove by hand.'),
 ('010 / 003','Basket  /  well, both plan dimensions','±0.15 each size','Well 19.40 × 17.40 nominal. Remove by hand.'),
 ('011','Rail head width  /  installed joint step','64.00 ±0.10   /   0.10 MAX','Check both edges and top with a straightedge.'),
 ('012–016','Board pilot sizes  /  transfer position','Ø2.50 ±0.10   /   0.20 MAX radial','Transfer from actual parts. Check screw engagement.'),
 ('013 / 014','M4 pivot bores, base  /  arm','Ø4.50 ±0.10   /   Ø4.60 ±0.10','Maintain free swing without rocking.'),
 ('013 / 014','Pin holes  /  relative centre mismatch','Ø4.80 ±0.10   /   0.25 MAX radial','Insert lock pin by hand at both positions.'),
 ('015 / 016','Buffer gap to actual beam end','1.00 ±0.50 each end','No exposed tunnel exit. Check stop engagement.'),
 ('017','Board clearance holes','Ø4.00 +0.20/−0.00','Use flat board. Seat heads flush underneath.'),
 ('018','Magnet cut lengths','Car ±0.25   /   track ±0.50','Lay flat. Centre both test and full length sets.')]):
  y=223-i*9.25
  if not i%2:rect(15,y-2.6,401,8.7,'EAF3FA',True)
  for x,t,w in [(18,ref,31),(53,name,90),(147,spec,105),(257,test,155)]:txt(x,y,t,3.4,'B' if x==18 else 'R',limit=w)
 txt(18,50,'Limits override general tolerances. Inspect mating features together. Do not force an out-of-limit assembly. See OE-021 for clearance calculations.',3.6,'B',blue)
 done()
 page(21,'Worst-case fit checks','NTS','1 SET','DESIGN STUDY    /    VERIFY ON THE SHORT TRACK')
 heading(253,'How the clearances add up','FINISHED PARTS    /    USE OE-020 LIMITS')
 for i,(title,eq,ex) in enumerate([
 ('01     Wheel to axle','(3.30 − 3.00) ÷ 2 = 0.15 MIN','Maximum radial play is (3.35 − 2.80) ÷ 2 = 0.275. Verify end play separately.'),
 ('02     Centred wheel to straight rail','36.70 − 4.525 − 32.05 = 0.125 MIN','Standard 9 mm wheel, concentric on its axle. The maximum centred gap is 0.375.'),
 ('03     Wall margin after wheel contact','32.90 − (36.80 − 4.475 + 0.275) = 0.30 MIN','Standard wheel, flat rail. The axle can shift inside the bore until the wheel bears on it.'),
 ('04     Loose and close alternatives','Ø8.7 gives 0.15 wall margin. Ø9.2 gives 0.40.','Close wheels leave only 0.025 minimum centred gap. Check full travel. Prefer the standard set.'),
 ('05     Sliding doors','3.50 − 3.30 = 0.20 MIN total play','At the loose limit, 3.70 − 3.10 = 0.60. Test both doors with the cover seated.'),
 ('06     Strip fit','13.30 − 13.00 = 0.30 MIN width allowance','3.30 − 3.15 = 0.15 minimum depth allowance. Confirm all strips slide freely and lie flat.'),
 ('07     Levitation is a separate test','0.5–3.5 operating gap. Corner spread 0.5 MAX.','Check at least 1.0 above both hooks. For the 250 g challenge require 1.0 minimum air gap.')]):
  y=229-25*i
  txt(18,y,title,4,'B',blue);txt(18,y-9,eq,3.85,'B',limit=183)
  for j,t in enumerate(simpleSplit(ex,'R',3.7,190)):txt(211,y-2-j*5,t,3.7)
  line(18,y-15,414,y-15,.2,light)
 txt(18,46,'Ideal straight, square parts only. Warp, wear, yaw and joint steps consume margin. Verify wheel-first contact at every joint. No guaranteed lift.',3.4,'B',accent)
 done()


if __name__=='__main__':
 index()
 for i,args in enumerate(parts,1):part(i,*args)
 extras()
 # Verify the printed fit table against the OD of each interchangeable wheel.
 for key,nominal,minimum in [('roller',.25,.30),('roller-loose',.40,.15),('roller-close',.15,.40)]:
  radius=cad(key).bounding_box()[3]
  assert abs(36.75-radius-cad('track').bounding_box()[4]-nominal)<1e-5
  assert abs(32.90-(36.80-(radius-.025)+(3.35-2.80)/2)-minimum)<1e-5
 assert abs((3.50-3.30)-.2)<1e-6
 assert 3.40-.1>3.15 and 13.40-.1>13
 c.save()
 import pymupdf
 doc=pymupdf.open(out)
 doc[5].get_pixmap(clip=pymupdf.Rect(11*mm,12*mm,275*mm,226*mm),matrix=pymupdf.Matrix(2,2)).save("art/views.png")
