import cadquery as cq

# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_diameter = 0.380469
cyl_radius = cyl_diameter / 2
cyl_height = 0.140625
padding = 0.118359

# Create base block (rectangular prism)
lego_block = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Calculate positions for two cylinders
# Along the length axis (X):
# The two cylinders are symmetrically placed, with a padding from each end
# Their centers are at:
# x1 = -((length/2) - padding - cyl_radius)
# x2 = +((length/2) - padding - cyl_radius)
x_offset = (length / 2) - padding - cyl_radius
y_center = 0
z_bottom = -(height / 2) - (cyl_height / 2)  # Place at bottom face of prism

# Add first cylinder
lego_block = (
    lego_block.union(
        cq.Workplane("XY")
        .center(-x_offset, y_center)
        .workplane(offset=z_bottom)
        .circle(cyl_radius)
        .extrude(cyl_height)
    )
)

# Add second cylinder
lego_block = (
    lego_block.union(
        cq.Workplane("XY")
        .center(x_offset, y_center)
        .workplane(offset=z_bottom)
        .circle(cyl_radius)
        .extrude(cyl_height)
    )
)

# Export as STL
lego_block.val().exportStl("CoT_RS.stl")