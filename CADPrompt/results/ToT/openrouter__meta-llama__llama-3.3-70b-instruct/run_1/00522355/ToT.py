from cadquery import cq

cq = cq
# Create a large hollow cylinder
result = (cq.Workplane("XY")
           .circle(0.266827)
           .extrude(0.75)
           .faces(">Z")
           .fillet(0.017308)
           )
# Create a circle at the bottom of the cylinder to close it off
result = (result
           .faces("<Z")
           .circle(0.266827 + 0.017308)
           .extrude(-0.001)
           )
# Create a tiny hollow circle in the middle of the bottom circle
result = (result
           .workplane(offset=-0.75)
           .circle(0.045072)
           .extrude(-0.034616)
           .faces("<Z")
           .fillet(0.001)
           )
# Save the result as an STL file
result.val().exportStl("ToT.stl")