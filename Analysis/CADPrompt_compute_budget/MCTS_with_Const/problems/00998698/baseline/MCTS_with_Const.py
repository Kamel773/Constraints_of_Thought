import cadquery as cq
import math

# Base rectangle dimensions
rect_w = 0.5
rect_h = 0.433013
extrude_thick = 0.125

# Determine triangle cut size so cuts form an octagon
# For a rectangle, removing equal right triangles of leg 'a' from each corner
# yields an octagon. The length 'a' is calculated so that the resulting profile is regular in terms of edge length.
# For a rectangle, octagon vertices: (a,0)-(w-a,0)-(w,a)-(w,h-a)-(w-a,h)-(a,h)-(0,h-a)-(0,a)
# The edge length is min(rect_w, rect_h) / (1 + math.sqrt(2)), but since the rectangle is not square, let's use the max possible cut that keeps all sides positive.

max_a_w = rect_w / 2
max_a_h = rect_h / 2
max_a = min(max_a_w, max_a_h)
# To keep the octagon as large as possible but all sides positive, use a fraction
# Let's use 0.075 for decent size corner cuts
cut_a = 0.075

# Define the 8 points in order (starting bottom left, CCW)
oct_pts = [
    (cut_a, 0),
    (rect_w - cut_a, 0),
    (rect_w, cut_a),
    (rect_w, rect_h - cut_a),
    (rect_w - cut_a, rect_h),
    (cut_a, rect_h),
    (0, rect_h - cut_a),
    (0, cut_a),
]

# Center the profile on the XY plane
center_x = rect_w / 2
center_y = rect_h / 2
oct_pts_centered = [ (x - center_x, y - center_y) for x, y in oct_pts ]

# Make the octagonal surface
result = cq.Workplane("XY").polyline(oct_pts_centered).close().extrude(extrude_thick)

# Prepare to add hexagonal legs at two ends
# Hexagon diameter (distance across flats)
hex_dia = 0.5
hex_height = 0.75

# The two ends are at the center of the short sides of the octagon
# y = +/- (rect_h/2)
# The surface top is at z = extrude_thick

y_pos = rect_h/2 - cut_a/2

# Place hexagons on the (X, Y) plane at both ends
hex_centers = [ (0, y_pos), (0, -y_pos) ]

for cx, cy in hex_centers:
    # Draw regular hexagon on top of surface
    hexagon = (
        cq.Workplane("XY")
        .center(cx, cy)
        .workplane(offset=extrude_thick)
        .polygon(6, hex_dia)
        .extrude(hex_height)
    )
    result = result.union(hexagon)

result.val().exportStl("MCTS_with_Const.stl")
