import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base_small = 0.280836
trap_base_large = 0.562673

# Start a new 2D workplane
result = cq.Workplane("XY")

# Draw rectangle first, centered at origin
result = result.rect(rect_length, rect_width)

# Calculate the attachment point for the trapezoid (right end of rectangle)
rect_right_x = rect_length / 2
rect_right_y = 0

# Trapezoid's longer base attaches to rectangle's right end
trap_long_base = trap_base_large
trap_short_base = trap_base_small
trap_h = trap_height

# The longer base aligns with the rectangle, so center it vertically
trap_base_y_offset = 0  # center

# The four points of the trapezoid (starting at lower left, counterclockwise)
# Place longer base flush with rectangle's right edge
t1 = (rect_right_x, -trap_long_base/2)  # lower left of trapezoid (attached to rectangle)
t2 = (rect_right_x,  trap_long_base/2)  # upper left
# Project to the right by the height, and use short base for the far end
t3 = (rect_right_x + trap_h,  trap_short_base/2)  # upper right
t4 = (rect_right_x + trap_h, -trap_short_base/2)  # lower right

# Draw the trapezoid as a separate wire and combine
result = result.moveTo(*t1).lineTo(*t2).lineTo(*t3).lineTo(*t4).close()

# Extrude the 2D sketch
solid = result.extrude(rect_width)

# Export as STL
solid.val().exportStl("CoT_RS.stl")