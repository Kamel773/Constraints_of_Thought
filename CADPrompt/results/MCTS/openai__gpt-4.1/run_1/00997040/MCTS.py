import cadquery as cq

# Dimensions
g_length = 0.75              # Rectangle length
w = 0.042                    # Rectangle width (used for proportions)
g_height = 0.0018            # Rectangle height (thin base)
sq1_side = 0.021             # First (lower) square side (about half width)
sq2_side = 0.0192            # Second (upper) square side (slightly smaller)
extrude_depth = 0.84         # Extrude depth (20 * width)

# Compute key positions
rect_left = 0
rect_right = g_length
rect_bottom = 0
rect_top = g_height
rect_center_x = g_length / 2

# First square alignment:
# Bottom right at (rect_right, rect_top)
# Bottom left at (rect_center_x, rect_top)
# So, first square's bottom edge runs from (rect_center_x, rect_top) to (rect_right, rect_top)
# So top left = (rect_center_x, rect_top + sq1_side)
#    top right = (rect_right, rect_top + sq1_side)

# Second square alignment:
# Bottom right at (rect_right, rect_top + sq1_side)
# So bottom left = (rect_right - sq2_side, rect_top + sq1_side)
# Top left = (rect_right - sq2_side, rect_top + sq1_side + sq2_side)
# Top right = (rect_right, rect_top + sq1_side + sq2_side)

# Start the sketch
profile = (
    cq.Workplane("XY")
    # Draw rectangle base (start at lower left, counterclockwise)
    .moveTo(rect_left, rect_bottom)
    .lineTo(rect_right, rect_bottom)
    .lineTo(rect_right, rect_top)
    # Up to first square's bottom right (already at (rect_right, rect_top))
    .lineTo(rect_center_x, rect_top)  # Move to bottom left of first square
    .lineTo(rect_center_x, rect_top + sq1_side)  # Up to top left of first square
    .lineTo(rect_right, rect_top + sq1_side)     # Top right of first square
    # Now up to second square
    .lineTo(rect_right - sq2_side, rect_top + sq1_side)  # Bottom left of second square
    .lineTo(rect_right - sq2_side, rect_top + sq1_side + sq2_side)  # Top left of second square
    .lineTo(rect_right, rect_top + sq1_side + sq2_side)             # Top right of second square
    .lineTo(rect_right, rect_bottom)  # Down right edge of rectangle
    .close() # Close profile
)

# Extrude the profile to the desired depth
result = profile.extrude(extrude_depth)

# Export as STL
result.val().exportStl("MCTS.stl")