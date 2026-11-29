import cadquery as cq

# Parameters from request
length = 0.043025  # X (short side)
width = 0.985934   # Y (long side)
extrude_height = 1.39258
trim_amount_height = 1.19693  # Top edge length = length - trim_amount_height
min_top_width = 0.563939

# Compute points
half_length = length / 2
half_width = width / 2

top_edge_length = max(length - trim_amount_height, 0)
half_top_edge = top_edge_length / 2
cut_inset = (width - min_top_width) / 2  # Distance from each side at top

y_bot = -half_width
x_left = -half_length
x_right = half_length

y_cut = half_width - cut_inset  # Y pos of the bottom of the top corner cuts

y_top = half_width

if top_edge_length > 0:
    # Irregular hexagon: bottom left, bottom right, top right-cut, top right, top left, top left-cut
    pts = [
        (x_left, y_bot),                 # Bottom left
        (x_right, y_bot),                # Bottom right
        (x_right, y_cut),                # Right vertical up to cut
        (half_top_edge, y_top),          # Top right
        (-half_top_edge, y_top),         # Top left
        (x_left, y_cut)                  # Left vertical up to cut
    ]
else:
    # Top edge is gone: shape degenerates to a rectangle with short top edge
    pts = [
        (x_left, y_bot),
        (x_right, y_bot),
        (x_right, y_cut),
        (x_left, y_cut)
    ]

result = cq.Workplane("XY").polyline(pts).close().extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
