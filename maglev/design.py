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
# Double-ended shell. Loft rounded sections and hollow out the underside.
# Print each half resting on the centre plane.
def skin(inset):
    parts=[]
    for x,w,h in [(0,33.5,31),(22,33.4,30.6),(38,32.9,29),(50,32,26),
                  (61,30,21),(70,27,16),(77,23,12),(83,18,9),(87,13,7.8)]:
        for sign in (-1,1):
            xx=sign*x*(1-inset/87)
            for theta in np.linspace(0,np.pi/2,15):
                y=(w-inset)*np.cos(theta)**.76
                z=1.6+(h-inset)*np.sin(theta)**.9
                for side in (-1,1):
                    parts.append((xx,side*y,z))
            parts.extend([(xx,w-inset,1.6-inset),(xx,inset-w,1.6-inset)])
    return M.hull_points(np.array(parts))
shell=skin(0)-skin(1.2)
# Reinforce shell tips where the padded gates meet them.
for x in (-87,85):
    shell+=box(x,-10,1.6,2,20,7.2)
# Hollow door vestibules blend into both sides of the curved shell.
# Positive Y cassette, mirrored by rotation at the other side.
def rim(w,y,z,depth,h,inw,inz,inh):
    return box(-w/2,y,z,w,depth,h)-box(-inw/2,y-1,inz,inw,depth+2,inh)
for turn in (0,180):
    # Only retain the part of the surround outside the hollow interior
    fairing=rim(58,16,1.6,17.6,24,54,3.6,20)-skin(1.2)
    shell+=fairing.rotate((0,0,turn))
    shell+=box(-29,32.4,1.6,58,1.2,24).rotate((0,0,turn))
    shell-=box(-12,15,4.6,24,25,18).rotate((0,0,turn))
    # Cut real cabin windows, a split wraparound windshield and nose grilles.
    for x in (32,44,56):
        pane=M.batch_hull([box(x,8,10,10,32,5),box(x+1.5,8,8.5,7,32,8)])
        shell-=pane.rotate((0,0,turn))
        shell-=pane.mirror((0,1,0)).rotate((0,0,turn))
    for y in (-14,1.5):
        shell-=box(55,y,10,18,12.5,30).rotate((0,0,turn))
    for y in (-9,3):
        shell-=box(82,y,4.5,6,6,2).rotate((0,0,turn))
    for j in range(5):
        shell-=box(31+3.2*j,-9,25,1.6,18,12).rotate((0,0,turn))
# Registration tongues under the cab tips locate the removable shell.
outer=skin(0)
for x in (-78,78):
    tab=box(x-2.5,-3,.2,5,6,14)
    shell+=(tab ^ outer)+box(x-2.5,-3,.2,5,6,2)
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
        chair-=box(rest-1,y-3,10,4,6,1.6)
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
crate-=box(-4,-12,6,8,24,3)
for y in (-6,0,6):
    crate-=box(-11,y-1.5,3,22,3,5)
person=cyl(0,0,0,2,4)+cyl(0,0,1.8,7,3)
person+=M.sphere(3.25,quality=24).translate((0,0,11))
for x in (-3.1,3.1):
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

for name,sign in [('port',1),('starboard',-1)]:
    half=shell ^ box(-90,0 if sign>0 else -40,0,180,40,40)
    save(name,half.rotate((sign*90,0,0)))
# Sturdy overhead gates and independent backup stops.
base=box(-25,-25,0,50,50,28)-bore(0,0,2.25)-bore(0,0,5,6)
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
