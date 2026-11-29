import cadquery as cq

# Step 1: Create the base solid (0.75 x 0.75 x 0.25)
base = (
    cq.Workplane("XY")
    .rect(0.75, 0.75)
    .extrude(0.25)
)

# Step 2: Cut the small square (0.15 x 0.15) at top-right corner, with top-right corners touching
small_square_x = 0.75 - 0.15 / 2  # center x of small square
small_square_y = 0.75 - 0.15 / 2  # center y of small square

cut = (
    cq.Workplane("XY")
    .workplane(offset=0.25)  # move to top face
    .center(small_square_x - 0.75/2, small_square_y - 0.75/2)  # center relative to base origin
    .rect(0.15, 0.15)
    .extrude(-0.5)
)

result = base.cut(cut)

# Step 3: Export as STL
result.val().exportStl("MCTS_with_Const.stl")
