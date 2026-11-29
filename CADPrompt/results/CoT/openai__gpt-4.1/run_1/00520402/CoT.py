import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
cut_diameter = 0.078654

# 1. Create the hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# 2. Create the semi-circular cut shape
# The cut will be a cylinder (for the semi-circular cut), then half cut away
# Place the cut shape so it intersects the cylinder at its mid-height and is oriented correctly
cut_length = outer_diameter  # Sufficient to cut through
cut_cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cut_diameter / 2)
    .extrude(cut_length)
    .translate((0, 0, height/2 - cut_diameter/2))
)
# Cut only half (semi-circular): use a box to split
semi_cut = (
    cut_cylinder
    .intersect(
        cq.Workplane("XY")
        .box(cut_diameter, cut_diameter, cut_length, centered=(True, False, True))
        .translate((0, 0, height/2))
    )
)

# 3. Position the semi-circular cut so it removes material from the side of the main cylinder at its middle
# We'll rotate it so it is aligned along X (side cut) and move it so it intersects the cylinder
semi_cut = semi_cut.rotate((0,0,0), (1,0,0), 90)
semi_cut = semi_cut.translate((0, outer_diameter/2, 0))

# 4. Subtract the semi-circular cut from the cylinder
result = cylinder.cut(semi_cut)

# 5. Export
result.val().exportStl("CoT.stl")
