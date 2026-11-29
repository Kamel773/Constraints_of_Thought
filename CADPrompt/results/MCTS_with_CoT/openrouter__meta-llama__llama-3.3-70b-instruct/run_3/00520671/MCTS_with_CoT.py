import cadquery as cq
# Create the first cylinder
result = cq.Workplane('XY').circle(0.75).extrude(0.06)
# Create the second cylinder
inner_cylinder = cq.Workplane('XY').circle(0.375).extrude(0.375)
# Cut out the rectangle from the first cylinder
result = result.cut(cq.Workplane('XY').rect(0.21, 0.45).translate((0.75 - 0.21 / 2 - 0.12, 0)).extrude(0.06))
# Combine the two cylinders
result = result.union(inner_cylinder)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")