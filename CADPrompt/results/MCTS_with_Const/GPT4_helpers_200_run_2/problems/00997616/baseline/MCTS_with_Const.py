import cadquery as cq
# Base rectangle dimensions
rect_width = 1.30586
rect_height = 0.616516
# Triangle on top
tri_height = 1.25576 - rect_height  # Height above rectangle
# Cut triangle dimensions
cut_base = 0.019678
cut_height = 0.101205
# Extrude thickness
thickness = 0.023051
# Center of rectangle at (0,0). Build from bottom left.
bl_x = -rect_width / 2.0
bl_y = -rect_height / 2.0
br_x = rect_width / 2.0
br_y = -rect_height / 2.0
tr_x = rect_width / 2.0
tr_y = rect_height / 2.0
tl_x = -rect_width / 2.0
tl_y = rect_height / 2.0
# Isosceles triangle tip
tri_tip_x = 0.0
tri_tip_y = rect_height / 2.0 + tri_height
# Points before corner cuts
# Start at bottom left (with corner cut), move CCW
def make_outline():
    pts = []
    # Bottom left after cut
    pts.append((bl_x + cut_base, bl_y))
    # Bottom left cut corner
    pts.append((bl_x, bl_y + cut_height))
    # Left top
    pts.append((tl_x, tl_y))
    # Triangle tip
    pts.append((tri_tip_x, tri_tip_y))
    # Right top
    pts.append((tr_x, tr_y))
    # Bottom right cut corner
    pts.append((br_x, br_y + cut_height))
    # Bottom right after cut
    pts.append((br_x - cut_base, br_y))
    # Close back to first
    return pts
outline = make_outline()
result = cq.Workplane("XY").polyline(outline).close().extrude(thickness)
# Rotate -90 deg about Z, then translate to (0.605354, -0.75, 0)
result = result.rotate((0,0,0), (0,0,1), -90)
result = result.translate((0.605354, -0.75, 0))
result.val().exportStl("MCTS_with_Const.stl")