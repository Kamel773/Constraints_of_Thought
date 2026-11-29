import cadquery as cq
import math

rect_x = 0.5
rect_y = 0.433013
trim = 0.0625

def octagon_points(rx, ry, trim):
    c = [(-rx/2, -ry/2), (rx/2, -ry/2), (rx/2, ry/2), (-rx/2, ry/2)]
    pts = [
        (c[0][0]+trim, c[0][1]),
        (c[0][0], c[0][1]+trim),
        (c[1][0], c[1][1]+trim),
        (c[1][0]-trim, c[1][1]),
        (c[2][0]-trim, c[2][1]),
        (c[2][0], c[2][1]-trim),
        (c[3][0], c[3][1]-trim),
        (c[3][0]+trim, c[3][1])
    ]
    return pts

pts = octagon_points(rect_x, rect_y, trim)
oct_thickness = 0.125
wp = cq.Workplane("XY").polyline(pts).close().extrude(oct_thickness)

hex_dia = 0.5
hex_height = 0.75

# Placement of hex legs: centered at short edges (left/right along X)
# The center should be at (\pm(rect_x/2 - trim/2), 0), so the flats of the hex align with the surface edge
hx_off = rect_x/2 - trim/2
hex1_center = (-hx_off, 0)
hex2_center = (hx_off, 0)

# Build hex legs
hex1 = (
    cq.Workplane("XY")
    .center(hex1_center[0], hex1_center[1])
    .workplane(offset=oct_thickness)
    .polygon(6, hex_dia)
    .extrude(hex_height)
)
hex2 = (
    cq.Workplane("XY")
    .center(hex2_center[0], hex2_center[1])
    .workplane(offset=oct_thickness)
    .polygon(6, hex_dia)
    .extrude(hex_height)
)

result = wp.union(hex1).union(hex2)
result.val().exportStl("MCTS_with_Const.stl")
