import cadquery as cq
import math

# Parameters
circle_diameter = 0.358436
circle_radius = circle_diameter / 2
rect_width = 0.592709   # Along X (width of thermometer stem)
rect_height = rect_width * 7  # Along Y (height of thermometer stem)
rect_length = rect_width      # For clarity: width = along X, height = along Y
extrude_depth = 0.029536
circle_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_edge = 0.048552

# Place circle center at (0, 0)
# Rectangle sits above circle, overlapping by 'circle_overlap' units
# Rectangle centered at X=0, so left/right = +/- rect_width/2
# The bottom of the rectangle is at Y = circle_radius - circle_overlap
rect_left = -rect_width / 2
rect_right = rect_width / 2
rect_bottom = circle_radius - circle_overlap
rect_top = rect_bottom + rect_height

# Start a new workplane
wp = cq.Workplane("XY")

# Draw base circle
wp = wp.circle(circle_radius)

# Draw rectangle stem, above circle, overlapping by 'circle_overlap'
rect_corners = [
    (rect_left, rect_bottom),
    (rect_right, rect_bottom),
    (rect_right, rect_top),
    (rect_left, rect_top)
]
wp = wp.polyline(rect_corners).close()

# Combine as a single closed sketch and extrude
result = wp.extrude(extrude_depth)

# Add the hole near the top edge of the rectangle
# Centered at X=0
# Y = rect_top - hole_offset_edge - hole_diameter/2 (center of hole)
hole_center_x = 0
hole_center_y = rect_top - hole_offset_edge - hole_diameter / 2
# The hole is normal to the Z face, so pick the top face and place hole
result = result.faces(">Z").workplane().center(hole_center_x, hole_center_y).hole(hole_diameter)

# Export result
result.val().exportStl("MCTS_with_Const.stl")
