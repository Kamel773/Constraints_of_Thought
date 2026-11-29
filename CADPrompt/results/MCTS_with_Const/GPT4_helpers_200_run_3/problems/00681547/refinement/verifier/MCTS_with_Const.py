import cadquery as cq

length = 0.043025
width = 0.985934
extrude_height = 1.39258
trim_amount_height = 1.19693
min_top_width = 0.563939

# Calculate the length of the top edge after trimming
trimmed_top_length = length - trim_amount_height
trimmed_top_length = max(trimmed_top_length, 0)

# Calculate how far in from each side edge the top corners are cut
cut_inset = (width - min_top_width) / 2.0

# Rectangle is centered at origin
half_length = length / 2.0
half_width = width / 2.0
half_top = trimmed_top_length / 2.0

top_y = half_width
bottom_y = -half_width

# Bottom left and bottom right
bl = (-half_length, bottom_y)
br = (half_length, bottom_y)
# Points where the diagonal cuts start (inset from each side at the top)
ctl = (-half_length, top_y - cut_inset)
ctr = (half_length, top_y - cut_inset)

if trimmed_top_length > 0:
    # Top left and top right after trimming
    tl = (-half_top, top_y)
    tr = (half_top, top_y)
    pts = [bl, br, ctr, tr, tl, ctl]
else:
    # If trimmed_top_length is zero or negative, use a quadrilateral
    pts = [bl, br, ctr, ctl]

result = cq.Workplane("XY").polyline(pts).close().extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
