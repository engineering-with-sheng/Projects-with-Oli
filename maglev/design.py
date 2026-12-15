"""Single shell shuttle. All dimensions are millimetres."""
from pathlib import Path
import sys
import numpy as np
import trimesh
from manifold3d import Manifold as M
sharp='--sharp' in sys.argv
out=Path(__file__).parent / ('sharp' if sharp else '')
out.mkdir(exist_ok=True)
def box(x,y,z,l,w,h):
    return M.cube((l,w,h)).translate((x,y,z))
def bore(x,y,r,h=50):
    return M.cylinder(h,r,quality=48).translate((x,y,-1))
def hole(x,y,r):
    return bore(x,y,r,100).translate((0,0,-40))
def hull(pts):return M.hull_points(np.array(pts,dtype=float))
def save(name,m):
    if sharp and name!='shell':return
    mesh=m.to_mesh()
    t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
    assert t.is_volume and t.body_count==1,name
    bad=(t.face_normals[:,2]<-.708)&(t.triangles_center[:,2]>.001)
    print(name,t.extents.round(1),'solid grams',round(t.volume*.00124,1),'overhang',round(t.area_faces[bad].sum(),4))
    if t.area_faces[bad].sum()>.001: print(t.triangles_center[bad][:4])
    assert t.area_faces[bad].sum()<.001 and abs(t.bounds[0,2])<.001,name
    t.export(out/(name+'.stl'))
def endprint(m,L):
    return m.rotate((0,-90,0)).translate((0,0,L/2))
def diamond(x,y,r):
    return box(-r,-r,-50,2*r,2*r,100).rotate((0,0,45)).translate((x,y,0))
# The beam prints vertically. Its two lengthwise channels need no ceilings.
track=box(-75,-32,14,150,64,8.6)+box(-75,-18,0,150,36,15)
for y in (-23,0,23):track-=box(-76,y-6.7,18,152,13.4,3.4)
for x in (-45,45):track-=diamond(x,11.5,1.24)
save('track',endprint(track,150))
# One-piece wraparound shoe with four fastening points and two magnet beds.
shoe=box(-71,-35.4,-4.6,142,70.8,4.6)
# End-mounted printed wheels on nylon M3 screws. Ramp into the central keeper.
for side in (-1,1):
    hook=box(-53,33,-20.8,106,2.8,18)+box(-53,25,-20.8,106,10.8,2.8)
    hook = hook ^ hull([(x,y,z) for x,z in [(-53,0),(53,0),(53,-22),(-31,-22)] for y in (24,36)])
    shoe += hook if side>0 else hook.mirror((0,1,0))
    for x in (-60,60):
        ear=hull([(x+dx,side*y,z) for dx,y in [(-11,34),(-3,41.5),(7,41.5),(10,34)] for z in (-4.6,0)])
        shoe+=ear
        shoe-=diamond(x,side*36.75,1.16)
for y in (-23,0,23):
    # The far end of each open pocket ramps up at 45 degrees.
    shoe-=hull([(x,yy,z) for x,z in ([(-68,-3.4),(65,-3.4),(69.4,1),(-68,1)] if y else [(-36,-3.4),(35,-3.4),(39.4,1),(-36,1)]) for yy in (y-6.7,y+6.7)])
for side in (-1,1):
    for x in (-52,52):
        shoe-=diamond(x,side*13.4,.85)
        assert (shoe^hole(x,side*13.4,.8)).volume()<1e-6
save('shoe',endprint(shoe,142))
rollers=M()
for radius,name in [(4.5,'roller'),(4.35,'roller-loose'),(4.6,'roller-close')]:
    # Circumscribe the 3.30 mm finished bore so facets never cut into the fit.
    wheel=M.cylinder(8,radius,quality=64)-bore(0,0,1.65/np.cos(np.pi/48))
    save(name,wheel)
    # M3 major-diameter envelope and pan head. Wheel floats 0.20 mm axially.
    axle=M.cylinder(12,1.5,quality=64).translate((0,0,-12.8))
    head=M.cylinder(2.5,3,quality=64).translate((0,0,-15.3))
    for z in (-12.8,-12.7,-12.6):
        for off in (-.15,0,.15):
            assert (wheel.translate((0,off,z))^(axle+head)).volume()<1e-6
    # Include side play on a slightly undersize (2.8 mm) threaded axle.
    max_drift=36.75-radius-32+.25+.01
    assert 1-max_drift>=.3
    for direction in (-1,1):
        assert (shoe.translate((0,direction*max_drift,28.2))^track).volume()<1e-6
    for x in (-60,60):
        for side in (-1,1):
            w=wheel.translate((x,side*36.75,-12.7))
            assert (shoe^head.translate((x,side*36.75,0))).volume()<1e-6
            for dz in (-.1,.1):
                assert (shoe^w.translate((0,.25*side,dz))).volume()<1e-6
            assert (w^shoe).volume()<1e-6
            if name=='roller':rollers+=w
