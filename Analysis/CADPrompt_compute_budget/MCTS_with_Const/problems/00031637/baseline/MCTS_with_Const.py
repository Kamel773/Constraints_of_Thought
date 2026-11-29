import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362

cut_length = length / 4  # 0.26491
cut_width = width
cut_height = height * 0.75  # 0.197715

# For precision, use exact values as requested
cut_length = 0.206758
cut_height = 0.186082

# Create the base prism
result = cq.Workplane('XY').box(length, width, height)

# Calculate the position of the cutout
# The original box is centered at (0, 0, 0)
# Its right face is at x = +length/2
# The cutout needs to be on the right, flush with the bottom
cutout_center_x = (length / 2) - (cut_length / 2)
cutout_center_y = 0
cutout_center_z = -(height / 2) + (cut_height / 2)

# Create and subtract the cutout
cutout = cq.Workplane('XY').transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z)).box(cut_length, cut_width, cut_height)
result = result.cut(cutout)

# Export the result as STL
result.val().exportStl("MCTS_with_Const.stl")