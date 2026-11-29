from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1.5, 1.02857)
           .extrude(0.17143)
           )

# Create four small holes within the top face of the rectangle
holes = (result
           .faces(">Z")
           .vertices()
           .hole(0.095635 / 2)
           )

# Combine the rectangular prism and the holes
result = result.cut(holes)

# Save the output as an STL file
result.val().exportStl("CoT.stl")