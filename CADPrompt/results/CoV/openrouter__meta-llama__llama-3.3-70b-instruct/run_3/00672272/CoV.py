import cadquery as cq
result = cq.Workplane("XY").box(0.647727, 0.051136, 0.025568)
square_size = 0.040483
square_height = 0.008523
result = result.union(cq.Workplane("XY").rect(square_size, 0.51136).extrude(square_height).translate((0.3038635, -0.025568, square_height)))
result = result.union(cq.Workplane("XY").rect(square_size, 0.51136).extrude(square_height).translate((-0.3038635, -0.025568, square_height)))
result.val().exportStl("CoV.stl")