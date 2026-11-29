from cadquery import cq

crescent_shape = (cq.Workplane("XY").circle(0.1249725).extrude(0.75)
                    - cq.Workplane("XY").circle(0.1249725).extrude(0.75).translate((0, 0, 0.125404)))
result = crescent_shape.translate((0, -0.375, 0))
result.val().exportStl("CoT.stl")