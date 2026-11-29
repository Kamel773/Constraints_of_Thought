import cadquery as cq

vertical_length = 0.036
vertical_width = 0.0135
vertical_height = 0.9
crossbar_length = 0.24
crossbar_width = 0.0135
crossbar_extrude = 0.036
crossbar_offset_from_top = 0.15

stem = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

crossbar_center_z = vertical_height - crossbar_offset_from_top - (crossbar_extrude / 2)

crossbar = (
    cq.Workplane("XY")
    .workplane(offset=crossbar_center_z)
    .rect(crossbar_length, crossbar_width)
    .extrude(crossbar_extrude)
)

result = stem.union(crossbar)

result.val().exportStl("MCTS_with_Const.stl")
