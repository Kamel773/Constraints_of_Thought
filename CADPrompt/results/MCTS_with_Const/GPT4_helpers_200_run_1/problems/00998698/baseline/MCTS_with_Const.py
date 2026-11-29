import cadquery as cq
import math

# Rectangle dimensions
rect_x = 0.5
rect_y = 0.433013

# Amount to cut from corners to make octagon
# To get an octagon from a rectangle, cut right triangles from each corner
# Let us cut triangles with legs of 0.0625 units (small but visible, not too much)
trim = 0.0625

# Define rectangle corners
corners = [
    (-rect_x/2, -rect_y/2),
    ( rect_x/2, -rect_y/2),
    ( rect_x/2,  rect_y/2),
    (-rect_x/2,  rect_y/2)
]

# Build octagon points
# Each corner is trimmed by trim along both axes
pts = [
    (corners[0][0]+trim, corners[0][1]),
    (corners[0][0],      corners[0][1]+trim),
    (corners[1][0],      corners[1][1]+trim),
    (corners[1][0]-trim, corners[1][1]),
    (corners[2][0]-trim, corners[2][1]),
    (corners[2][0],      corners[2][1]-trim),
    (corners[3][0],      corners[3][1]-trim),
    (corners[3][0]+trim, corners[3][1])
]

# Build the octagonal surface
wp = cq.Workplane("XY").polyline(pts).close().extrude(0.125)

# The top and bottom faces (for placing hexagonal legs)
# We'll place hex columns centered at the middle of each short edge
# Find the center of each short edge (the y-edges, since y < x)
hex_dia = 0.5
hex_height = 0.75

oct_thickness = 0.125

# Two locations: left and right along X, at y=0, z=oct_thickness/2 (top surface)
hex1_center = (-rect_x/2 + trim/2, 0, oct_thickness/2)
hex2_center = ( rect_x/2 - trim/2, 0, oct_thickness/2)

# Add left hex column
hex1 = (
    cq.Workplane("XY")
    .center(hex1_center[0], hex1_center[1])
    .workplane(offset=oct_thickness/2)
    .polygon(6, hex_dia)
    .extrude(hex_height)
)

# Add right hex column
hex2 = (
    cq.Workplane("XY")
    .center(hex2_center[0], hex2_center[1])
    .workplane(offset=oct_thickness/2)
    .polygon(6, hex_dia)
    .extrude(hex_height)
)

# Union all
result = wp.union(hex1).union(hex2)

result.val().exportStl("MCTS_with_Const.stl")