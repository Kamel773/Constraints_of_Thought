import cadquery as cq
# Dimensions
main_length = 0.75
main_height = 0.3
main_width = 0.015
extension_width = 0.15
extension_height = main_width
# Sketch the L shape: start at (0,0), draw main body, then top extension
points = [
    (0, 0),
    (main_length, 0),
    (main_length, extension_height),
    (extension_width, extension_height),
    (extension_width, main_height),
    (0, main_height)
]
profile = cq.Workplane("XY").polyline(points).close()
# Extrude along the bracket's width
result = profile.extrude(main_width)
result.val().exportStl("MCTS_with_Const.stl")