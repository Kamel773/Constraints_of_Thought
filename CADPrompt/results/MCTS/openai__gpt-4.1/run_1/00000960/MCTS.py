import cadquery as cq

# Dimensions
main_length = 0.75
main_width = 0.75
main_height = 0.00195

small_length = 0.281257
small_width = 0.0625

# Base rectangle
workpiece = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Calculate placement for the second rectangle
# X: left edge flush with right edge of base rectangle
# Y: center of small rectangle at mid-height of base rectangle
small_origin_x = (main_length / 2) + (small_length / 2)
small_origin_y = 0  # Centered vertically

# Add the second rectangle as a solid fused to the base
workpiece = (
    workpiece.union(
        cq.Workplane("XY")
        .center(small_origin_x, small_origin_y)
        .rect(small_length, small_width)
        .extrude(main_height)
    )
)

workpiece.val().exportStl("MCTS.stl")