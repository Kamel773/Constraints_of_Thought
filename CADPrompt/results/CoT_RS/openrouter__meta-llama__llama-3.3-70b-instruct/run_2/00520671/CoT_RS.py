from cadquery import cq

# Create a cylinder with a diameter of 1.5 units and extrude it to a height of 0.06 units
result = (cq.Workplane("XY").circle(0.75).extrude(0.06))

# Create a second cylinder with a diameter of 0.75 units in the middle of the first one, and extrude it to a height of 0.375 units
result = result.union(cq.Workplane("XY").circle(0.375).extrude(0.375))

# Cut off a small rectangle with a length of 0.21 units and a width of 0.45 units from the first cylinder
result = result.cut(cq.Workplane("XY").rect(0.21, 0.45).translate((0.75 - 0.12 - 0.105, 0)).extrude(0.06))

# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")