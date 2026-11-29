import cadquery as cq

outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness

pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(width)
)

box_size = outer_diameter
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, centered=(False, True, False))
    .translate((outer_diameter / 2, 0, 0))
)

result = pipe.cut(box)

result.val().exportStl("MCTS_with_Const.stl")
