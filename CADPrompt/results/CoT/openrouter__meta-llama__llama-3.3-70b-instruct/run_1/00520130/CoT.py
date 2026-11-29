from cadquery import cq

# Create the main rectangle
result = (cq.Workplane("XY")
           .rect(1.05, 0.375)
           .extrude(0.9)
           )

# Create the smaller rectangles on the left and right sides
result = (result
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.6, 0.15)
           .extrude(-0.9, combine=False)
           .faces(">Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.6, 0.15)
           .extrude(-0.9)
           )

# Save the result to an STL file
result.val().exportStl("CoT.stl")