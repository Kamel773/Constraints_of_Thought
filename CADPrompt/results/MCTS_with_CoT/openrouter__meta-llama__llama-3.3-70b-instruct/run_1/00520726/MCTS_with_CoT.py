import cadquery as cq
# Create a rectangular block
block = cq.Workplane('XY').box(0.5, 0.5, 0.633333)
# Create a cylinder centered on the top surface of the rectangle
cylinder = cq.Workplane('XY').circle(0.158333).extrude(0.116667)
# Hollow out a portion from the bottom of the rectangle
cavity = cq.Workplane('XY').box(0.411666, 0.411666, 0.533333)
# Combine the block, cylinder, and cavity
result = block.union(cylinder).cut(cavity.translate((0, 0, -0.633333 + 0.533333 + 0.05)))
# Translate the entire model so that the base of the rectangle aligns with the ground plane
result = result.translate((0, 0, -0.633333))
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")