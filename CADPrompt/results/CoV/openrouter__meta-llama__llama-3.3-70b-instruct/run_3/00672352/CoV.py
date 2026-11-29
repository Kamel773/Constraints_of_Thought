import cadquery as cq
result = cq.Workplane("XY").box(0.75, 0.375, 0.015611)
result = result.faces(">Z").workplane().hole(0.09375/2, 0.75 - 0.09375/2 - 0.015625, 0.375 - 0.09375/2 - 0.015625)
result.val().exportStl("CoV.stl")