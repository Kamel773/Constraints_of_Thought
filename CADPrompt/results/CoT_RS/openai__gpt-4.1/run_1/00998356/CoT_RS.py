import cadquery as cq
import math

# Parameters
base_length = 1.19143
height = 0.85714
corner_radius = 0.094286
corner_outer_diameter = 0.214604
hole_diameter = 0.094286
extrude_height = 0.085714

# Triangle vertices (isosceles, base on X axis, centered)
v1 = (-base_length / 2, 0)
v2 = (base_length / 2, 0)
v3 = (0, height)

# Top flat edge: cut off the tip at height close to, but less than, 'height'
flat_cut_height = height - 0.05  # 0.05 units below top
flat_cut_half_width = 0.15  # arbitrary (less than half base)

# Start sketching triangle with top cut
triangle = (
    cq.Workplane("XY")
    .moveTo(*v1)
    .lineTo(*v2)
    .lineTo(flat_cut_half_width, flat_cut_height)
    .lineTo(-flat_cut_half_width, flat_cut_height)
    .close()
)

# Extrude BEFORE filleting and holes
solid = triangle.extrude(extrude_height)

# Fillet bottom corners (v1 and v2)
# Use vertices with Y == 0 (bottom-most after extrusion)
solid = solid.faces("<Z").vertices("<Y").fillet(corner_radius)

# Add holes near each corner (through, so extrude_height+0.01)
hole_offset = 0.15
hole_positions = [
    (v1[0] + hole_offset, v1[1] + hole_offset),
    (v2[0] - hole_offset, v2[1] + hole_offset),
    (0, flat_cut_height - hole_offset)
]
for pos in hole_positions:
    solid = solid.faces('>Z').workplane().center(pos[0], pos[1]).hole(hole_diameter)

# Cut a rectangular section from the top flat edge
rect_cut_width = 0.2
rect_cut_height = 0.07
rect_cut_depth = extrude_height + 0.01
rect_cut_center_y = flat_cut_height - (rect_cut_height / 2)
solid = solid.cut(
    cq.Workplane("XY")
    .center(0, rect_cut_center_y)
    .rect(rect_cut_width, rect_cut_height)
    .extrude(rect_cut_depth)
)

# Cut a cylindrical hole near the base center
base_cyl_hole_center = (0, 0.13)
base_cyl_hole_dia = 0.14
solid = solid.cut(
    cq.Workplane("XY")
    .center(*base_cyl_hole_center)
    .circle(base_cyl_hole_dia / 2)
    .extrude(extrude_height + 0.01)
)

# Rotate and translate final part as desired
# Example: rotate 180 deg about X, move up to Z=0
final = solid.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, extrude_height / 2))

# Export
final.val().exportStl("CoT_RS.stl")
