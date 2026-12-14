"""Run with Python 3, manifold3d, numpy and trimesh. Dimensions in mm."""
from manifold3d import Manifold as M
import trimesh
from pathlib import Path
out = Path(__file__).parent
def box(x,y,z,l,w,h):
    return M.cube((l,w,h)).translate((x,y,z))
def save(name,m):
    mesh=m.to_mesh()
    t=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
    assert t.is_volume and t.body_count==1
    print(name,t.extents,round(t.volume*0.00124,1),'g solid PLA')
    t.export(out/(name+'.stl'))

# Inner faces y=0,46. Rail centres 8,38.
track=box(0,-1.6,0,150,49.2,1.6)
for y in (-1.6,46):
    track+=box(0,y,1.5,150,1.6,17.1)
for y in (14.8,30):
    track+=box(0,y,1.5,150,1.2,1.1)
save('track',track)
# Open cabin with sloping ends and a lightweight floor
car=box(0,0,0,110,44.8,1.2)
for y in (0,43.6):
    side=M.batch_hull([box(0,y,1,110,1.2,4),box(21,y,17,68,1.2,1)])
    for x in range(25,86,10):
        side-=box(x,y-1,8,7,4,6)
    car+=side
for x in (0,108.8):
    car+=box(x,0,1,1.2,44.8,4)
# Vertical bulkheads with windshield openings
for x in (21,87.8):
    car+=box(x,1,1,1.2,42.8,17)-box(x-1,5,8,4,16,7)-box(x-1,23.8,8,4,16,7)
save('oliver-express',car)
# Retaining fence, tape to table outside track ends
save('stop', box(0,0,0,20,49.2,1.6)+box(0,0,1,2,49.2,25))