for air in (0,.5,1,2,4.8):
    for drift in (-.25,0,.25):
        assert (((shoe+rollers).translate((0,drift,27.2+air)))^track).volume()<1e-5
assert (shoe^box(-35.5,-6.35,-3.048,70,12.7,3.048)).volume()<1e-6
assert (track^box(-75,-6.35,18,150,12.7,3.048)).volume()<1e-6
# Common deck with permanent seats, cargo sockets, doorways and locating cheeks.
deck=box(-71,-35.5,0,142,71,2.8)
for s in (-1,1):
    deck+=hull([(s*x,y,z) for x,w in [(70,35.5),(87,22)] for y in (-w,w) for z in (0,2.8)])

    # Stops and runners sit behind the doors.
    for x in (-16,38):
        deck+=box(x-1.5,24.5 if s>0 else -31.2,2.7,3,6.7,15)
    for x in (-12,19):
        deck+=box(x,24.8 if s>0 else -27.6,2.7,6,2.8,15)
    for x in (-52,52):deck-=hole(x,13.4*s,1.25)
    for x in (-20,20):
        y=11*s
        seat=box(x-7,y-7,2.7,14,14,4.3)-bore(x,y,4.85).translate((0,0,5.6))
        seat+=box(x-7 if x<0 else x+5,y-7,6.8,2,14,10)
        for j in (-7,5):seat+=box(x-7,y+j,6.8,14,2,3.5)
        deck+=seat
    x=s*42
    deck+=box(x-12,-11,2.7,24,22,5)-box(x-9.7,-8.7,2,19.4,17.4,7)
# Four tapered keys register the lift-off shell under its side windows.
def lug(x,y,c):
    return hull([(x+dx,y+dy,z) for dx,z in [(-4-c,2.5),(-4-c,6.5+c),(-.1,6.5+c),(3.9+c,2.5)] for dy in (-1.5-c,1.5+c)])
for x in (-42,42):
    for y in (-33.25,33.25):deck+=lug(x,y,0)

# One plate per side. The finger slot also serves as a door window.
door=box(-14,28,2.8,30,3.2,20)
door-=M.batch_hull([hole(x,0,3.5).rotate((90,0,0)).translate((0,0,14)) for x in (-8,7)])
save('door',door.translate((0,-28,0)).rotate((90,0,0)))
crate=box(-9,-8,0,18,16,12)-box(-6.8,-5.8,2.2,13.6,11.6,12)
crate-=box(-3,-9,8,6,18,6)
person=bore(0,0,4.45,4).translate((0,0,1))+bore(0,0,3.65,8).translate((0,0,3))
person+=M.sphere(4,quality=32).translate((0,0,11.5))
save('passenger',person);save('crate',crate)
# Elliptic roof shoulders with a smooth longitudinal cubic transition.
def surface(inset):
    pts=[]
    for x in np.linspace(0,87,175):
        u=max(0,(x-47)/40)
        w=34.8-inset-(.36*max(0,x-56) if sharp else .0115*max(0,x-56)**2)
        top=33-inset-(18*u if sharp else 18*u*u*(2-u))
        for end in (-x,x):
            for d in (-1,1):
                pts.append((end,d*w,2.8 if not inset else 1))
                for a in np.linspace(0,np.pi/2,3 if sharp else 16):
                    pts.append((end,d*(w-7+7*np.cos(a)),top-6+6*np.sin(a)))
    return hull(pts)
inside=surface(3)
body=surface(0)-inside
# Recessed grille at each nose. The bulkheads are part of the deck.
for s in (-1,1):
    plug=box(81 if s>0 else -85.3,-18,2.6,4.3,36,8)
    plug=plug.translate((s*1.3,0,0))
    for j in range(-2,3):
        plug-=box(85 if s>0 else -88,j*5-1.1,4.6,3,2.2,10)
    deck+=plug
save('deck',deck)
# Tapered recessed bands leave at least 2.3 mm of the side skin.
for s in (-1,1):
    for x in (-53,18):
        for z in (6,23):
            start=x if z==23 else (-35 if x<0 else 18)
            span=35 if z==23 else 17
            body-=hull([(start+u,y*s,z+dz) for u,dz in [(0,0),(2,-1.4),(span-1.5,-1.4),(span,0),(span-1.5,1.4),(2,1.4)] for y in (34.1,36)])

