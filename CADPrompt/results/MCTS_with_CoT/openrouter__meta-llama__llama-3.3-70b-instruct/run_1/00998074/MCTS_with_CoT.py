import cadquery as cq
# Step 1: Create a sketch of a circle with a diameter of 0.358436 units.
result = cq.Workplane('XY').circle(0.358436 / 2).extrude(0.029536)
# Step 2: Sketch a long thin rectangle at the edge of the circle with specified dimensions and overlap
result = result.faces('>Z').workplane().rect(0.592709, 0.192347).extrude((7 * 0.592709) - 0.02193)
# Step 3: Create a small circular hole near the top edge of the rectangle
result = result.faces('>Z').workplane(-((7 * 0.592709) - 0.048552 - 0.02193)).circle(0.052367 / 2).cutThruAll()
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")