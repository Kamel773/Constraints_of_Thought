from cadquery import cq

cq = cq
# Create a large cube
result = (cq.Workplane("XY")
           .rect(0.747683, 0.747683)
           .extrude(0.747683)
           )
# Create a right triangular prism that is 1/4th the size of the cube
result = result.union((cq.Workplane("XY")
                         .moveTo(0, 0)
                         .lineTo(0.498375, 0)
                         .lineTo(0, 0.498375)
                         .close()
                         .extrude(0.747683)
                         ))
# Save the result as an STL file
result.val().exportStl("ToT.stl")