import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
cut_diameter = 0.078654

# 1. Create the hollow cylinder
hollow_cyl = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(total_height)
)

# 2. Create the semi-circular cut shape (as a larger cylinder, then cut it in half)
# Place the cut so it is centered on the cylinder along Z
semi_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cut_diameter/2)
    .extrude(total_height + 0.02)  # extend slightly to ensure clean cut
    .translate((0, 0, -0.01))  # center with respect to main cylinder
)
# Cut the cylinder in half (make it semi-circular)
semi_cyl = semi_cyl.intersect(
    cq.Workplane("XY").box(cut_diameter, cut_diameter/2, total_height + 0.02, centered=(True, False, True)).translate((0, 0, -0.01))
)

# 3. Position the semi-circular cut so the flat face is vertical and cut through the center of the main cylinder
# The cut will be along the Y axis, so rotate if necessary
# No rotation needed if the flat face is already along Y=0

# 4. Subtract the semi-circular cut from the hollow cylinder
final_obj = hollow_cyl.cut(semi_cyl)

# 5. Export to STL
final_obj.val().exportStl("CoT.stl")
