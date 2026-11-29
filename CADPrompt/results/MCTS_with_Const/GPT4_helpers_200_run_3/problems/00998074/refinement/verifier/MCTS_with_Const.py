import cadquery as cq
import math

# Parameters
d_circle = 0.358436
r_circle = d_circle / 2
rect_width = 0.592709       # Along Y (vertical, thermometer 'tube')
rect_length = 0.192347     # Along X (horizontal, tube thickness)
rect_height = rect_width * 7  # 7x width
extrude_depth = 0.029536
circle_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_edge = 0.048552

# The circle is at (0, 0)
# The rectangle is centered at X=0, its bottom at Y = r_circle - circle_overlap
# Rectangle vertical range: rect_bottom to rect_top
rect_left = -rect_length / 2
rect_right = rect_length / 2
rect_bottom = r_circle - circle_overlap
rect_top = rect_bottom + rect_height

# Begin sketch
wp = cq.Workplane("XY")
# Circle for bulb
wp = wp.circle(r_circle)
# Rectangle for tube
rect_pts = [
    (rect_left, rect_bottom),
    (rect_right, rect_bottom),
    (rect_right, rect_top),
    (rect_left, rect_top)
]
wp = wp.polyline(rect_pts).close()
# Extrude 2D sketch
result = wp.extrude(extrude_depth)
# Add hole near top of rectangle
dist_from_top = hole_offset_edge + hole_diameter / 2
hole_center_x = 0
hole_center_y = rect_top - dist_from_top
# The hole is a through hole, place workplane on bottom face (<Z), center at hole location
result = result.faces("<Z").workplane().center(hole_center_x, hole_center_y).hole(hole_diameter)
# Export final solid
result.val().exportStl("MCTS_with_Const.stl")
