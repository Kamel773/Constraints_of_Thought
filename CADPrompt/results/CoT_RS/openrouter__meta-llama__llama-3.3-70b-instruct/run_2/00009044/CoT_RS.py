from cadquery import cq

# Create a cylinder with a height of 0.375 units and a diameter of 1.5 units
result = cq.Workplane("XY").circle(0.75).extrude(0.375)

# Create a small circular cutout at the center of the cylinder with a diameter of 0.237219 units
cutout = cq.Workplane("XY").circle(0.1186095).extrude(0.375)

# Subtract the cutout from the cylinder
result = result.cut(cutout)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")