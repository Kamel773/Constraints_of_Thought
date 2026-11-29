import cadquery as cq

# Dimensions (all units are consistent)
length = 1.23418
width = 0.617188
height = 0.75
cyl_height = 0.140625
cyl_diameter = 0.380469
cyl_radius = cyl_diameter / 2
pad = 0.118359

# Create main rectangular prism (lego block body)
lego = cq.Workplane("XY").box(length, width, height)

# Cylinder positions: offset from each lengthwise edge by 'pad', centered on width
cyl_y = 0  # centered on width
cyl_z = -height/2 - cyl_height/2  # cylinders attached at the bottom face

# X positions for the two cylinders
cyl1_x = -length/2 + pad + cyl_radius
cyl2_x = length/2 - pad - cyl_radius

# Add first cylinder
lego = lego.union(
    cq.Workplane("XY")
    .center(cyl1_x, cyl_y)
    .workplane(offset=cyl_z + height/2)  # go to bottom face, then below it
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Add second cylinder
lego = lego.union(
    cq.Workplane("XY")
    .center(cyl2_x, cyl_y)
    .workplane(offset=cyl_z + height/2)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
lego.val().exportStl("MCTS.stl")