import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362

cut_length = length / 4  # 0.26491, but as specified: 0.206758
cut_length = 0.206758
cut_width = width         # 0.56859
cut_height = height * 0.75  # 0.197715, as specified: 0.186082
cut_height = 0.186082

# Create the main block centered at the origin
main_block = cq.Workplane("XY").box(length, width, height)

# The main box is centered at (0,0,0). Its bounds are:
# X: [-length/2, +length/2]
# Y: [-width/2, +width/2]
# Z: [-height/2, +height/2]

# The cutout is to be aligned with the right (positive X) and top (positive Z) faces
# So its rear (left) face is at x = length/2 - cut_length
# Its bottom face is at z = height/2 - cut_height
# It is centered in Y (since width matches)

cutout_origin_x = (length / 2) - (cut_length / 2)
cutout_origin_y = 0
cutout_origin_z = (height / 2) - (cut_height / 2)

cutout = (
    cq.Workplane("XY")
    .transformed(offset=(cutout_origin_x, cutout_origin_y, cutout_origin_z))
    .box(cut_length, cut_width, cut_height)
)

# Subtract the cutout
result = main_block.cut(cutout)

result.val().exportStl("MCTS_with_CoT.stl")