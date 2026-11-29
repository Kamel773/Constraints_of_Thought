from cadquery import cq

cq = cq
# Create a sketch of a circle with a diameter of 0.567213 units
result = (cq.Workplane("XY")
           .circle(0.283607)
           .extrude(0.5625)
           # Draw another circle on the top face with half the diameter
           .faces(">Z")
           .circle(0.133011)
           .extrude(0.1875)
           )
# Save the output as an STL file
result.val().exportStl("ToT.stl")