import cadquery as cq
# Dimensions
main_length = 0.75
main_height = 0.3
main_width = 0.015
ext_width = 0.15
ext_height = main_width
# Draw L-shaped profile on XY plane
profile = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_height)
    .lineTo(main_length - ext_width, main_height)
    .lineTo(main_length - ext_width, main_height + ext_height)
    .lineTo(main_length - ext_width - 0.0001, main_height + ext_height) # Slight offset to avoid zero-width edge
    .lineTo(0, main_height + ext_height)
    .lineTo(0, 0)
    .close()
)
result = profile.extrude(main_width)
result.val().exportStl("MCTS_with_Const.stl")