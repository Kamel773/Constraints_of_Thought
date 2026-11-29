from cadquery import cq

# Create the first cylinder
result = (cq.Workplane('XY').circle(0.75).extrude(0.06))

# Create the second cylinder
result = result.union(cq.Workplane('XY').circle(0.375).extrude(0.375))

# Cut off a small rectangle from the first cylinder
result = result.cut(cq.Workplane('XY').rect(0.21, 0.45).translate((0.75 - 0.21 / 2 - 0.12, 0)).extrude(0.06))

# Save the result to an STL file
result.val().exportStl('CoT_RS.stl')