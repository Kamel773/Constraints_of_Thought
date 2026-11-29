import cadquery as cq
from math import sqrt

# Step 1: Draw the base rectangle
rect_w = 0.5
rect_h = 0.433013
thickness = 0.125

# Step 2: Cut small right-angle triangles from each corner to make an octagon
# Let's use d = 0.0625 (1/8) units from each edge
trim = 0.0625

# Define the 8 points of the octagon (starting from lower left, CCW)
oct_pts = [
    (trim, 0),
    (rect_w - trim, 0),
    (rect_w, trim),
    (rect_w, rect_h - trim),
    (rect_w - trim, rect_h),
    (trim, rect_h),
    (0, rect_h - trim),
    (0, trim)
]

oct_surface = (
    cq.Workplane("XY")
    .polyline(oct_pts + [oct_pts[0]])
    .close()
    .extrude(thickness)
)

# Step 3: Place the two large hexagonal legs
# Hexagon diameter = 0.5 units
hex_d = 0.5
hex_r = hex_d / 2
hex_height = 0.75

# Place hexagons centered at both short sides of the surface (left and right ends)
# The center Y for the surface is rect_h/2
# The X offset for the hexagons: center at x=0 (left), x=rect_w (right)

hex1 = (
    cq.Workplane("XY")
    .center(0, rect_h/2)
    .polygon(6, hex_d)
    .extrude(hex_height)
)
hex2 = (
    cq.Workplane("XY")
    .center(rect_w, rect_h/2)
    .polygon(6, hex_d)
    .extrude(hex_height)
)

# Combine all parts
result = oct_surface.union(hex1).union(hex2)

# Export
result.val().exportStl("CoT_RS.stl")