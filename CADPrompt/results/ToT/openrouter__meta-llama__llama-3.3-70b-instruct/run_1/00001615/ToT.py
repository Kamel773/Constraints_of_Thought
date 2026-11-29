from cadquery import cq

cq = cq
# Create a cylinder with a height of 1.5 units and a diameter of 0.6 units
result = (cq.Workplane("XY").circle(0.3).extrude(1.5))
# Cut a rectangular portion out of the top of the cylinder
result = (result.faces(">Z").workplane().rect(0.6, 0.235).cutBlind(0.292))
# Save the output as an STL file
result.val().exportStl("ToT.stl")