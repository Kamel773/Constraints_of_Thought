import cadquery as cq
# Dimensions
main_length = 0.75  # Main body length (vertical leg)
main_width = 0.015  # Main body width (extrusion direction)
main_height = 0.3   # Main body height
ext_width = 0.15    # Top extension width (horizontal leg)
ext_height = main_width  # Top extension height (should match main_width)
# Draw L-shaped profile on XY plane, bottom left at (0,0)
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0, main_height)  # Up main body
    .lineTo(ext_width, main_height)  # Right along top extension
    .lineTo(ext_width, main_height - ext_height)  # Down extension height
    .lineTo(main_length, main_height - ext_height)  # Right to end of main body
    .lineTo(main_length, 0)  # Down to base
    .close()
)
result = profile.extrude(main_width)
result.val().exportStl("MCTS_with_Const.stl")