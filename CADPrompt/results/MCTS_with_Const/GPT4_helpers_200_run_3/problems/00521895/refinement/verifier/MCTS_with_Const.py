import cadquery as cq
length = 1.0
width = 0.75
height = 0.75
prism = cq.Workplane('XY').box(length, width, height)
outer_dia = 0.5
inner_dia = 0.4
cyl_height = height
cyl = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(cyl_height)
)
cyl = cyl.translate((0, 0, height/2))
result = prism.union(cyl)
result.val().exportStl("MCTS_with_Const.stl")