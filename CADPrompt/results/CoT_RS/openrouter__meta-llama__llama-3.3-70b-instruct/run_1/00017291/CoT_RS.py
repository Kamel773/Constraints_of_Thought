from cadquery import cq

cube = cq.Workplane("XY").box(0.747683, 0.747683, 0.747683)
triangle = (cq.Workplane("XY")
               .polygon(3, 0.498375)
               .extrude(0.747683))
result = cube.union(triangle.translate((0.124653, 0.124653, 0)))
result.val().exportStl("CoT_RS.stl")