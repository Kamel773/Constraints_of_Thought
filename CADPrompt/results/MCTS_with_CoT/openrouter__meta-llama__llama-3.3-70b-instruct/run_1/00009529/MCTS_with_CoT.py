import cadquery as cq
# Create the base rectangle
rect = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)
# Create the squares
square_right = cq.Workplane("XY").rect(0.438776, 0.438776).extrude(0.280162)
square_left = cq.Workplane("XY").rect(0.331633, 0.331633).extrude(0.127551)
# Position the squares
square_right = square_right.translate((0.75 - 0.438776/2, 0, 0))
square_left = square_left.translate((-0.75 + 0.331633/2, 0, 0))
# Combine the shapes
result = rect.union(square_right).union(square_left)
# Add fillets
result = result.fillet(0.01)
# Export the result
result.val().exportStl("MCTS_with_CoT.stl")