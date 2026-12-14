"""Oliver Express. All geometry in mm. Run with Python, numpy, trimesh, manifold3d."""
from manifold3d import Manifold as M
import numpy as np
import trimesh
from pathlib import Path
out=Path(__file__).parent
def box(x,y,z,l,w,h):
    return M.cube((l,w,h)).translate((x,y,z))
def bore(x,y,r,h=50):
    return M.cylinder(h,r,quality=48).translate((x,y,-1))
def save(name,m):
    mesh=m.to_mesh()
    t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
    assert t.is_volume and t.body_count==1
    bad=(t.face_normals[:,2]<-.708)&(t.triangles_center[:,2]>.001)
    assert t.area_faces[bad].sum()<.001 and abs(t.bounds[0,2])<.001, name
    print(name,t.extents.round(2),round(t.volume*.00124,1),'g solid PLA')
    t.export(out/(name+'.stl'))

# Print monorail upside down. Continuous faces at y = +/-23.
track=box(-75,-32,14,150,64,4)+box(-75,-18,0,150,36,15)
save('track',track.rotate((180,0,0)).translate((0,0,18)))
# z=0 is the underside of the carrier. Print with cabin mounting surface down.
frame=box(-87,-14,0,174,28,1.6)+box(-72,-34.2,0,144,68.4,1.6)
for s in [-1,1]:
    frame+=M.batch_hull([box(s*71-1,-34.2,0,2,68.4,1.6),box(s*86-1,-14,0,2,28,1.6)])
    frame+=box(-72,32.6 if s>0 else -34.2,-17,144,1.6,18)
for x in (-52,-24,4,32):
    frame-=box(x,-11,-1,20,22,4)
for x in (-78,78):
    frame-=box(x-2.85,-3.35,-1,5.7,6.7,4)
save('frame',frame.rotate((180,0,0)).translate((0,0,1.6)))
save('keeper',box(0,0,0,144,9,2))
# Seven outer panels and two removable keys. Both ends use identical STLs.
from math import atan2,degrees
def rim(w,y,z,depth,h,inw,inz,inh):
    return box(-w/2,y,z,w,depth,h)-box(-inw/2,y-1,inz,inw,depth+2,inh)
def hull(points):
    return M.hull_points(np.array(points,dtype=float))
wall=rim(100,32,1.6,1.6,24,24,4.6,18)
for side in (-1,1):
    for x in (31,40.5):
        pane=M.batch_hull([box(x,31,11,8,4,8),box(x+1.5,31,9.5,5,4,11)])
        wall-=pane if side>0 else pane.mirror((1,0,0))
    for z in (4,6.4):
        wall+=box(30 if side>0 else -49,33.4,z,19,.9,1)
save('wall',wall.translate((0,-32,0)).rotate((90,0,0)))
roof=box(-50,-33.6,25.6,100,67.2,1.6)
for x in (-34,34):
    for dx in range(-8,9,4):
        roof-=box(x+dx-1,-10,25,2,20,4)
for y in (-27,-23,23,27):
    roof+=M.batch_hull([box(-47,y-1,27,94,2,.2),box(-38,y-.6,28,76,1.2,.6)])
roof+=M.batch_hull([box(-21,-10,27,42,20,.2),box(-17,-8,28.8,34,16,.4)])
save('roof',roof.translate((0,0,-25.6)))
# Vertical cheek walls and open-topped floor. No ceiling to bridge.
def wedge(inset):
    return hull([(x,sign*(w-inset),z) for x,w,h in [(50,33.6,25.6),(87,14,8.6)]
                 for sign in (-1,1) for z in (1.6,h)])
nose=wedge(0)-(hull([(x,sign*(33.6-(x-50)*19.6/37-1.9),z)
                     for x in (49,85.4) for sign in (-1,1) for z in (0,30)]))
nose+=wedge(0)^box(56,-35,1.6,31,70,1.4)
nose-=box(75.3,-3.2,0,5.4,6.4,5)
save('nose',nose.translate((-50,0,-1.6)))
key=box(74,-4.5,3,8,9,1.2)+box(75.5,-3,.2,5,6,3)
save('key',key.translate((-78,0,-4.2)).rotate((180,0,0)))
angle=degrees(atan2(17,37))
# Clip the roof of the cab between two parallel planes, then lay it flat.
lid=box(-1,-36,0,46,72,1.6).rotate((0,angle,0)).translate((50,0,25.6))
lid=lid ^ hull([(x,sign*w,z) for x,w in ((50,33.6),(87,14))
                 for sign in (-1,1) for z in (0,30)])
flat=lid.translate((-50,0,-25.6)).rotate((0,-angle,0))
for side in (-1,1):
    pane=hull([(x,side*y,z) for x,y in [(5,1.6),(5,23),(24,13),(26,1.6)] for z in (-1,3)])
    flat-=pane
    for x in (30,33,36):
        flat-=box(x,3 if side>0 else -12,-1,1.5,9,4)
    flat+=box(3,25 if side>0 else -28,1.4,5,3,.8)
save('windshield',flat)
lid=flat.rotate((0,angle,0)).translate((50,0,25.6))
shell=roof
for turn in (0,180):
    for panel in (wall,nose,key,lid):
        part=panel.rotate((0,0,turn))
        assert (shell ^ part).volume()<1e-5
        shell+=part
