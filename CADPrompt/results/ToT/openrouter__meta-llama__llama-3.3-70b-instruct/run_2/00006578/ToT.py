from cadquery import cq

cq = cq
# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1.5, 1.02857)
           .extrude(0.17143)
           # Create four small holes
           .faces(">Z")  # Select the top face
           .hole(0.095635/2, 0.17143)  # Create a hole
           # Position the holes close to the corners
           .translate((-0.5*1.5 + 0.263507, -0.5*1.02857 + 0.219429, 0))
           .hole(0.095635/2, 0.17143)
           .translate((1.5 - 2*0.263507, 0, 0))
           .hole(0.095635/2, 0.17143)
           .translate((-1.5 + 2*0.263507, 1.02857 - 2*0.219429, 0))
           .hole(0.095635/2, 0.17143)
           )
result.val().exportStl("ToT.stl")