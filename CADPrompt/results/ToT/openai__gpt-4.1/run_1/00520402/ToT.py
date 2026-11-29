import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
cut_diameter = 0.078654

# Create the hollow cylinder
cyl = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Create the semi-circular cut shape (a half cylinder)
# The cut will be centered along the height and X axis
cut_length = outer_diameter  # Ensure full cut through
semi_cyl = (
    cq.Workplane("XY")
    .workplane(offset=height / 2)
    .moveTo(0, 0)
    .center(0, 0)
    .circle(cut_diameter / 2)
    .extrude(cut_length)
    .translate((0, 0, 0))
)
# Cut only the top half: Intersect with a box
semi_cyl = semi_cyl.intersect(
    cq.Workplane("XY").box(cut_length * 2, cut_diameter, height, centered=(True, False, True)).translate((0, 0, height / 2))
)
# Position the semi-cylinder to cut the middle of the tube
# Rotate so its flat face cuts through the cylinder along Y axis
semi_cyl = semi_cyl.rotate((0, 0, 0), (1, 0, 0), 90)
semi_cyl = semi_cyl.translate((0, 0, height / 2))

# Cut the semi-cylinder from the main cylinder
tube_with_cut = cyl.cut(semi_cyl)

# Export result
result = tube_with_cut.val()
result.exportStl("ToT.stl")