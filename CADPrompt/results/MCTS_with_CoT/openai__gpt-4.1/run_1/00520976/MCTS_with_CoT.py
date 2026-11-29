import cadquery as cq
# Step 1: Sketch main square at origin
main_square = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.25)
# Step 3: Position and cut the small square chunk
# The main square ranges from (-0.375, -0.375) to (0.375, 0.375)
# The small square is 0.15 units per side; its top-right should touch (0.375, 0.375)
small_sq_half = 0.15 / 2
small_sq_center_x = 0.375 - small_sq_half
small_sq_center_y = 0.375 - small_sq_half
small_cut = (
    cq.Workplane('XY')
    .workplane(offset=0.25)
    .center(small_sq_center_x, small_sq_center_y)
    .rect(0.15, 0.15)
    .extrude(-0.5)
)
result = main_square.cut(small_cut)
result.val().exportStl("MCTS_with_CoT.stl")