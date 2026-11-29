import cadquery as cq
import math
rect_x = 0.5
rect_y = 0.433013
cut = 0.0625
# Create points for the octagonal surface
oct_points = [
    (-rect_x/2 + cut, -rect_y/2),
    ( rect_x/2 - cut, -rect_y/2),
    ( rect_x/2, -rect_y/2 + cut),
    ( rect_x/2,  rect_y/2 - cut),
    ( rect_x/2 - cut,  rect_y/2),
    (-rect_x/2 + cut,  rect_y/2),
    (-rect_x/2,  rect_y/2 - cut),
    (-rect_x/2, -rect_y/2 + cut)
]
# Draw the octagonal surface
wp = cq.Workplane("XY").polyline(oct_points).close()
main_body = wp.extrude(0.125)
# Hexagonal columns
hex_dia = 0.5
main_thickness = 0.125
hex_centers = [(-rect_x/2, 0), (rect_x/2, 0)]
result = main_body
for cx, cy in hex_centers:
    hexagon = (
        cq.Workplane("XY")
        .moveTo(cx, cy)
        .polygon(6, hex_dia)
        .workplane(offset=main_thickness)
        .extrude(0.75)
    )
    result = result.union(hexagon)
result.val().exportStl("MCTS_with_Const.stl")
