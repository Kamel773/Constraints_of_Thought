import cadquery as cq

# Lego-like block dimensions
length = 1.23418
width = 0.617188  # half of length
height = 0.75

# Cylinder (stud) dimensions
cyl_diameter = 0.380469
cyl_radius = cyl_diameter / 2
cyl_height = 0.140625

# Padding from edge along the length
padding = 0.118359

# Calculate positions for the two cylinders (studs)
# Place them symmetrically along the length, centered along the width
# The x positions are:
#   left_cyl_x = -length/2 + padding + cyl_radius
#   right_cyl_x = +length/2 - padding - cyl_radius
left_cyl_x = -length/2 + padding + cyl_radius
right_cyl_x = length/2 - padding - cyl_radius
cyl_y = 0  # centered on y axis
cyl_z = -height/2 - cyl_height/2  # bottom of prism, so base of cylinder flush with bottom face

# Create the base block
block = cq.Workplane("XY").box(length, width, height)

# Create both cylinders and combine with block
lego_block = (
    block
    .union(
        cq.Workplane("XY")
        .center(left_cyl_x, cyl_y)
        .workplane(offset=cyl_z)
        .circle(cyl_radius)
        .extrude(cyl_height)
    )
    .union(
        cq.Workplane("XY")
        .center(right_cyl_x, cyl_y)
        .workplane(offset=cyl_z)
        .circle(cyl_radius)
        .extrude(cyl_height)
    )
)

# Export as STL
lego_block.val().exportStl("CoT_RS.stl")
