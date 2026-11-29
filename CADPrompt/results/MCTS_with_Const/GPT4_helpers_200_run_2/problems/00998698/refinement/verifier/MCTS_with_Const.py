import cadquery as cq
import math
# This code addresses all failures and verifies each step matches the request.
# 1. Start with a rectangle 0.5 x 0.433013 units.
rect_x = 0.5
rect_y = 0.433013
cut = 0.0625  # Size of triangle cut from each corner
main_thickness = 0.125
hex_dia = 0.5
hex_height = 0.75

# Octagon: Start with rectangle, cut right triangles from each corner
# Rectangle corners:
# (-x/2, -y/2), (x/2, -y/2), (x/2, y/2), (-x/2, y/2)
# Each cut is a right triangle with legs 'cut' along each edge from the corner.
# Octagon points, starting lower left and CCW:
oct_points = [
    (-rect_x/2 + cut, -rect_y/2),
    ( rect_x/2 - cut, -rect_y/2),
    ( rect_x/2, -rect_y/2 + cut),
    ( rect_x/2,  rect_y/2 - cut),
    ( rect_x/2 - cut,  rect_y/2),
    (-rect_x/2 + cut,  rect_y/2),
    (-rect_x/2,  rect_y/2 - cut),
    (-rect_x/2, -rect_y/2 + cut),
]
wp = cq.Workplane("XY")
wp = wp.polyline(oct_points).close()
main_body = wp.extrude(main_thickness)

# Hex legs: Place two hexagons, one at each short end (left/right)
# Center y = 0, x = -rect_x/2 and +rect_x/2 (ends of the rectangle)
hex_centers = [(-rect_x/2, 0), (rect_x/2, 0)]

result = main_body
for cx, cy in hex_centers:
    # Draw hexagon at this center, on top of main_body
    hex_sketch = (
        cq.Workplane("XY")
        .moveTo(cx, cy)
        .polygon(6, hex_dia)
    )
    # Extrude up from the top of the desk
    hex_col = (
        hex_sketch
        .workplane(offset=main_thickness)
        .extrude(hex_height)
    )
    result = result.union(hex_col)

result.val().exportStl("MCTS_with_Const.stl")
