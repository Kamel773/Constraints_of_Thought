import cadquery as cq
result = cq.Workplane("XY").box(1.125, 1.5, 0.039474)
result = result.faces(">Z").workplane().hole(0.0295, 0.108553, 0.098684)
result = result.faces(">Z").workplane().hole(0.0295, 0.108553, 1.5-0.098684)
result.val().exportStl("CoV.stl")