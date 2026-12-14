"""Oliver Express. All geometry in mm. Run with Python, numpy, trimesh, manifold3d."""
from manifold3d import Manifold as M
import numpy as np
import trimesh
from pathlib import Path
import sys
sharp='--sharp' in sys.argv
out=Path(__file__).parent
if sharp:
    out=out/'sharp'
    out.mkdir(exist_ok=True)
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
    if sharp and name not in ('wall','frame','roof','nose','windshield'): return
    t.export(out/(name+'.stl'))

# Every pilot runs through or opens at the build plate. All lengths in mm.
def hole(x,y,r=.85):
    return bore(x,y,r,100).translate((0,0,-45))
def alongY(x,z,r):
    return hole(x,0,r).rotate((90,0,0)).translate((0,0,z))
coupon=box(-14,-9,0,28,18,8)
for x in (-10,10):
    coupon-=hole(x,0)
coupon-=box(-6,-6.6,-1,12,13.2,10)
save('gauge',coupon)
# Rail cover. Four pieces. Outer pair have one closed end each.
for end in (0,1):
    cap=box(-74.9,-31.6,0,149.8,63.2,.6)
    for side in [-1,1]:
        for d,w in [(9,7.4),(29.6,2)]:
            cap+=box(-74.9,d if side>0 else -d-w,0,149.8,w,4)
        if end:cap+=box(73.4,16 if side>0 else -30,0,1.5,14,4)
        for x in (-52,0,52):cap-=hole(x,11.6*side,1.2)
    save(['cap','cap-end'][end],cap)
    if end==1: endcover=cap
tray=box(-29.5,-8.2,0,59,16.4,4)-box(-24.3,-6.6,.6,48.6,13.2,4)
for x in (-27,27):tray-=hole(x,0)
save('pad',tray)
# Print monorail upside down. Continuous faces at y = +/-23.
track=box(-75,-32,14,150,64,4)+box(-75,-18,0,150,36,15)
for x in (-45,45):track-=hole(x,0,1.25)
for x in (-52,0,52):
    for y in (-11.6,11.6): track-=hole(x,y)
save('track',track.rotate((180,0,0)).translate((0,0,18)))
# z=0 is the underside of the carrier. Print with cabin mounting surface down.
# Cubic Bezier plan. Horizontal tangent at the cab joint, vertical at the tip.
def bezier(points,n=48):
    t=np.linspace(0,1,n+1)[:,None]
    return np.hstack(((1-t)**3,3*(1-t)**2*t,3*(1-t)*t*t,t**3))@np.array(points)
profile=bezier([(50,33.6),(70,33.6),(87,22),(87,11)])
if sharp: profile=np.array([(50,33.6),(60,32),(87,14)])
def plan(inset,z,h):
    return M.hull_points(np.array([(x,side*(w-inset),level) for x,w in profile
              for side in (-1,1) for level in (z,z+h)]))
frame=box(-60,-34.2,0,120,68.4,1.6)
for s in [-1,1]:
    frame+=plan(0,0,1.6).rotate((0,0,90-90*s))
    frame+=box(-60,32.6 if s>0 else -34.2,-17,120,1.6,18)
for x in (-44,-14,16):
    frame-=box(x,-5,-1,28,10,4)
for sign in (-1,1):
    for x in (-77,77):frame-=hole(x,sign*8,1.2)
    for x in (-61,-7,7,61):frame-=hole(x,sign*23,1.2)
    for x in (-57,0,57):
        frame+=box(x-3,32.6 if sign>0 else -36.8,-17,6,4.2,18.6)
        frame-=hole(x,sign*34.7)
save('frame',frame.rotate((180,0,0)).translate((0,0,1.6)))
shoe=box(0,0,0,120,11.6,2)
for x in (3,60,117):shoe-=hole(x,9.5,1.2)
save('keeper',shoe)
# Seven screw-fastened outer panels. Both ends use identical STLs.
from math import atan2,degrees
def rim(w,y,z,depth,h,inw,inz,inh):
    return box(-w/2,y,z,w,depth,h)-box(-inw/2,y-1,inz,inw,depth+2,inh)
def hull(points):
    return M.hull_points(np.array(points,dtype=float))
wall=rim(100,32,1.6,1.6,24,24,4.6,18)
for side in (-1,1):
    for x in (31,40.5):
        pane=M.batch_hull([M.cylinder(5,2.2,quality=32).rotate((90,0,0)).translate((xx,35,zz)) for xx in (x+2.2,x+5.8) for zz in (11.7,18.3)])
        if sharp: pane=hull([(x+u,y,v) for u,v in [(0,11),(1.5,9.5),(6.5,9.5),(8,11),(8,19),(6.5,20.5),(1.5,20.5),(0,19)] for y in (31,35)])
        wall-=pane if side>0 else pane.mirror((1,0,0))
    for z in (4,6.4):
        wall+=box(33 if side>0 else -49,33.4,z,16,.9,1)
