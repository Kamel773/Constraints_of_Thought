import cadquery as cq

# Step 1: Create the main base rectangle (0.75 x 0.75) on the XY plane
base = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.00195)

# Step 3: Create the second rectangle (0.281257 x 0.0625), positioned to connect to the right edge of the base, starting halfway up its height
# The left edge at x = 0.75, bottom edge at y = 0.375
# Center of small rectangle: x = 0.75 + 0.281257/2, y = 0.375 + 0.0625/2
small_center_x = 0.75 + 0.281257/2
small_center_y = 0.375 + 0.0625/2
small = (
    cq.Workplane('XY')
    .workplane(offset=0)
    .center(small_center_x, small_center_y)
    .rect(0.281257, 0.0625)
    .extrude(0.00195)
)

# Combine both solids
result = base.union(small)

result.val().exportStl("MCTS_with_CoT.stl")