import cadquery as cq
# Create a cylinder with a height of 1.5 units and a diameter of 0.6 units.
result = cq.Workplane("XY").circle(0.3).extrude(1.5)
# Create a rectangular prism with the specified dimensions and position it at the top center of the cylinder to define the portion to be removed.
rect_prism = cq.Workplane("XY").rect(0.235, 0.6).extrude(0.292).translate((0, 0, 1.5 - 0.292))
# Cut the rectangular prism from the cylinder using a subtract operation.
result = result.cut(rect_prism)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")