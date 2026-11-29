import cadquery as cq

length = 1.23418
width = 0.617188
height = 0.75
cyl_dia = 0.380469
cyl_height = 0.140625
cyl_padding = 0.118359
fillet_radius = 0.04

lego = cq.Workplane("XY").box(length, width, height)

# Select all edges for fillet
lego = lego.edges().fillet(fillet_radius)

cyl_z = -height/2 - cyl_height/2
cyl1_x = -length/2 + cyl_padding
cyl2_x = length/2 - cyl_padding
cyl_y = 0

cyl1 = cq.Workplane("XY").center(cyl1_x, cyl_y).workplane(offset=cyl_z).circle(cyl_dia/2).extrude(cyl_height)
cyl2 = cq.Workplane("XY").center(cyl2_x, cyl_y).workplane(offset=cyl_z).circle(cyl_dia/2).extrude(cyl_height)

result = lego.union(cyl1).union(cyl2)

result.val().exportStl("MCTS_with_CoT.stl")