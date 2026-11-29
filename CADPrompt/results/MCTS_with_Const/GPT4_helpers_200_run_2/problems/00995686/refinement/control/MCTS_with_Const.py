import cadquery as cq

outer_dia = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_dia = outer_dia - 2 * wall_thickness

hollow_cyl = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(width)
)

box_size = outer_dia
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, combine=False)
    .translate((outer_dia / 2, 0, width / 2))
)

result = hollow_cyl.cut(box)

result.val().exportStl("MCTS_with_Const.stl")
