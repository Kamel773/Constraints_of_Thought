from cadquery import cq

# Create a rectangle with a length of 0.9 units, a width of 1.5 units, and a height of 0.75 units
result = (cq.Workplane("XY")
           .rect(0.9, 1.5)
           .extrude(0.75)
           # Add a circular hole with a diameter of 0.45 units in the middle of the rectangle
           # The hole is slightly closer to the left side, offset by 0.075 units from the center towards the left
           .faces("+Z")
           .workplane(centerOption="CenterOfMass")
           .move(-0.075, 0)
           .hole(0.225)
           )

# Save the output as an STL file
result.val().exportStl("CoT.stl")