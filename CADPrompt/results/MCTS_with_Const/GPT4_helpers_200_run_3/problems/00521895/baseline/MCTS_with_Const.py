import cadquery as cq
# Create the rectangular prism
length = 1.0
width = 0.75
height = 0.75
prism = cq.Workplane('XY').box(length, width, height)
# Create the hollow cylinder
outer_dia = 0.5
inner_dia = 0.4
cyl_height = height
cyl = (
    cq.Workplane('XY')
    .center(0, 0)
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(cyl_height)
)
# Position the hollow cylinder at the center of the rectangular prism's top face
cyl = cyl.translate((0, 0, height/2))
# Combine the prism and the hollow cylinder
result = prism.union(cyl)
result.val().exportStl("MCTS_with_Const.stl")