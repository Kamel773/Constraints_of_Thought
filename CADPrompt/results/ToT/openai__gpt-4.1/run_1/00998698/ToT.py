import cadquery as cq
import math

# Rectangle dimensions
rect_w = 0.5
rect_h = 0.433013
extrude_thick = 0.125

# For octagon: cut right triangles at each corner
# The distance to cut: calculate so the diagonal between cut corners makes octagon
cut_size = min(rect_w, rect_h) * 0.125  # proportional, tweakable

# Rectangle corners
p1 = (rect_w/2, rect_h/2)
p2 = (rect_w/2, -rect_h/2)
p3 = (-rect_w/2, -rect_h/2)
p4 = (-rect_w/2, rect_h/2)

# Points for octagonal face (in order, CCW):
oct_pts = [
    (p1[0]-cut_size, p1[1]),
    (p1[0], p1[1]-cut_size),
    (p2[0], p2[1]+cut_size),
    (p2[0]-cut_size, p2[1]),
    (p3[0]+cut_size, p3[1]),
    (p3[0], p3[1]+cut_size),
    (p4[0], p4[1]-cut_size),
    (p4[0]+cut_size, p4[1])
]

# Create the octagonal surface
base = (
    cq.Workplane("XY")
    .polyline(oct_pts)
    .close()
    .extrude(extrude_thick)
)

# Hex column dimensions
hex_diam = 0.5
hex_radius = hex_diam / 2
hex_height = 0.75

# Place hexagons centered on left/right of octagon
# Center points: midpoints of left and right edges
oct_left = ((-rect_w/2), 0)
oct_right = ((rect_w/2), 0)

# Extrude hex columns DOWN from top face (since desk is inverted)

# Left hex column
left_hex = (
    cq.Workplane("XY")
    .moveTo(oct_left[0], oct_left[1])
    .polygon(6, hex_diam)
    .extrude(hex_height)
)

# Right hex column
right_hex = (
    cq.Workplane("XY")
    .moveTo(oct_right[0], oct_right[1])
    .polygon(6, hex_diam)
    .extrude(hex_height)
)

# Combine all parts
result = base.union(left_hex).union(right_hex)

# Export
result.val().exportStl("ToT.stl")