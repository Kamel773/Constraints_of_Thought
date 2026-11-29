import cadquery as cq

# Square dimensions
square_length = 1.1056  # X direction
square_width = 1.22951  # Y direction

# Small rectangle dimensions
rect_length = 1.76342   # Along X (horizontal)
rect_width = 0.368852   # Along Y (vertical)
rect_height = 2 * rect_width  # 0.737704

# Extrusion depth
depth = 0.122951

# Start new workplane
result = cq.Workplane("XY")

# Draw the central square (centered at origin)
profile = result.rect(square_length, square_width)

# Positions for the small rectangles (centered along Y, left and right edges)
left_rect_center_x = -square_length/2  # Left edge
right_rect_center_x = square_length/2  # Right edge
center_y = 0

# Draw left rectangle (centered on left edge)
profile = profile.pushPoints([(left_rect_center_x, center_y)]).rect(rect_length, rect_width)

# Draw right rectangle (centered on right edge)
profile = profile.pushPoints([(right_rect_center_x, center_y)]).rect(rect_length, rect_width)

# Extrude all 2D shapes together (using each())
solid = profile.extrude(depth)

# Export as STL
solid.val().exportStl("CoT_RS.stl")
