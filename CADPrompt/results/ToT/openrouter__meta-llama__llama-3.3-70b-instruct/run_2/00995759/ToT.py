from cadquery import cq

# Create a rectangular 3D object
result = (cq.Workplane("XY")
           .rect(0.75, 0.5)
           .extrude(0.375)
           # Create a semi-circular cutout
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .circle(0.26785).extrude(-0.375, combine=False)
           )

# Save the output as an STL file
result.val().exportStl("ToT.stl")