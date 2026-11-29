import cadquery as cq

# Define rectangle dimensions
rect_length = 0.043025  # Y direction (height)
rect_width = 0.985934   # X direction (width)
extrude_height = 1.39258

# Final top edge length after cuts
final_top_edge = 0.563939
cut_width = (rect_width - final_top_edge) / 2

# The six points of the irregular hexagon, starting from bottom left and going CCW
hex_pts = [
    (0, 0),  # bottom left
    (rect_width, 0),  # bottom right
    (rect_width - cut_width, rect_length),  # top right after cut
    (cut_width, rect_length)  # top left after cut
]

# Complete the polygon by closing the shape
result = cq.Workplane("XY").polyline(hex_pts).close().extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
