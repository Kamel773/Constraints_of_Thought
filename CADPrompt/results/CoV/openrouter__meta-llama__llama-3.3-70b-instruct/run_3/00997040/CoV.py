import cadquery as cq

cq.Workplane("XY").rect(0.75, 0.0018)
result = cq.Workplane("XY").rect(0.75, 0.0018)
square1 = cq.Workplane("XY").rect(0.021, 0.021).translate(((0.75-0.021)/2, 0))
square2 = cq.Workplane("XY").rect(0.0192, 0.0192).translate(((0.75-0.021)/2, 0.021+0.0018))
result = result.union(square1).union(square2)
result = result.extrude(0.84)
result.val().exportStl("CoV.stl")