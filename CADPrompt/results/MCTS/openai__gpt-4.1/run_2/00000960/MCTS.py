import cadquery as cq

# Step 1: Sketch the base rectangle on the XY plane
base_length = 0.75
base_width = 0.75
base_height = 0.00195

base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: Define dimensions for the second rectangle
ext_length = 0.281257
ext_width = 0.0625

# The base rectangle's right edge x position:
base_right_x = base_length / 2
# The second rectangle's left edge should align with this
# The second rectangle's bottom edge should start at half the base's width up from the bottom
base_half_width = base_width / 2
second_rect_bottom_y = -base_half_width + (base_width / 2)
# But since its width is ext_width, its center y is:
ext_center_y = second_rect_bottom_y + (ext_width / 2)

# The second rectangle's center x should be at the first rectangle's right edge + half its own length
ext_center_x = base_right_x + (ext_length / 2)

# Step 3: Create and union the second rectangle, extruded to the same height as the base
result = (
    base.union(
        cq.Workplane("XY")
        .center(ext_center_x, ext_center_y)
        .rect(ext_length, ext_width)
        .extrude(base_height)
    )
)

# Export the result as STL
result.val().exportStl("MCTS.stl")