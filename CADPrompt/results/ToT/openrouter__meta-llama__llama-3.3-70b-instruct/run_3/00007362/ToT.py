from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(0.75, 0.06429)
           .extrude(0.03929)
           )

# Position the prism at the origin
result = result.translate((0, 0, -0.03929/2))

# Save the result as an STL file
result.val().exportStl("ToT.stl")