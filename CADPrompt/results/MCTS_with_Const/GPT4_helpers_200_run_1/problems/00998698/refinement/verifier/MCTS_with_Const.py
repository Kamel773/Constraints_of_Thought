import cadquery as cq
import math

#--- PARAMETERS ---#
rect_x = 0.5
rect_y = 0.433013
trim = 0.0625  # amount to cut from each corner along each edge
surf_thickness = 0.125
hex_dia = 0.5
hex_height = 0.75

#--- CREATE OCTAGONAL SURFACE ---#
# Original rectangle corners
corners = [
    (-rect_x/2, -rect_y/2),
    ( rect_x/2, -rect_y/2),
    ( rect_x/2,  rect_y/2),
    (-rect_x/2,  rect_y/2)
]
# Octagon points: trim each rectangle corner with two points
pts = [
    (corners[0][0] + trim, corners[0][1]),
    (corners[0][0], corners[0][1] + trim),
    (corners[1][0], corners[1][1] + trim),
    (corners[1][0] - trim, corners[1][1]),
    (corners[2][0] - trim, corners[2][1]),
    (corners[2][0], corners[2][1] - trim),
    (corners[3][0], corners[3][1] - trim),
    (corners[3][0] + trim, corners[3][1])
]
# Extrude octagonal surface upwards by surf_thickness
result = cq.Workplane("XY").polyline(pts).close().extrude(surf_thickness)

#--- PLACE HEXAGONAL LEGS ---#
# Hexagons must be centered at the midpoints of the two short edges (Y direction)
# After trimming, the short edge midpoint X coords are at +/- (rect_x/2 - trim/2)
hex1_center = (-rect_x/2 + trim/2, 0)
hex2_center = ( rect_x/2 - trim/2, 0)

# Place and extrude hex columns from the bottom face of the surface (Z=0)
# Outwards: downwards from the top surface, so we'll extrude in negative Z
hex1 = (
    cq.Workplane("XY")
    .center(hex1_center[0], hex1_center[1])
    .polygon(6, hex_dia)
    .extrude(-hex_height)
)
hex2 = (
    cq.Workplane("XY")
    .center(hex2_center[0], hex2_center[1])
    .polygon(6, hex_dia)
    .extrude(-hex_height)
)

# Union the hex columns to the octagonal surface
result = result.union(hex1).union(hex2)

result.val().exportStl("MCTS_with_Const.stl")
