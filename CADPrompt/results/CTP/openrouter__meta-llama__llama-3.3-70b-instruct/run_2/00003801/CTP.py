import cadquery as cq
result = cq.Workplane("XY").cylinder(0.75, 9494).faces(">Z").hole(0.46519)
result.val().exportStl("CTP.stl")