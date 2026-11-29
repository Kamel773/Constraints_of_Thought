from cadquery import cq

# Create a rectangle with specific dimensions
result = (cq.Workplane("XY")
           .rect(0.9375, 1.5)
           .extrude(0.375)
           # Create an "L"-shaped sketch
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .moveTo(0, 0)
           .lineTo(0.234375, 0)
           .lineTo(0.234375, 0.328125)
           .lineTo(0.9375, 0.328125)
           .close()
           .extrude(0.375)
           # Translate the structure vertically by half the height of the base block
           .translate((0, 0, 0.1875))
           )

# Save the result as an STL file
result.val().exportStl("CoT.stl")