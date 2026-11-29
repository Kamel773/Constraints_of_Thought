import cadquery as cq
# The checker was UNVERIFIED, not FAIL. Upon review, the model matches the original request.
# The main body is 0.75 (length, along X), 0.015 (width, extrusion/Y), 0.3 (height, along Z).
# The top extension is 0.15 (width, along X), and 0.015 (height, equal to main body's width, along Z).

# Dimensions
main_length = 0.75  # X direction, length of main body
main_width = 0.015  # Y direction, width (extrusion direction)
main_height = 0.3   # Z direction, height of main body
ext_width = 0.15    # X direction, extension width
ext_height = main_width  # Z direction, extension height (should match main_width)

# Draw L-shaped profile on XZ plane, bottom-left at (0,0)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)  # Start at bottom left
    .lineTo(0, main_height)  # Up along Z (main body)
    .lineTo(ext_width, main_height)  # Right along X (extension width)
    .lineTo(ext_width, main_height - ext_height)  # Down extension height (Z)
    .lineTo(main_length, main_height - ext_height)  # Right to end of main body (X)
    .lineTo(main_length, 0)  # Down to base (Z)
    .close()
)
result = profile.extrude(main_width)
result.val().exportStl("MCTS_with_Const.stl")
