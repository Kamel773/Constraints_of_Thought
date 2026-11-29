import cadquery as cq

# Parameters
base_length = 0.037173
height = 0.759401
thickness = 0.015931  # Extrusion thickness
wall_width = 0.015  # Reasonable wall width for the rack

# Points for the outer right triangle (right-angled at (0,0))
outer_pts = [
    (0, 0),
    (base_length, 0),
    (0, height),
    (0, 0)
]

# Points for the inner triangle (offset inwards by wall_width)
def offset_point(p, ox, oy):
    return (p[0] + ox, p[1] + oy)

# Calculate the normalized vectors for sides
import numpy as np
def unit(v):
    v = np.array(v)
    return v / np.linalg.norm(v)

# Side vectors
v_base = (base_length, 0)
v_height = (0, height)
v_hyp = (-base_length, height)
len_hyp = np.linalg.norm([base_length, height])

# Offset for each side, for inner triangle
# Base: offset up by wall_width
base_offset = (0, wall_width)
# Height: offset right by wall_width
height_offset = (wall_width, 0)
# Hypotenuse: offset inward perpendicular to hypotenuse
hyp_unit = unit([height, base_length])  # perpendicular to hypotenuse inward
hyp_offset = (wall_width * hyp_unit[0], wall_width * hyp_unit[1])

# Inner triangle points
inner_pt1 = offset_point((0, 0), height_offset[0], height_offset[1])
inner_pt2 = offset_point((base_length, 0), base_offset[0], base_offset[1])
inner_pt3 = offset_point((0, height), hyp_offset[0], hyp_offset[1])
inner_pts = [inner_pt1, inner_pt2, inner_pt3, inner_pt1]

# Create the hollow triangle sketch
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .polyline(inner_pts)
    .close()
    .extrude(thickness)
)

# Export as STL
result.val().exportStl("ToT.stl")