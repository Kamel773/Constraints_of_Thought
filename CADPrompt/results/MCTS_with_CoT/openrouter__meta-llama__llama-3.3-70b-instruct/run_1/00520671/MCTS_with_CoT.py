import cadquery as cq
# Create the first cylinder
result = cq.Workplane("XY").circle(0.75).extrude(0.06)
# Create the second cylinder
result2 = cq.Workplane("XY").circle(0.375).extrude(0.375)
# Cut a rectangle from the first cylinder
result = result - cq.Workplane("XY").rect(0.21, 0.45).translate((0.75 -0.21 / 2 - 0.12, 0)).extrude(0.06)
# Combine the two cylinders, subtracting the second from the first
result = result - result2
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")