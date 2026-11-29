import cadquery as cq

# Main square dimensions
square_length = 1.1056
square_width = 1.22951

# Side rectangle dimensions
rect_length = 1.76342  # Not used in this code
rect_width = 0.368852
rect_height = 2 * rect_width  # 0.737704
extrude_depth = 0.122951

# Start new workplane
wp = cq.Workplane("XY")

# Draw the main square (rectangle)
main_profile = wp.rect(square_length, square_width)

# Calculate center positions for the rectangles
# The square is centered at (0,0)
# Left rectangle center x = -square_length/2
# Right rectangle center x = +square_length/2
# Both are centered vertically at y=0
rect_y = 0
left_rect_x = -square_length/2
right_rect_x = square_length/2

# Create the left rectangle on the main workplane, positioned appropriately
left_rect = wp.center(left_rect_x, rect_y).rect(rect_width, rect_height)
# Reset to the center for right rectangle
right_rect = wp.center(right_rect_x - left_rect_x, 0).rect(rect_width, rect_height)

# Combine all profiles on a single workplane
all_profiles = (
    cq.Workplane("XY")
    .rect(square_length, square_width)
    .center(left_rect_x, rect_y)
    .rect(rect_width, rect_height)
    .center(right_rect_x - left_rect_x, 0)
    .rect(rect_width, rect_height)
)

# Extrude the combined profile
result = all_profiles.extrude(extrude_depth)

# Export to STL
result.val().exportStl("CoT.stl")
