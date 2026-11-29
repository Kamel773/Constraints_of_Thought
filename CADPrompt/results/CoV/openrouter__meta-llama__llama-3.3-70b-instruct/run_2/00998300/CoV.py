import cadquery as cq
result = cq.Workplane("XY").box(0.036, 0.0135, 0.9)
result = result.union(cq.Workplane("XY").translate((0, 0.036/2 - 0.0135/2 + 0.9 -0.15)).box(0.24,0.0135, 0.036))
result.val().exportStl("CoV.stl")