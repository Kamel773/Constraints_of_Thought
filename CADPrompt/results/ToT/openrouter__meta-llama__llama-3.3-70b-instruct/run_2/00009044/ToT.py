from cadquery import cq

cq = cq.CQ()
# Create a cylinder with a height of 0.375 units and a diameter of 1.5 units
result = cq.cylinder(0.375, 0.75)
# Create a small circular cutout at the center of the cylinder with a diameter of 0.237219 units
cutout = cq.cylinder(0.375, 0.1186095)
# Subtract the cutout from the cylinder
result = result.cut(cutout)
# Save the result as an STL file
result.val().exportStl("ToT.stl")