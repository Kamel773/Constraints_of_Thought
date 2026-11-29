from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1.5, 0.83721)
           .extrude(0.07849)
           )

# Save the result as an STL file
result.val().exportStl("ToT.stl")