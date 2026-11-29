from cadquery import cq

# Create the main rectangle
result = (cq.Workplane("XY")
            .rect(1.05, 0.375)
            .extrude(0.9)
           )

# Create the smaller rectangles on the left and right sides
result = (result
            .faces("<Z")  # Select the top face
            .workplane(centerOption="CenterOfMass")
            .rect(0.6, 0.15)
            .extrude(-0.9, combine=False)  # Extrude in the opposite direction
           )

# Create the second smaller rectangle on the other side
result = (result
            .faces(">Z")  # Select the bottom face
            .workplane(centerOption="CenterOfMass")
            .rect(0.6, 0.15)
            .extrude(-0.9, combine=True)  # Extrude in the opposite direction and combine
           )

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")