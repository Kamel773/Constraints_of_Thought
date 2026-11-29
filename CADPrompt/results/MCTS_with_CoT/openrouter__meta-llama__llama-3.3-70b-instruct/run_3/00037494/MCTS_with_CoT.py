import cadquery as cq
# Create a sketch of a square with dimensions 0.23077 by 0.23077 units in the X-Z plane and extrude it 0.75 units along the Y-axis
outer_square = cq.Workplane("XZ").rect(0.23077, 0.23077).extrude(0.75, combine=True)
# Create a sketch of a smaller square with dimensions 0.18462 by 0.18462 units, centered at the same point as the original square
inner_square = cq.Workplane("XZ").rect(0.18462, 0.18462).extrude(-0.75, combine=True)
# Subtract the inner square from the outer square to create the rectangular pipe
result = outer_square.cut(inner_square)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")