import cadquery as cq
# The checker is correct: the previous code did not create the top extension with the correct width and height.
# This version sketches the true L shape as requested.
# Dimensions
main_length = 0.75
main_height = 0.3
main_width = 0.015
extension_width = 0.15
extension_height = main_width  # 0.015

# The main body is a rectangle: (0,0) to (main_length, main_height)
# The top extension is a small rectangle on top-left: (0, main_height) over to (extension_width, main_height + extension_height)
# But since the top extension height is the same as main_width, and the whole is to be extruded by main_width, we need to draw the L profile in the XY plane, extrude along Z (main_width)

# Draw the L profile in the XY plane (X=length, Y=height)
l_shape = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_height)
    .lineTo(extension_width, main_height)
    .lineTo(extension_width, main_height + extension_height)
    .lineTo(0, main_height + extension_height)
    .close()
)
result = l_shape.extrude(main_width)
result.val().exportStl("MCTS_with_Const.stl")
