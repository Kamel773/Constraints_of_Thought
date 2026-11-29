from cadquery import cq

cq = cq
# Create a cylinder
result = (cq.Workplane("XY").circle(1.27949 / 2).extrude(1))
# Create an empty rectangle in the center of the cylinder
result = (result.faces("<Z").workplane().rect(0.787604 / 2, 0.506095 / 2, centered=True).cutThruAll())
# Save the result as an STL file
result.val().exportStl("ToT.stl")