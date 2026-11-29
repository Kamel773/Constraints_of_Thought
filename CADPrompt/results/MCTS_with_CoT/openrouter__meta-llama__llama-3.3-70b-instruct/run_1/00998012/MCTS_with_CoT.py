import cadquery as cq
# Create a rectangle with a length of 0.9375 units, a width of 1.5 units, and a height of 0.375 units to form the base block.
base_block = cq.Workplane('XY').rect(0.9375, 1.5).extrude(0.375)
# Create an L-shaped sketch with one arm having a length of 0.234375 units and a height of 0.328125 units, and the other arm using the length of the base rectangle (0.9375 units).
L_shape = (cq.Workplane('XY').moveTo(0, 0).line(0.234375, 0).line(0, 0.328125).line(-0.9375, 0).close()).extrude(0.375)
# Position this L-shaped sketch on top of the rectangle, aligning it with one of the corners of the rectangle.
L_shape = L_shape.translate((0, 0, 0.375))
# Combine the base block and the L-shaped block.
result = base_block.union(L_shape)
# Ensure the entire structure is centered by translating it vertically by half the height of the base block.
result = result.translate((0, 0, -0.1875))
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")