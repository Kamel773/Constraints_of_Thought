import cadquery as cq
cylinder_diameter = 0.6
cylinder_height = 1.5
cut_length = 0.235
cut_width = cylinder_diameter
cut_height = 0.292
result = cq.Workplane('XY').circle(cylinder_diameter / 2).extrude(cylinder_height)
box_center_z = cylinder_height - (cut_length / 2)
cut_box = (
    cq.Workplane('XY')
    .center(0, 0)
    .box(cut_height, cut_width, cut_length, centered=(True, True, False))
    .translate((0, 0, box_center_z))
)
result = result.cut(cut_box)
result.val().exportStl("MCTS_with_Const.stl")