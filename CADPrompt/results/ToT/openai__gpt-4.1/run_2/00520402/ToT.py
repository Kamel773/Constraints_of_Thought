import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
cut_diameter = 0.078654

# Create the hollow cylinder
tube = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Create the semi-circular cut shape
# The semi-cylinder will be placed so it cuts through the middle of the tube
cut_length = outer_diameter * 1.2  # Make the cut long enough to go through the tube
semi_cylinder = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .circle(cut_diameter / 2)
    .extrude(cut_length)
    .translate((0, 0, height / 2 - cut_length / 2))
)
# Now cut it in half to make it a semi-cylinder
semi_cylinder = semi_cylinder.intersect(
    cq.Workplane("YZ").box(cut_diameter, cut_length, cut_diameter, centered=(True, True, False)).translate((0, 0, 0))
)
# Position the semi-cylinder so it cuts from the middle of the tube (cut along X, centered)
semi_cylinder = semi_cylinder.rotate((0, 0, 0), (1, 0, 0), 90).translate((0, 0, height / 2))

# Subtract the semi-cylinder from the tube
result = tube.cut(semi_cylinder)

# Export as STL
result.val().exportStl("ToT.stl")