import cadquery as cq
# Step 1: Create base rectangle
base = cq.Workplane('XY').rect(0.75, 0.75)
# Step 2: Extrude base rectangle
base = base.extrude(0.00195)
# Step 3: Create second rectangle and extrude, positioning it correctly
# Calculate y position: base height is 0.75, small rectangle height is 0.0625
# Start halfway up: y = (0.75 - 0.0625)/2 = 0.34375
small_rect = cq.Workplane('XY').workplane(offset=0)
small_rect = small_rect.moveTo(0.75 + 0.281257/2, 0.34375 + 0.0625/2).rect(0.281257, 0.0625).extrude(0.00195)
# Combine the two solids
result = base.union(small_rect)
result.val().exportStl("MCTS_with_CoT.stl")