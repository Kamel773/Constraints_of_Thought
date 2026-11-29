from cadquery import cq

cq = cq
# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1.5, 1.02857)
           .extrude(0.17143)
           # Create four small holes within the top face of the rectangle
           .faces("+Z")
           .hole(0.095635/2)
           # Position the holes close to the corners
           .translate((0.263507, 0.219429, 0))
           .hole(0.095635/2)
           .translate((1.5-0.263507*2, 0, 0))
           .hole(0.095635/2)
           .translate((0, 1.02857-0.219429*2, 0))
           .hole(0.095635/2)
           )

# Save the output as an STL file
result.val().exportStl("ToT.stl")