# Sliding doors sandwich between a spacer and a narrow, overlapping cover.
spacer=rim(58,33.6,1.6,2,24,54,3.6,20)
cover=rim(58,35.6,1.6,1.2,24,54,5.4,16.4)
door=box(0,33.95,3.9,13,1.3,19.4)-box(2,33,12,9,4,8)
door+=box(2,35,7,1.6,2.5,4)
for z in (6,8,10):
    door+=box(6,35,z,5,0.7,.8)
for name,m,y in [('spacer',spacer,33.6),('bezel',cover,35.6),('door',door,33.95)]:
    save(name,m.translate((0,-y,0)).rotate((90,0,0)))
save('door-mirror',door.mirror((1,0,0)).translate((0,-33.95,0)).rotate((90,0,0)))
for i in range(29):
    for side in (-1,1):
        panel=door.translate((i*.5,0,0))
        if side<0: panel=panel.mirror((1,0,0))
        assert (panel ^ (spacer+cover+shell)).volume()<1e-6
# Four bucket seats. Removable peg-free riders register by a round foot.
def cyl(x,y,z,h,r):
    return M.cylinder(h,r,quality=40).translate((x,y,z))
cabin=box(-55,-21,0,110,42,1.2)
for x in (-20,20):
    for y in (-12,12):
        chair=box(x-6,y-6,1,12,12,3.2)-cyl(x,y,2.4,4,4.45)
        chair+=box(x-6 if x<0 else x+4.8,y-6,4,1.2,12,9)
        for dy in (-6,4.8):
            chair+=box(x-6,y+dy,4,12,1.2,3)
        rest=x-6 if x<0 else x+4.8
        chair+=box(rest,y-4,12.8,1.2,8,2.4)
        chair-=box(rest-1,y-1.5,12.5,4,3,4)
        cabin+=chair
# Raised tread strips at both vestibules
for side in (-1,1):
    for j in range(5):
        cabin+=box(-10,side*(10+2.4*j)-.5,1.1,20,1,.5)
    cabin+=box(-29,side*5-.5,1.1,58,1,.5)
for x in (-43,43):
    cabin+=box(x-11,-12,1,22,24,4)-box(x-9.6,-10.6,0,19.2,21.2,6)
# Ribbed, open cargo baskets with hand holes.
crate=box(-9,-10,0,18,20,11)-box(-7.8,-8.8,1.2,15.6,17.6,11)
crate-=box(-4,-12,6,8,24,7)
for y in (-6,0,6):
    crate-=box(-11,y-1.5,3,22,3,10)
person=cyl(0,0,0,2,4)+cyl(0,0,1.8,7,3)
person+=M.cylinder(2,2,3.25,quality=32).translate((0,0,8))
person+=M.sphere(3.25,quality=32).translate((0,0,10))
for x in (-3,3):
    person+=cyl(x,0,2,5.5,1)
for name,m in [('cabin',cabin),('passenger',person),('crate',crate)]:
    save(name,m)
loaded=cabin
for x in (-43,43):
    loaded+=crate.translate((x,0,1.2))
for x in (-20,20):
    for y in (-12,12):
        loaded+=person.translate((x,y,2.4))
loaded=loaded.translate((0,0,1.6))
assert (loaded ^ shell).volume()<1e-6
for turn in (0,180):
    shellCassette=(spacer+cover).rotate((0,0,turn))
    assert (shellCassette ^ shell).volume()<1e-5

# Sturdy overhead gates and independent backup stops.
base=box(-25,-25,0,50,50,28)-bore(0,0,2.25)-bore(0,0,5,6)
base-=M.cylinder(3,5,2.25,quality=48).translate((0,0,5))
for x,y in [(0,-18),(-18,0),(18,0)]:
    base-=bore(x,y,2.4)
save('pivot',base)
arm=box(-5,-48,0,10,120,8)+box(-9,-48,0,18,22,8)
save('lever',arm-bore(0,0,2.3)-bore(0,-18,2.4))
save('buffer',box(0,0,0,24,24,3)+box(0,0,0,4,24,42))
save('platform',box(0,0,0,130,48,25)-box(2,2,2,126,44,25))

# Assembly checks with the car centred at its nominal floating height.
assert (frame ^ shell).volume()<1e-5
assembled=frame+shell+loaded
for rot in (0,180):
    doors=door+door.mirror((1,0,0))
    assembled+=(spacer+cover+doors).rotate((0,0,rot))
for y in (-34.2,25.2):
    assembled+=box(-72,y,-19,144,9,2)
for side in [-1,1]:
    fixed=base.translate((264*side,-64,0))
    fixed+=box(-237,-87,0,130,48,25)
    fixed+=box(301 if side==1 else -325,5,0,24,24,42)
    fixed+=box(-300,-32,14,600,64,4)
    fixed+=box(-300,-18,0,600,36,14)
    parked=assembled.translate((172*side,0,28.24))
    for deg in range(91):
        moving=arm.rotate((0,0,-side*deg)).translate((264*side,-64,28))
        assert (moving ^ fixed).volume()<1e-5
        assert (moving ^ parked).volume()<1e-5
    for gap in (0,4.24,7):
        car=assembled.translate((214*side,0,24+gap))
        assert (car ^ fixed).volume()<1e-5
        assert (car ^ moving).volume()<1e-5
        assert (car.translate((side,0,0)) ^ fixed).volume()>0
        closed=arm.translate((264*side,-64,28))
        assert (car.translate((-41*side,0,0)) ^ closed).volume()>0
print('Both lever sweeps, buffers and gate engagement passed')
