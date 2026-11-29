from cadquery import cq

# Create a rectangle
result = (cq.Workplane("XY")
           .rect(0.9, 1.5)
           .extrude(0.75)
           # Add a circular hole with a diameter of 0.45 units
           .faces("+Z")
           .hole(0.45/2, 0.075))

# Save the output as an STL file
result.val().exportStl("ToT.stl")