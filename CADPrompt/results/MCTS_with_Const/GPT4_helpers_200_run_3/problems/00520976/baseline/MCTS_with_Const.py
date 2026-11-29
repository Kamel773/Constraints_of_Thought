import cadquery as cq
# Step 1: Create the main block
main_block = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.25)
# Step 2: Calculate the placement for the small square cut
main_size = 0.75
small_size = 0.15
offset_x = (main_size / 2) - (small_size / 2)
offset_y = (main_size / 2) - (small_size / 2)
# Step 3: Cut the small square from the top-right corner
result = (
    main_block
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(offset_x, offset_y, 0))
    .rect(small_size, small_size)
    .cutBlind(-0.5)
)
# Step 4: Export to STL
result.val().exportStl("MCTS_with_Const.stl")