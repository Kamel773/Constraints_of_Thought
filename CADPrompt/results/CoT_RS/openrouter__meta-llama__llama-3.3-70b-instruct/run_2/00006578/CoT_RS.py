from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1.5, 1.02857)
           .extrude(0.17143)
           # Create four small holes within the top face of the rectangle
           .faces("+Z")
           .hole(0.095635 / 2)
           .faces("-Z")
           # Position the holes close to the corners
           .workplane(offset=0.17143)
           .rect(1.5 - 2 * 0.263507, 1.02857 - 2 * 0.219429)
           .vertices()
           .hole(0.095635 / 2)
           )

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")