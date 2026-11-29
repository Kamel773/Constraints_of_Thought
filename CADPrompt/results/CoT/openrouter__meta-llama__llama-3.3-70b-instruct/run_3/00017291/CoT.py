from cadquery import cq

cube = cq.Workplane("XY").box(0.747683, 0.747683, 0.747683)
triangle_prism = (cq.Workplane("XY")
                    .polygon(3, 0.498186)
                    .extrude(0.747683))
result = cube.union(triangle_prism)
result.val().exportStl("CoT.stl")