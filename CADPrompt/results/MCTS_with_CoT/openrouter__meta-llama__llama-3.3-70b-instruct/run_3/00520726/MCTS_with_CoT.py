import cadquery as cq
# Create a rectangular block with a length of 0.5 units, a width of 0.5 units, and a height of 0.633333 units.
block = cq.Workplane("XY").rect(0.5, 0.5).extrude(0.633333)
# Add a cylinder with a height of 0.116667 units and a diameter of 0.316667 units on top of the rectangular block, centered on the top surface.
cylinder = cq.Workplane("XY").circle(0.158333).extrude(0.116667)
# Combine the block and the cylinder
combined = block.union(cylinder)
# Hollow out a portion from the bottom of the rectangle, creating a cavity with a length of 0.411666 units, a width of 0.411666 units, and a depth of 0.533333 units, centered within the bottom surface of the rectangle and recessed by 0.05 units from the bottom surface.
cavity = cq.Workplane("XY").rect(0.411666, 0.411666).extrude(0.533333)
# Position the cavity at the bottom of the block, recessed by 0.05 units
cavity = cavity.translate((0, 0, -0.633333 + 0.533333 + 0.05))
# Subtract the cavity from the combined block and cylinder
result = combined.cut(cavity)
# Translate the entire model so that the base of the rectangle aligns with the ground plane.
result = result.translate((0, 0, -0.633333 + 0.05 + 0.533333))
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")