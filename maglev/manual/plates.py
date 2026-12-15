"""PDF figure annotations. Image positions are camera projections in labels.json."""
from pathlib import Path
import json
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
from sections import section
credit='Design by Sheng Qi and Oliver'
notice='For educational purposes only. Not for use on a real engineering project.'
labels=json.loads(Path('art/labels.json').read_text())
def label(c,x,y,s,f=12,fill='#153751'):
 w=stringWidth(s,'B',f)+14
 c.setFillColor(HexColor(fill));c.roundRect(x,y,w,f+7,4,fill=1,stroke=0)
 c.setFillColor(HexColor('#ffffff'));c.setFont('B',f);c.drawString(x+7,y+5,s)
def plate(c,name,x,y,w,anno=True):
 h=w*2/3
 c.drawImage('art/'+name+'.png',x,y,w,h)
 if not anno:return
 notes=[]
 size=max(10,min(13,w/34))
 for text,l,b,u,v in labels.get(name,[]):
  length=stringWidth(text,'B',size)+14
  a=x+min(w-length,l*w);z=y+min(h-size-7,b*h)
  p=x+u*w;q=y+v*h
  ax=a+length/2;ay=z+size/2+3
  for k,th in [('#ffffff',3.4),('#143A54',1.25)]:
   c.setLineWidth(th);c.setStrokeColor(HexColor(k));c.line(ax,ay,p,q)
  c.setFillColor(HexColor('#F49819'));c.setStrokeColor(HexColor('#ffffff'));c.circle(p,q,3.3,fill=1)
  notes.append((a,z,text))
 for a,z,text in notes:label(c,a,z,text,size)
def local(c,k,x,y,w,h,cx,cy,scale,gap=2):
 c.saveState();p=c.beginPath();p.rect(x,y,w,h);c.clipPath(p,stroke=0)
 section(c,k,cx,cy,scale,gap)
 c.restoreState()
