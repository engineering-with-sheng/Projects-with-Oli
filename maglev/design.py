"""Millimetres. Origin at loop centre. Station faces the negative Y axis."""
from manifold3d import Manifold as M
import trimesh
from pathlib import Path
from math import degrees
out=Path(__file__).parent
def box(x,y,z,l,w,h):
    return M.cube((l,w,h)).translate((x,y,z))
def bore(x,y,r,h=40):
    return M.cylinder(h,r,quality=48).translate((x,y,-1))
def arc(r,s,a,b,z,h):
    return box(r,0,0,s-r,h,1).slice(.5).revolve(72,degrees(b-a)).rotate((0,0,degrees(a)-90)).translate((0,0,z))
def save(name,m):
    mesh=m.to_mesh()
    t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
    assert t.is_volume and t.body_count==1
    print(name,t.extents.round(2),round(t.volume*.00124,1),'g solid PLA')
    t.export(out/(name+'.stl'))

from math import pi
def segment(r,s,h):
    return arc(r,s,-pi/12,pi/12,0,h)
track=segment(215.4,264.6,1.6)
for r in (215.4,263):
    track+=segment(r,r+1.6,18.6)
for r in (232,246.8):
    track+=segment(r,r+1.2,2.6)
save('track',track)
a=.225
car=arc(217.8,262.2,-a,a,0,1.2)
for r in (217.8,261):
    wall=arc(r,r+1.2,-a,a,0,18)
    for i in range(-4,5):
        wall-=box(-3.4,-r-3,7,6.8,5,8).rotate((0,0,i*.044*180/pi))
    car+=wall
for t in (-a,a-.0056):
    car+=arc(217.8,262.2,t,t+.0056,0,18)
save('oliver-express',car)
# Hollow underside. Flip deck onto its top for printing.
deck=arc(266,316,-.55,-.1,0,16)-arc(268,314,-.542,-.108,-1,15)
save('platform',deck.rotate((180,0,0)).translate((0,0,16)))
# Base underside has clearance for a recessed M4 nut.
base=box(-25,-25,0,50,50,20)-bore(0,0,2.25)-bore(0,0,5,5.5)
arm=box(-5,-48,0,10,120,6)+box(-9,-48,0,18,22,6)
arm-=bore(0,0,2.3)
arm-=bore(0,-18,2.4)
for x,y in [(0,-18),(-18,0)]:
    base-=bore(x,y,2.4)
save('pivot',base)
save('lever',arm)

# Actual-size top views for aligning the magnetic tiles.
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297"><g font-family="Arial" font-size="5" fill="#19324d">']
for y,n,name in [(85,5,'Track section'),(187,4,'Car underside')]:
    svg.append(f'<text x="25" y="{y-64}">{name} / inner rail above</text>')
    for r,w in [(225,22),(255,25)]:
        for i in range(n):
            angle=6*(i-(n-1)/2)
            svg.append(f'<rect transform="rotate({angle} 105 {y-240})" x="{105-w/2}" y="{y-240+r-6.35}" width="{w}" height="12.7" fill="#ffda95" stroke="#19324d" stroke-width=".2"/>')
    svg.append(f'<path d="M105 {y-30}v60" stroke="#19324d" stroke-width=".2" stroke-dasharray="1 1"/>')
svg.append('<path d="M25 240h50" stroke="black"/><text x="25" y="250">50 mm / print at 100%</text></g></svg>')
(out/'template.svg').write_text(''.join(svg))
