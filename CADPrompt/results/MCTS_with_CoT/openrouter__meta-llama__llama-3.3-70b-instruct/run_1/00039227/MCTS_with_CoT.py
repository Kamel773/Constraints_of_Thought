import cadquery as cq
# Create a cylinder with a diameter of 1.27949 units.
result = cq.Workplane("XY").circle(1.27949 / 2).extrude(1)
# Create an empty rectangle in the center of the cylinder with a length of 0.787604 units and a width of 0.506095 units.
rect = cq.Workplane("XY").rect(0.787604 / 2, 0.506095 / 2).extrude(1.1)
# Cut out the rectangular hole from the cylinder.
result = result.cut(rect)
# Filleting the edges of the cylinder around the rectangular hole to smooth the transition.
result = result.fillet(0.1)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")