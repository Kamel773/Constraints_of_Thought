import cadquery as cq
# Step 1: Sketch base square
base = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.25)
# Step 2 and 3: Position and subtract small square at top-right
small_square_size = 0.15
base_size = 0.75
# Compute bottom-left position of small square so its top-right corner matches base top-right
small_square_origin_x = base_size/2 - small_square_size
small_square_origin_y = base_size/2 - small_square_size
cut = (
    cq.Workplane("XY")
    .center(small_square_origin_x, small_square_origin_y)
    .rect(small_square_size, small_square_size)
    .extrude(-0.5)
)
result = base.cut(cut)
result.val().exportStl("MCTS_with_CoT.stl")