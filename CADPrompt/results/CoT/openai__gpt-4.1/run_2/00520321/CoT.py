import cadquery as cq

# Dimensions
total_length = 1.23418
width = 0.617188
height = 0.75

cyl_height = 0.140625
cyl_dia = 0.380469
cyl_radius = cyl_dia / 2

edge_padding = 0.118359

# Create rectangular prism (the main body)
lego = cq.Workplane("XY").box(total_length, width, height)

# Calculate the x-positions for the two cylinders
# Each cylinder center is spaced by edge_padding from each end along the length
cyl_center_offset = (total_length / 2) - edge_padding - cyl_radius

# The cylinders are at the bottom face of the block
cyl_z = -(height/2) - (cyl_height/2)

# Create the two cylinders symmetrically along the X axis, centered in Y
for x_sign in [-1, 1]:
    lego = lego.union(
        cq.Workplane("XY")
        .center(x_sign * cyl_center_offset, 0)
        .transformed(offset=(0, 0, cyl_z))
        .circle(cyl_radius)
        .extrude(cyl_height)
    )

lego.val().exportStl("CoT.stl")