# Door and panoramic windows finish in printable pointed arches, along +X.
def window(a,b,z,h):
    return hull([(x,y,zz) for x,zz in [(a,z+2),(a+2,z),(b,z),(b+h/2,z+h/2),(b,z+h),(a+2,z+h),(a,z+h-2)] for y in (-43,43)])
body-=window(-11,7,4,17)
for a,b in [(-53,-46),(-37,-30),(22,29),(38,45)]:body-=window(a,b,10,10)
for s in (-1,1):
    for y in (-1,1):
        body-=hull([(s*x,y*yy,z) for x,yy in [(47,9.5),(54.6,2),(54.6,17),(62,17),(69.6,9.5),(62,2)] for z in (9,40)])
for x in (-38,27):
    for y in (-11,-5.5,0,5.5,11):body-=hull([(x+dx,y+dy,z) for dx,dy in [(0,-1.3),(9,-1.3),(10.3,0),(9,1.3),(0,1.3)] for z in (23,38)])
for x in (-42,42):
    for y in (-33.25,33.25):body-=lug(x,y,.35)
save('shell',endprint(body,174))
if not sharp:
    # Display copy for the web pages, within 0.1 mm of the print. Never print this one.
    light=endprint(body,174).simplify(.1).to_mesh()
    light=trimesh.Trimesh(light.vert_properties[:,:3],light.tri_verts)
    assert light.is_volume and light.body_count==1
    light.export(Path(__file__).parent/'../robot-sim/maglev/shell-view.stl')
for dz in (.5,2,4,8,12,20):
    assert (body.translate((0,0,dz))^deck).volume()<1e-5
assert (body^deck).volume()<1e-5
solid=body+deck
for sign in (-1,1):
    for i in range(21):
        leaf=door.translate((i,0,0))
        if sign<0:leaf=leaf.mirror((0,1,0))
        assert (solid^leaf).volume()<1e-5
    assert (shoe^box(-67.5,sign*23-6.35,-3.048,132,12.7,3.048)).volume()<1e-5
    assert (track^box(-75,sign*23-6.35,18,150,12.7,3.048)).volume()<1e-5
for x in (-42,42):
    assert (solid^crate.translate((x,0,2.8))).volume()<1e-5
for x in (-20,20):
    for y in (-11,11):
        assert (solid^person.translate((x,y,4.6))).volume()<1e-5
assembled=body+deck+shoe+rollers
# Sturdy overhead gates and independent backup stops.
base=box(-25,-25,0,50,50,28)-bore(0,0,2.25)-bore(0,0,5,6)
base-=M.cylinder(3,5,2.25,quality=48).translate((0,0,5))
for x,y in [(0,-18),(-18,0),(18,0)]:
    base-=bore(x,y,2.4)
for x in (-15,15):base-=hole(x,12,1.25)
save('pivot',base)
arm=box(-5,-54,0,10,126,8)+box(-9,-54,0,18,28,8)
save('lever',arm-bore(0,0,2.3)-bore(0,-18,2.4))
stop=box(0,0,0,24,24,9)+box(0,0,0,4,24,42)
deck=box(0,0,0,130,48,25)-box(2,2,2,126,44,25)
for y in (6,18):stop-=hole(14,y,1.25)
for x in (15,115):
    deck+=box(x-5,19,0,10,10,25)
    deck-=hole(x,24,1.25)
stop+=box(0,-36,0,4,63,22.6)
save('buffer',stop)
save('buffer-left',stop.mirror((1,0,0)))
save('platform',deck)

for side in [-1,1]:
    fixed=base.translate((264*side,-69,0))
    fixed+=box(-237,-93,0,130,48,25)
    bumper=(stop if side==1 else stop.mirror((1,0,0))).translate((301*side,5,0))
    for y in (-23,0,23):
        opening=box(301 if side==1 else -302,y-6.7,18,1,13.4,3.4)
        assert (opening-bumper).volume()<1e-5
    fixed+=bumper
    fixed+=box(-300,-32,14,600,64,8.6)
    fixed+=box(-300,-18,0,600,36,14)
    parked=assembled.translate((172*side,0,28.24))
    for deg in range(91):
        moving=arm.rotate((0,0,-side*deg)).translate((264*side,-69,28))
        assert (moving ^ fixed).volume()<1e-5
        assert (moving ^ parked).volume()<1e-5
    for gap in (2,4,6):
        car=assembled.translate((214*side,0,25.2+gap))
        assert (car ^ fixed).volume()<1e-5
        assert (car ^ moving).volume()<1e-5
        assert (car.translate((side,0,0)) ^ fixed).volume()>0
        closed=arm.translate((264*side,-69,28))
        assert (car.translate((-41*side,0,0)) ^ closed).volume()>0
print('Both lever sweeps, buffers and gate engagement passed')
