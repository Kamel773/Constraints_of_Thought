import cadquery as cq

# Step 1: Define main square profile dimensions (centered at origin)
square_length = 1.1056
square_width = 1.22951

# Step 2/3/4/5: Define rectangle dimensions (length, width, height)
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width  # as specified

# Calculate positions for rectangles
square_left_x = -square_length / 2
square_right_x = square_length / 2
center_y = 0

# The rectangles are centered vertically, so their y is also 0.
# Both rectangles' "length" is along X, "height" along Y.

# For the left rectangle: its left edge coincides with the square's left edge.
rect_left_center_x = square_left_x + rect_length / 2
rect_left_center_y = 0

# For the right rectangle: its right edge coincides with the square's right edge.
rect_right_center_x = square_right_x - rect_length / 2
rect_right_center_y = 0

# Start the 2D workplane
profile = (
    cq.Workplane("XY")
    # Step 1: Main square (as a rectangle for arbitrary length/width)
    .rect(square_length, square_width, centered=True)
    # Step 2/3: Left rectangle
    .pushPoints([(rect_left_center_x, rect_left_center_y)])
    .rect(rect_length, rect_height, centered=True)
    # Step 4/5: Right rectangle
    .pushPoints([(rect_right_center_x, rect_right_center_y)])
    .rect(rect_length, rect_height, centered=True)
)

# Step 7: Combine all shapes into a closed 2D profile (in CadQuery, the above is sufficient)
# Step 8: Extrude to specified depth
solid = profile.extrude(0.122951)

# Export to STL
solid.val().exportStl("Const.stl")