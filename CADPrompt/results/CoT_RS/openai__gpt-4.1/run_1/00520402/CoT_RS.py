import cadquery as cq

# Parameters
height = 0.75
outer_diam = 0.078575
inner_diam = 0.058318
cut_diam = 0.078654

# 1. Create hollow cylinder
tube = (
    cq.Workplane("XY")
    .circle(outer_diam/2).circle(inner_diam/2)
    .extrude(height)
)

# 2. Create the semi-circular cutout shape (as a cylinder)
# The cut needs to be centered along the tube's height
# We'll make the cut cylinder slightly longer than the tube to ensure a full cut
cut_length = height + 0.02
cut_cyl = (
    cq.Workplane("XY")
    .circle(cut_diam/2)
    .extrude(cut_length)
)

# 3. Position the cutout so that only the upper half of the semi-cylinder cuts through the tube
# Move it so its center is at the mid-height of the tube
# Raise it by half its diameter so the flat face sits at the tube's axis
cut_cyl = (
    cut_cyl
    .translate((0, 0, height/2))
    .translate((0, cut_diam/2, 0))
)

# 4. Cut the semi-cylinder from the tube
result = tube.cut(cut_cyl)

# 5. Export
result.val().exportStl("CoT_RS.stl")
