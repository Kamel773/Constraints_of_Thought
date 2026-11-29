import cadquery as cq

# Dimensions (in units)
length = 1.23418
width = 0.617188  # half of length
height = 0.75

cyl_height = 0.140625
cyl_diameter = 0.380469
cyl_radius = cyl_diameter / 2

padding = 0.118359  # distance from each cylinder's center to the nearest edge along the length

# Compute Y coordinate for cylinders (centered along width, at bottom)
cyl_y = 0  # centered on y
cyl_z = -height/2 - cyl_height/2  # bottom of box, cylinders below

# X positions for the two cylinders
cyl1_x = -length/2 + padding + cyl_radius
cyl2_x =  length/2 - padding - cyl_radius

# Create the block
lego = cq.Workplane("XY").box(length, width, height)

# Add the two bottom cylinders
lego = lego.union(
    cq.Workplane("XY")
    .center(cyl1_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)
lego = lego.union(
    cq.Workplane("XY")
    .center(cyl2_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
lego.val().exportStl("ToT.stl")