from cadquery import cq

cube = cq.Workplane("XY").rect(0.747683, 0.747683).extrude(0.747683)

triangle = (cq.Workplane("XY")
             .polygon(3, 0.498375)  # Create a triangle with side length 0.498375
             .extrude(0.747683)  # Extrude the triangle to create a prism
              )

combined = cube.union(triangle.translate((0.124654, 0.124654, 0)))

combined.val().exportStl("CoT.stl")