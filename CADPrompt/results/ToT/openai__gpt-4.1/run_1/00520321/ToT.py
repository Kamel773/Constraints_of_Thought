import cadquery as cq

# Dimensions
length = 1.23418
width = 0.617188
height = 0.75

cyl_diameter = 0.380469
cyl_radius = cyl_diameter / 2
cyl_height = 0.140625

padding = 0.118359

# Calculate positions for cylinder centers
usable_length = length - 2 * padding
cyl_center_distance = usable_length - cyl_diameter
first_cyl_x = - (cyl_center_distance / 2)
second_cyl_x = (cyl_center_distance / 2)

# The y position is centered, z is on the bottom face
cyl_y = 0
cyl_z = -height / 2 - cyl_height / 2

# Create base block
lego = cq.Workplane("XY").box(length, width, height)

# Add first cylinder
lego = lego.union(
    cq.Workplane("XY")
    .center(first_cyl_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Add second cylinder
lego = lego.union(
    cq.Workplane("XY")
    .center(second_cyl_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export the result
lego.val().exportStl("ToT.stl")