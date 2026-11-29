from cadquery import cq

# Create the main rectangle
result = (cq.Workplane("XY")
             .rect(1.05, 0.375)
             .extrude(0.9)
           )

# Create the smaller rectangles and attach them to the sides
result = (result
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.6, 0.15)
           .extrude(-0.9)
           .faces(">X")
           .workplane(centerOption="CenterOfMass")
           .rect(0.6, 0.15)
           .extrude(-0.9)
          )

# Save the result to an STL file
result.val().exportStl("ToT.stl")