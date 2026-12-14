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
for x in (-52,-20,12,44):
    frame-=box(x,-11,-1,20,22,4)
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
assembled=frame+shell
for y in (-34.2,25.2):
    assembled+=box(-72,y,-19,144,9,2)
for side in [-1,1]:
    fixed=base.translate((264*side,-61,0))
    fixed+=box(-237,-87,0,130,48,25)
    fixed+=box(301 if side==1 else -325,5,0,24,24,42)
    fixed+=box(-300,-32,14,600,64,4)
    fixed+=box(-300,-18,0,600,36,14)
    parked=assembled.translate((172*side,0,28.24))
    for deg in range(91):
        moving=arm.rotate((0,0,-side*deg)).translate((264*side,-61,28))
        assert (moving ^ fixed).volume()<1e-5
        assert (moving ^ parked).volume()<1e-5
    for gap in (0,4.24,7):
        car=assembled.translate((214*side,0,24+gap))
        assert (car ^ fixed).volume()<1e-5
        assert (car ^ moving).volume()<1e-5
        assert (car.translate((side,0,0)) ^ fixed).volume()>0
        closed=arm.translate((264*side,-61,28))
        assert (car.translate((-41*side,0,0)) ^ closed).volume()>0
print('Both lever sweeps, buffers and gate engagement passed')
