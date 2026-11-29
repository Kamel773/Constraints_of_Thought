import cadquery as cq
main_length = 0.75
main_height = 0.3
main_width = 0.015
ext_width = 0.15
ext_height = main_width
fillet_radius = 0.005
l_profile = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_height)
    .lineTo(main_length - ext_width, main_height)
    .lineTo(main_length - ext_width, main_height + ext_height)
    .lineTo(0, main_height + ext_height)
    .close()
)
bracket = l_profile.extrude(main_width)
# Fillet only edges where the fillet can be safely applied: exterior edges along Y or Z
bracket = bracket.edges("<Y or <Z").fillet(fillet_radius)
bracket.val().exportStl("MCTS_with_CoT.stl")