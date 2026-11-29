import cadquery as cq

vertical_length = 0.036
vertical_width = 0.0135
vertical_height = 0.9

horizontal_length = 0.24
horizontal_width = 0.0135
horizontal_thickness = 0.036

distance_from_top = 0.15

vertical = (
    cq.Workplane("XY")
    .box(vertical_length, vertical_width, vertical_height, centered=(True, True, False))
)

horizontal_z = vertical_height - distance_from_top - horizontal_thickness / 2

horizontal = (
    cq.Workplane("XY")
    .workplane(offset=horizontal_z)
    .box(horizontal_length, horizontal_width, horizontal_thickness, centered=(True, True, True))
)

result = vertical.union(horizontal)

result.val().exportStl("MCTS_with_Const.stl")
