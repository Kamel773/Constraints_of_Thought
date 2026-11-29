import cadquery as cq

length = 0.043025
width = 0.985934
extrude_height = 1.39258
trim_amount_height = 1.19693
trimmed_top_length = length - trim_amount_height
trimmed_top_length = max(trimmed_top_length, 0)

min_top_width = 0.563939
cut_inset = (width - min_top_width) / 2

half_length = length / 2
half_width = width / 2
half_top = trimmed_top_length / 2

top_y = half_width
bottom_y = -half_width

bl = (-half_length, bottom_y)
br = (half_length, bottom_y)
ctl = (-half_length, top_y - cut_inset)
ctr = (half_length, top_y - cut_inset)
top_poly = []

if trimmed_top_length > 0:
    tl = (-half_top, top_y)
    tr = (half_top, top_y)
    pts = [bl, br, ctr, tr, tl, ctl]
else:
    # If top is gone, just use rectangle with cut insets
    pts = [bl, br, ctr, ctl]

result = cq.Workplane("XY").polyline(pts).close().extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")