import cadquery as cq
main_length = 0.75
main_width = 0.015
main_height = 0.3
ext_width = 0.15
ext_height = main_width
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0, main_height)
    .lineTo(ext_width, main_height)
    .lineTo(ext_width, main_height - ext_height)
    .lineTo(main_length, main_height - ext_height)
    .lineTo(main_length, 0)
    .close()
)
result = profile.extrude(main_width)
result.val().exportStl("MCTS_with_Const.stl")