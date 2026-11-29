import cadquery as cq

# Tile base rectangle dimensions (X: length, Y: width)
rect_length = 0.043025  # X, length (horizontal)
rect_width = 0.985934   # Y, width (vertical)
extrude_height = 1.39258  # Z, thickness

# Width of the top edge after cuts
final_top_edge = 0.563939
# The width of each top cut from the side edges
cut_from_side = (rect_width - final_top_edge) / 2  # along Y axis

# Polygon points (start at bottom left, CCW):
# 1. (0,0)                      : bottom left
# 2. (rect_length,0)            : bottom right
# 3. (rect_length, cut_from_side)            : lower right cut corner
# 4. (rect_length, rect_width - cut_from_side): upper right cut corner
# 5. (0, rect_width - cut_from_side)         : upper left cut corner
# 6. (0, cut_from_side)                      : lower left cut corner

hex_pts = [
    (0, 0),
    (rect_length, 0),
    (rect_length, cut_from_side),
    (rect_length, rect_width - cut_from_side),
    (0, rect_width - cut_from_side),
    (0, cut_from_side)
]

result = cq.Workplane("XY").polyline(hex_pts).close().extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
