import cadquery as cq
# Base prism dimensions
length = 1.05964
width = 0.56859
height = 0.26362
# Cut-out dimensions
cut_length = 0.206758  # 1/4 of length
cut_width = width
cut_height = 0.186082  # 3/4 of height
# Build base solid centered at (0,0,0)
base = cq.Workplane("XY").box(length, width, height)
# Calculate position for cut-out: right side, top face alignment
# The box is centered, so right face x = +length/2
cut_x = (length/2) - (cut_length/2)
# Full width, so y = 0
cut_y = 0
# Cut is aligned to top (z = +height/2), so bottom of cut aligns at z = top - cut_height
cut_z = (height/2) - (cut_height/2)
# Perform cut
result = base.cut(
    cq.Workplane("XY")
    .transformed(offset=(cut_x, cut_y, cut_z))
    .box(cut_length, cut_width, cut_height)
)
result.val().exportStl("MCTS_with_Const.stl")