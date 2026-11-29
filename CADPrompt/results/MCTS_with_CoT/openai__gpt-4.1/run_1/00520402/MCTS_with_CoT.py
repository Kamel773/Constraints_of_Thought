import cadquery as cq
import math

# Parameters
outer_dia = 0.078575
inner_dia = 0.058318
cyl_height = 0.75
semi_cut_dia = 0.078654

# 1. Create hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(cyl_height)
)

# 2. Create semi-circular profile at the midpoint of the cylinder
# Place the semi-circle so its flat edge is tangent to the bottom (Y axis)
# The semi-circle will be used as a cutting profile
semi_radius = semi_cut_dia / 2

# The semi-circular profile is created on a plane perpendicular to the cylinder (XZ plane at mid-height)
# The semi-circle is centered on the cylinder axis, with its diameter along the X axis
cut_profile = (
    cq.Workplane("XZ")
    .center(0, cyl_height / 2)
    .moveTo(-semi_radius, 0)
    .threePointArc((0, semi_radius), (semi_radius, 0))
    .lineTo(-semi_radius, 0)
    .close()
)

# 3. Extrude (cut) the profile through the cylinder (along Y direction)
# Extrude (cut) sufficiently in both directions to completely remove the section
cut_solid = cut_profile.extrude(outer_dia, both=True)

# Subtract the cut from the hollow cylinder
final = result.cut(cut_solid)

final.val().exportStl("MCTS_with_CoT.stl")