import cadquery as cq
import math

# Parameters
outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
semi_cut_dia = 0.078654

# 1. Create hollow cylinder
cyl = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(height)
)

# 2. Create semi-circular profile at the midpoint
mid_z = height/2
semi_radius = semi_cut_dia/2
semi_circ = (
    cq.Workplane('XZ').workplane(offset=mid_z)
    .center(0, 0)
    .moveTo(-semi_radius, 0)
    .threePointArc((0, semi_radius), (semi_radius, 0))
    .lineTo(-semi_radius, 0)
    .close()
)

# 3. Extrude the semi-circle through the cylinder to create the cutting tool
# Extrude long enough to cut completely through
cut_length = outer_dia * 2
semi_cutter = semi_circ.extrude(cut_length, both=True)

# Subtract the semi-circular cut
result = cyl.cut(semi_cutter)

result.val().exportStl("MCTS_with_CoT.stl")