for x in (-46,46):
    for z in (6,23):wall-=alongY(x,z,1.2)
for x in (-29.6,29.6):
    for z in (7,21):wall-=alongY(x,z,.85)

# Swept elliptical shoulder fillet and tangent cubic roof line.
def crown(rows):
    points=[]
    for x,w,h,top in rows:
        for side in (-1,1):
            points.append((x,side*w,h))
            for t in np.linspace(0,np.pi/2,28):
                points.append((x,side*w*np.sin(t),h+1.3+(top-h-1.3)*np.cos(t)))
    return hull(points)
roof=crown([(-50,33.6,25.6,31.6),(50,33.6,25.6,31.6)])
if sharp:
    roof=box(-50,-33.6,25.6,100,67.2,1.6)
    for y in (-30,-22,22,30):
        roof+=M.batch_hull([box(-47,y-1,27,94,2,.2),box(-38,y-.6,28,76,1.2,.6)])
    roof+=M.batch_hull([box(-21,-10,27,42,20,.2),box(-17,-8,28.8,34,16,.4)])
for x in (-34,34):
    for dx in range(-8,9,4):
        roof-=M.batch_hull([hole(x+dx,y,1.1) for y in (-9,9)])
for x in (-47.8,47.8):
    for y in (-26.3,26.3):
        roof-=hole(x,y,1.2)
        roof-=M.cylinder(15,2.1,quality=40).translate((x,y,27.2))
save('roof',roof.translate((0,0,-25.6)))
def wedge(inset):
    return plan(inset,1.6,25) ^ hull([(x,sign*36,z) for x,h in [(50,25.6),(87,8.6)]
                 for sign in (-1,1) for z in (1.6,h)])
# Offset the profile by a scaled inset to keep material at the tip.
inner=plan(2,0,30).translate((-50,0,0)).scale((.94,1,1)).translate((49.9,0,0))
nose=wedge(0)-inner
nose+=wedge(0)^box(65,-35,1.6,22,70,1.4)
angle=degrees(atan2(17,37))
def slopehole(y,r):
    return hole(21,y,r).rotate((0,angle,0)).translate((50,0,25.6))
for side in (-1,1):
    nose+=box(74,side*8-3,1.6,6,6,6)
    nose-=hole(77,side*8)
    # End posts support the roof and both side screws.
    post=box(43.5,24 if side>0 else -31.8,1.6,6.5,7.8,24)
    post+=box(49,25 if side>0 else -31.8,1.6,2,6.8,22)
    for z in (6,23):post-=box(-.85,-40,-.85,1.7,80,1.7).rotate((0,45,0)).translate((46,0,z))
    nose+=post
    nose-=hole(47.8,side*26.3)
    pad=wedge(0)^box(65,14 if side>0 else -21,1.6,8,7,25)
    nose+=pad
    nose-=slopehole(17.5*side,.85)
save('nose',nose.translate((-50,0,-1.6)))
# Cubic roof line meets the centre roof with zero longitudinal slope.
spine=bezier([(50,31.6),(65,31.6),(78,19),(87,10.6)],96)
lid=crown([(x,w,25.6-(x-50)*17/37,np.interp(x,*spine.T)) for x,w in profile])
if sharp:
    lid=plan(0,0,35)^box(-1,-36,0,46,72,1.6).rotate((0,angle,0)).translate((50,0,25.6))
flat=lid.translate((-50,0,-25.6)).rotate((0,-angle,0))
for side in (-1,1):
    # Radiused triangular cab glazing.
    pane=M.batch_hull([hole(x,side*y,r) for x,y,r in [(6,4,2.4),(6,21,2.8),(19,11,2.8),(25,4,2.2)]])
    if sharp: pane=hull([(x,side*y,z) for x,y in [(5,1.6),(5,23),(24,13),(26,1.6)] for z in (-1,3)])
    flat-=pane
    for x in (30,33,36):
        flat-=M.batch_hull([hole(x,side*y,.8) for y in (3,11)])
for y in (-17.5,17.5):
    flat-=hole(21,y,1.2)
    flat-=M.cylinder(16,2.4,quality=40).translate((21,y,1.6))
