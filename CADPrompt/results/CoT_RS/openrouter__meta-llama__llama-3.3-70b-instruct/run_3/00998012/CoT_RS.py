from cadquery import cq

# Create a rectangle with the given dimensions
result = (cq.Workplane("XY")
           .rect(0.9375, 1.5)
           .extrude(0.375)
           # Create an "L"-shaped sketch
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.234375, 0.328125)
           .union(cq.Workplane("XY")
                  .rect(0.9375, 0.328125)
                  .translate((0.703125, 0, 0))
                  .extrude(0.375))
           # Position the "L"-shaped sketch on top of the rectangle
           .translate((0, 0, 0.1875)))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")