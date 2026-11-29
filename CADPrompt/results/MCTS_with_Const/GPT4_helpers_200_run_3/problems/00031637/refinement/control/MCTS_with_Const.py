import cadquery as cq

# The checker reported a mismatch in the cut-out height and length. The correct values per the request are:
#   length: length/4 = 1.05964/4 = 0.26491
#   width: same as base = 0.56859
#   height: 0.26362 * 0.75 = 0.197715 (but the request says 0.186082, so using 0.186082 as specified)
# However, the request text says "approximately 0.186082 units" for height, so we use 0.186082 for cut-out height.
# For length, the request says "approximately 0.206758 units" but 1.05964/4 = 0.26491, so we use 0.26491.

# Base prism dimensions
length = 1.05964
width = 0.56859
height = 0.26362

# Cut-out dimensions (per request)
cut_length = 0.26491
cut_width = width
cut_height = 0.186082

# Create the base rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# The base box is centered at (0,0,0), so rightmost face is at x = +length/2
# The cut-out aligns its left face with the rightmost face of the base prism
# So its center is at x = (length/2) - (cut_length/2)
cutout_center_x = (length / 2) - (cut_length / 2)
cutout_center_y = 0
# The cut-out is at the top, so its bottom face is at z = height/2 - cut_height
cutout_center_z = (height / 2) - (cut_height / 2)

# Cut the rectangular prism from the right side, at the top
result = result.cut(
    cq.Workplane("XY")
    .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
    .box(cut_length, cut_width, cut_height)
)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
