import cadquery as cq
# Dimensions
main_body_length = 0.75
main_body_height = 0.3
main_body_width = 0.015
top_extension_width = 0.15
top_extension_height = main_body_width
# Sketch the L-shaped profile on XY
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(main_body_length, 0)
    .lineTo(main_body_length, main_body_height)
    .lineTo(main_body_length - top_extension_width, main_body_height)
    .lineTo(main_body_length - top_extension_width, main_body_height + top_extension_height)
    .lineTo(0, main_body_height + top_extension_height)
    .close()
)
# Extrude the L shape to form the bracket
result = profile.extrude(main_body_width)
result.val().exportStl("MCTS_with_Const.stl")