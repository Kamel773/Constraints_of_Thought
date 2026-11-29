from cadquery import cq

# Create a square block
result = (cq.Workplane("XY")
           .rect(0.990099, 0.415842)
           .extrude(0.990099)
           # Create a circular hole
           .faces(">Z")
           .workplane(centerOption="CenterOfMass")
           .circle(0.471867 / 2)
           .extrude(-0.990099, combine=False)
           # Create an annulus for the hollow pipe
           .faces(">Z")
           .workplane(centerOption="CenterOfMass")
           .circle(0.517113 / 2)
           .circle(0.471867 / 2)
           .extrude(0.334158)
           # Translate the assembly
           .translate((0, -0.207921, 0.025308)))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")