import cadquery as cq

# Main rectangle parameters
main_length = 1.05  # along X
main_width = 0.375  # along Y
main_height = 0.9   # along Z

# Groove rectangle parameters
side_length = 0.6   # along X
side_width = 0.15   # along Y
side_height = 0.9   # extrude height (same as main, but negative direction)

# Create the main rectangle block
main = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Calculate positions for left and right grooves
# The main rectangle is centered at origin
x_left = - (main_length / 2)
x_right = (main_length / 2)
y_center = 0

groove_offset_x = side_length / 2  # To position the groove rectangles so their inner edge matches the main rectangle's side

# Left groove (attach to left side, extrude -Z)
left_groove = (
    cq.Workplane("XY")
    .center(x_left - groove_offset_x, y_center)
    .rect(side_length, side_width)
    .extrude(-side_height)
)

# Right groove (attach to right side, extrude -Z)
right_groove = (
    cq.Workplane("XY")
    .center(x_right + groove_offset_x, y_center)
    .rect(side_length, side_width)
    .extrude(-side_height)
)

# Combine all parts
result = main.union(left_groove).union(right_groove)

# Export as STL
result.val().exportStl("CoT_RS.stl")
