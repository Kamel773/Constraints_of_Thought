import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
cut_diameter = 0.078654

# 1. Create the hollow cylinder
cylinder = (
    cq.Workplane('XY')
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(total_height)
)

# 2. Create the semi-circular cut shape
# We'll make the cutting shape as a full cylinder (for robustness), then cut half using a box.
cut_length = outer_diameter * 1.5  # Ensure it's long enough to fully cut
cut_cylinder = (
    cq.Workplane('XY')
    .center(0, 0)
    .circle(cut_diameter/2)
    .extrude(cut_length)
)
# Cut the cylinder in half with a box
semi_cut = (
    cut_cylinder
    .intersect(
        cq.Workplane('XY')
        .box(cut_diameter*2, cut_diameter, cut_length, centered=(True, False, True))
        .translate((0, 0, 0))
    )
)

# 3. Position the semi-circular cut so it passes through the center, perpendicular to cylinder axis
# Move the semi-cut to the middle of the main cylinder
semi_cut = semi_cut.translate((0, 0, total_height/2 - cut_length/2))

# 4. Subtract the semi-circular shape from the cylinder
result = cylinder.cut(semi_cut)

# 5. Export the result as STL
result.val().exportStl("CoT_RS.stl")
