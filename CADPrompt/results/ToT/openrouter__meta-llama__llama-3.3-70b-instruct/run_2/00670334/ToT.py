from cadquery import cq

cq = cq
# Create a sketch of a rectangle
result = (cq.Workplane("XY")
           .rect(0.75, 0.4)
           .extrude(0.2375)
           # Add a circular hole at the center of the rectangle
           .faces(">Z")
           .hole(0.059375))

# Save the output as an STL file
result.val().exportStl("ToT.stl")