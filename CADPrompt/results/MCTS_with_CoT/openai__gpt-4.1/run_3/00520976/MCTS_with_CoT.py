import cadquery as cq
# Step 1: Sketch base square
result = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.25)
# Step 2 and 3: On top face, sketch 0.15x0.15 square aligned so top-right corners touch
small_sq_size = 0.15
base_size = 0.75
# The center of the small square should be offset from center of the top face:
# Top-right corner of base is at (base_size/2, base_size/2)
# For the small square, its center is at (base_size/2 - small_sq_size/2, base_size/2 - small_sq_size/2)
center_offset = (base_size/2 - small_sq_size/2, base_size/2 - small_sq_size/2)
result = result.faces(">Z").workplane().center(center_offset[0], center_offset[1]).rect(small_sq_size, small_sq_size).cutBlind(-0.5)
result.val().exportStl("MCTS_with_CoT.stl")