import cadquery as cq
# This script removes a 0.15x0.15 chunk from the top-right corner of a 0.75x0.75x0.25 block so that the small chunk's top-right corner exactly touches the main block's top-right corner.
main_size = 0.75
small_size = 0.15
extrude_height = 0.25
cut_depth = 0.5
# The main block
main_block = cq.Workplane("XY").rect(main_size, main_size).extrude(extrude_height)
# Calculate the bottom-left corner position for the small square so its top-right touches the main's top-right
# Main top-right corner is at (main_size/2, main_size/2)
# Small square bottom-left is at (main_size/2 - small_size, main_size/2 - small_size)
cut_x = (main_size / 2) - small_size
cut_y = (main_size / 2) - small_size
# Cut the small square from the top-right corner
result = (
    main_block
    .faces('>Z')
    .workplane(origin=(cut_x, cut_y, extrude_height))
    .rect(small_size, small_size)
    .cutBlind(-cut_depth)
)
result.val().exportStl("MCTS_with_Const.stl")
