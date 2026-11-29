import cadquery as cq

# Parameters
vertical_length = 0.9        # Height of the vertical rectangle (Z-axis)
vertical_width = 0.0135      # Width of the vertical rectangle (Y-axis)
vertical_depth = 0.036       # Depth of the vertical rectangle (X-axis)

horizontal_length = 0.24     # Length of the horizontal rectangle (X-axis)
horizontal_width = 0.0135    # Width/thickness of the horizontal rectangle (Y-axis)
horizontal_depth = 0.036     # Depth (Z-axis, same as vertical rectangle's thickness)

# Positioning for the horizontal bar
vertical_top_z = vertical_length / 2
horizontal_bar_z = vertical_top_z - 0.15 - (horizontal_depth / 2)

# Create the vertical rectangle (as a box)
vertical = (
    cq.Workplane("XY")
    .box(vertical_depth, vertical_width, vertical_length)
)

# Create the horizontal rectangle (as a box), centered along Y, offset in Z, and skewed along X
# We'll skew by shifting the horizontal bar along X relative to the vertical bar
# To create a skew, let's shift the horizontal bar by, e.g., 0.05m along X
skew_offset = 0.05
horizontal = (
    cq.Workplane("XY")
    .transformed(offset=(skew_offset, 0, horizontal_bar_z))
    .box(horizontal_length, horizontal_width, horizontal_depth)
)

# Combine the two shapes
result = vertical.union(horizontal)

# Export
result.val().exportStl("CoT.stl")