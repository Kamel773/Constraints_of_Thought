import cadquery as cq
import math

# Parameters
outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
semi_cut_dia = 0.078654
semi_radius = semi_cut_dia / 2

# Step 1: Create the long, hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(height)
)

# Step 2: Cut a semi-circular shape with diameter 0.078654 units from the middle of the cylinder
# The 'middle' is interpreted as the midpoint along the length (Z axis), with the flat face of the cut facing the cylinder center
# We'll align the semi-circular cut such that its diameter is tangent to the outside of the cylinder, and it bisects the cylinder

# Create a full cylinder for the semi-circular cut
semi_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(semi_radius)
    .extrude(height)
)
# Intersect with a box to cut away half (get a semi-cylinder)
large = semi_radius * 2
box = (
    cq.Workplane("XY")
    .box(large, large, height, centered=[False, True, False])
    .translate((0, 0, 0))
)
semi_cylinder = semi_cyl.intersect(box)

# Position the semi-cylinder: center it in Z, move it so its flat face cuts through the central axis of the main cylinder
# The flat face (diameter) of the semi-cylinder should pass through the axis of the main cylinder
# Its curved part should extend outside the main cylinder
# Its flat face is at x=0; so we need to move it so x=0 aligns with the axis of the main cylinder
# But we want the semi-circular cut to be centered at Z=height/2
semi_cylinder = semi_cylinder.translate((0, 0, 0))

# Cut the semi-cylinder from the main cylinder
result = result.cut(semi_cylinder)

# Export
result.val().exportStl("MCTS_with_Const.stl")
