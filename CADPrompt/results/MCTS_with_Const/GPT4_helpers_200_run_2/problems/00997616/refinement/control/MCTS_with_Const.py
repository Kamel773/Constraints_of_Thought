import cadquery as cq
rect_width = 1.30586
rect_height = 0.616516
tri_height = 1.25576 - rect_height
cut_base = 0.019678
cut_height = 0.101205
thickness = 0.023051
bl_x = -rect_width / 2.0
bl_y = -rect_height / 2.0
br_x = rect_width / 2.0
br_y = -rect_height / 2.0
tl_x = -rect_width / 2.0
tl_y = rect_height / 2.0
tr_x = rect_width / 2.0
tr_y = rect_height / 2.0
tri_tip_x = 0.0
tri_tip_y = rect_height / 2.0 + tri_height
def make_outline():
    pts = []
    pts.append((bl_x + cut_base, bl_y))
    pts.append((bl_x, bl_y + cut_height))
    pts.append((tl_x, tl_y))
    pts.append((tri_tip_x, tri_tip_y))
    pts.append((tr_x, tr_y))
    pts.append((br_x, br_y + cut_height))
    pts.append((br_x - cut_base, br_y))
    return pts
outline = make_outline()
result = cq.Workplane("XY").polyline(outline).close().extrude(thickness)
result = result.rotate((0,0,0), (0,0,1), -90)
result = result.translate((0.605354, -0.75, 0))
result.val().exportStl("MCTS_with_Const.stl")
