import cadquery as cq

# Dimensions
square_length = 1.1056     # along X
square_width = 1.22951     # along Y

rect_length = 1.76342      # along X (sticks out left/right)
rect_width = 0.368852      # along Y
rect_height = 2 * rect_width  # = 0.737704

extrude_depth = 0.122951

# Calculate centers for rectangles (left and right)
square_center_x = 0
square_center_y = 0

# Rectangle center Y is always 0 (centered along Y)
# Rectangle center X for left: at left edge - (rect_length/2)
left_rect_center_x = -(square_length/2) - (rect_length/2)
# Rectangle center X for right: at right edge + (rect_length/2)
right_rect_center_x = (square_length/2) + (rect_length/2)

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw base square (centered at origin)
    .rect(square_length, square_width)
    # Add left rectangle
    .pushPoints([(left_rect_center_x, 0)])
    .rect(rect_length, rect_height)
    # Add right rectangle
    .pushPoints([(right_rect_center_x, 0)])
    .rect(rect_length, rect_height)
    # Combine all to close the profile and extrude
    .consolidateWires()  # Ensures a single closed wire
    .extrude(extrude_depth)
)

# Export to STL
result.val().exportStl("ToT.stl")