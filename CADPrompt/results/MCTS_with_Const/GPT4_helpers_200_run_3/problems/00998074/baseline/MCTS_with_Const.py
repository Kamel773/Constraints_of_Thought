import cadquery as cq
import math

# Parameters
circle_diameter = 0.358436
circle_radius = circle_diameter / 2
rect_width = 0.592709   # Along Y (height of thermometer)
rect_length = 0.192347  # Along X
rect_height = rect_width * 7  # 7x width
extrude_depth = 0.029536
circle_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_edge = 0.048552

# The bottom of the thermometer is the circle, rectangle 'above' it (along Y)
# Place circle center at (0, 0)
# Rectangle is placed so its bottom edge overlaps the circle by 'circle_overlap'
# So rectangle's bottom edge is at Y = circle_radius - circle_overlap
# Rectangle is centered horizontally at X=0, so left/right = +/- rect_length/2

rect_bottom = circle_radius - circle_overlap
rect_top = rect_bottom + rect_height
rect_left = -rect_length / 2
rect_right = rect_length / 2

# Start sketch
wp = cq.Workplane("XY")

# Draw the base circle
wp = wp.circle(circle_radius)

# Draw the rectangle above, overlapping the circle
rect_corners = [
    (rect_left, rect_bottom),
    (rect_right, rect_bottom),
    (rect_right, rect_top),
    (rect_left, rect_top)
]
wp = wp.polyline(rect_corners).close()

# Combine both profiles into a single closed region and extrude
result = wp.extrude(extrude_depth)

# Add the hole near the top of the rectangle
# The hole is centered horizontally at X=0
# Y position: rect_top - hole_offset_edge - hole_diameter/2 (center of hole)
hole_center_x = 0
hole_center_y = rect_top - hole_offset_edge - hole_diameter / 2
result = result.faces("<Z").workplane().center(hole_center_x, hole_center_y).hole(hole_diameter)

# Export
result.val().exportStl("MCTS_with_Const.stl")
