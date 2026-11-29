from cadquery import cq

# Create a new CADQuery script
result = (cq.Workplane("XY")
           # Create a sketch of the rectangle
           .rect(0.25, 0.75)
           # Extrude the rectangle to the specified height
           .extrude(0.02)
           # Draw two small circles on one end of the rectangle
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .moveTo(-0.1, 0.3)
           .circle(0.035)
           .moveTo(0.1, 0.3)
           .circle(0.035)
           # Extrude the circles upwards by the cylinder's height
           .extrude(0.04))

# Save the output as an STL file
result.val().exportStl("ToT.stl")