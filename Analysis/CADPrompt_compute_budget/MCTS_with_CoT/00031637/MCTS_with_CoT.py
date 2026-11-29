import cadquery as cq
# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362
cut_length = length / 4  # 0.26491, but requirement says to adjust to 0.206758
cut_length = 0.206758
cut_height = height * 0.75  # 0.197715, but requirement says to adjust to 0.197715
# Build base solid
base = cq.Workplane('XY').box(length, width, height, centered=(True, True, False))
# Calculate cut-out position: rightmost face, aligned with bottom and sides
# The box is centered on X and Y, base at Z=0
# The rightmost X face is at +length/2
# So, center of cut-out along X: rightmost face minus half cut_length
cutout_center_x = (length / 2) - (cut_length / 2)
# Centered along Y (width)
cutout_center_y = 0
# Bottom at Z=0, so center at cut_height/2
cutout_center_z = cut_height / 2
# Make cut-out box
cutout = cq.Workplane('XY').transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z)).box(cut_length, width, cut_height, centered=(True, True, True))
# Subtract cut-out from base
result = base.cut(cutout)
# Export
result.val().exportStl("MCTS_with_CoT.stl")