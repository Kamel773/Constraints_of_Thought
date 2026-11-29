from cadquery import cq

cq = cq
# Create a large cube
result = (cq.Workplane("XY")
           .rect(0.747683, 0.747683)
           .extrude(0.747683)
           )
# Create a right triangular prism that is 1/4th the size of the cube
triangle = (cq.Workplane("XY")
             .polygon(3, 0.498375)
             .extrude(0.747683)
             )
# Position the triangular prism such that two of its edges align with the edges of the cube
combined = result.union(triangle.translate((0.2498415, 0.2498415, 0)))
# Save the output as an STL file
combined.val().exportStl("ToT.stl")