save('windshield',flat)
lid=flat.rotate((0,angle,0)).translate((50,0,25.6))
shell=roof
for turn in (0,180):
    for panel in (wall,nose,lid):
        part=panel.rotate((0,0,turn))
        assert (shell ^ part).volume()<1e-5
        shell+=part
# Sliding doors sandwich between a spacer and a narrow, overlapping cover.
spacer=rim(58,33.6,1.6,2,24,54,3.6,20)
cover=rim(58,35.6,1.6,1.2,24,54,5.4,16.4)
for x in (-29.6,29.6):
    for z in (7,21):
        spacer+=box(x-2.4,33.6,z-2.4,4.8,2,4.8)
        cover+=box(x-2.4,35.6,z-2.4,4.8,2.8,4.8)
        spacer-=alongY(x,z,.85)
        cover-=alongY(x,z,1.2)
door=box(0,33.95,3.9,13,1.3,19.4)-box(2,33,12,9,4,8)
door+=box(2,35,7,1.6,2.5,4)
for z in (6,8,10):
    door+=box(6,35,z,5,0.7,.8)
spacer=spacer ^ box(-30.95,30,0,61.9,10,30)
wall+=spacer
save('wall',wall.translate((0,-32,0)).rotate((90,0,0)))
for name,m,y in [('bezel',cover,35.6),('door',door,33.95)]:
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
for x in (-28,28):
    for y in (-7.5,7.5):cabin-=hole(x,y,1.2)
# Eight integral lugs under the heads fasten both cabin and magnet cases.
for x in (-61,-7,7,61):
    for side in (-1,1):
        y=23*side
        lug=box(x-2.4,17 if side>0 else -25.4,0,4.8,8.4,1.6)
        if abs(x)>50:
            lug+=box(53 if x>0 else -61,17 if side>0 else -21,0,8,4,1.6)
        cabin+=lug-hole(x,y,1.2)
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
for x in (-15,15):base-=hole(x,12,1.25)
save('pivot',base)
arm=box(-5,-48,0,10,120,8)+box(-9,-48,0,18,22,8)
save('lever',arm-bore(0,0,2.3)-bore(0,-18,2.4))
stop=box(0,0,0,24,24,9)+box(0,0,0,4,24,42)
deck=box(0,0,0,130,48,25)-box(2,2,2,126,44,25)
for y in (6,18):stop-=hole(14,y,1.25)
for x in (15,115):
    deck+=box(x-5,19,0,10,10,25)
    deck-=hole(x,24,1.25)
save('buffer',stop)
save('platform',deck)

# Assembly checks with the car centred at its nominal floating height.
assert (frame ^ shell).volume()<1e-5
assembled=frame+shell+loaded
for rot in (0,180):
    doors=door+door.mirror((1,0,0))
    assembled+=(spacer+cover+doors).rotate((0,0,rot))
for y in (-36.8,25.2): assembled+=box(-60,y,-19,120,11.6,2)

for x in (-34,34):
    for y in (-23,23):
        case=tray.translate((x,y,-4))
        assert (case^assembled).volume()<1e-5
        assembled+=case
# Check the stock envelope against the six physical pockets.
for center in (-34,34):
    for y in (-23,23):
        mag=box(center-24,y-6.35,-3.048,48,12.7,3.048)
        assert (mag ^ assembled).volume()<1e-6
for y in (-23,23):
    strip=box(-298,y-6.35,18,596,12.7,3.048)
    for x,deg in [(-225,180),(225,0)]:
        actual=endcover.rotate((180,0,deg)).translate((x,0,22))
        assert (strip ^ actual).volume()<1e-6
print('All six magnet envelopes passed')
for side in [-1,1]:
    fixed=base.translate((264*side,-64,0))
    fixed+=box(-237,-87,0,130,48,25)
    fixed+=box(301 if side==1 else -325,5,0,24,24,42)
    fixed+=box(-300,-32,14,600,64,8)
    fixed+=box(-300,-18,0,600,36,14)
    parked=assembled.translate((172*side,0,28.24))
    for deg in range(91):
        moving=arm.rotate((0,0,-side*deg)).translate((264*side,-64,28))
        assert (moving ^ fixed).volume()<1e-5
        assert (moving ^ parked).volume()<1e-5
    for gap in (2,4.24,7):
        car=assembled.translate((214*side,0,24+gap))
        assert (car ^ fixed).volume()<1e-5
        assert (car ^ moving).volume()<1e-5
        assert (car.translate((side,0,0)) ^ fixed).volume()>0
        closed=arm.translate((264*side,-64,28))
        assert (car.translate((-41*side,0,0)) ^ closed).volume()>0
print('Both lever sweeps, buffers and gate engagement passed')
