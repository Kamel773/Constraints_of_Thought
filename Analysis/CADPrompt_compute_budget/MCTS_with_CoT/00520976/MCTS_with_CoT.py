import cadquery as cq
# Step 1: Sketch base square
result = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.25)
# Step 3: Position smaller square at top-right corner of main body, on top face
small_size = 0.15
base_size = 0.75
z_height = 0.25
# The large square extends from (-0.375, -0.375) to (0.375, 0.375)
# The top-right corner is at (0.375, 0.375)
# The small square's top-right corner must coincide with (0.375, 0.375)
# So its center is at (0.375 - small_size/2, 0.375 - small_size/2)
small_cx = 0.375 - small_size/2
small_cy = 0.375 - small_size/2
result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(small_cx, small_cy, 0)).rect(small_size, small_size).cutBlind(-0.5)
result.val().exportStl("MCTS_with_CoT.stl")