import cadquery as cq

# Base prism dimensions
length = 1.05964
width = 0.56859
height = 0.26362

# Cut-out prism dimensions
cut_length = length / 4  # 0.26491
cut_width = width       # 0.56859
cut_height = height * 0.75  # 0.197715

# Use exact values per constraint
cut_length = 0.26491
cut_width = 0.56859
cut_height = 0.197715

# Create the base rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Cut-out position: right side (positive X direction)
# The base prism is centered at (0,0,0)
# So its rightmost face is at X = length/2
# The cutout will be positioned so its left face aligns with X = length/2 - cut_length
cutout_center_x = (length / 2) - (cut_length / 2)
cutout_center_y = 0
# The cutout is at the top (aligned with top face), so its bottom face is at z = height/2 - cut_height
cutout_center_z = (height / 2) - (cut_height / 2)

# Cut the rectangular prism from the right side
result = result.cut(
    cq.Workplane("XY")
    .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
    .box(cut_length, cut_width, cut_height)
)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
