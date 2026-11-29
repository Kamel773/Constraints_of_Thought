import cadquery as cq

# Parameters
length = 1.23418
width = 0.617188
height = 0.75
cyl_dia = 0.380469
cyl_height = 0.140625
cyl_pad = 0.118359
fillet_radius = 0.03

# Create the base rectangular prism
lego_base = cq.Workplane('XY').box(length, width, height)

# Fillet vertical edges (edges parallel to Z)
vertical_edges = (
    lego_base.edges('|Z')
)
lego_base = vertical_edges.fillet(fillet_radius)

# Positions for the two cylinders on the bottom
z_bottom = -height/2 - cyl_height/2
x1 = -length/2 + cyl_pad + cyl_dia/2
x2 = length/2 - cyl_pad - cyl_dia/2
y_center = 0

# Add first cylinder
lego_with_cyl1 = lego_base.union(
    cq.Workplane('XY')
    .center(x1, y_center)
    .workplane(offset=z_bottom)
    .circle(cyl_dia/2).extrude(cyl_height)
)

# Add second cylinder
lego_with_cyl2 = lego_with_cyl1.union(
    cq.Workplane('XY')
    .center(x2, y_center)
    .workplane(offset=z_bottom)
    .circle(cyl_dia/2).extrude(cyl_height)
)

lego_with_cyl2.val().exportStl("MCTS_with_CoT.stl")