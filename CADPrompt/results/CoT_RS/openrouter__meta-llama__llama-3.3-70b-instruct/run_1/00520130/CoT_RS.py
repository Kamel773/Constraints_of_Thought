from cadquery import cq

# Create the main rectangle
result = (cq.Workplane("XY")
           .rect(1.05, 0.375)
           .extrude(0.9)
           )

# Create the smaller rectangles
small_rect = (cq.Workplane("XY")
               .rect(0.6, 0.15)
               )

# Attach the smaller rectangles to the main rectangle and extrude
result = (result
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .moveTo(-0.45, -0.075)
           .rect(0.6, 0.15)
           .cutThruAll()
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .moveTo(0.45 - 0.6, -0.075)
           .rect(0.6, 0.15)
           .cutThruAll()
           )

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")