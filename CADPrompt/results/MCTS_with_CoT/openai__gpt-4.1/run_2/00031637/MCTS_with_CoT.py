import cadquery as cq

# Main body dimensions
length = 1.05964
width = 0.56859
height = 0.26362

# Cut-out proportions
cut_length = length / 4  # 0.26491
cut_width = width       # 0.56859
cut_height = height * 0.75  # 0.197715

# Create the main rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Position the cut-out flush with the rightmost face (along +X), base (Z=0), and spanning full width
# Main body is centered at (0,0,0), so:
# The rightmost face is at X = +length/2
# To make the cut-out flush, its center X = length/2 - cut_length/2
cutout_center_x = (length / 2) - (cut_length / 2)
cutout_center_y = 0  # Centered along Y
# For base-aligned cutout, its center Z = -height/2 + cut_height/2
cutout_center_z = (-height / 2) + (cut_height / 2)

cutout = cq.Workplane("XY").transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z)).box(cut_length, cut_width, cut_height)

# Subtract the cut-out from the main body
result = result.cut(cutout)

result.val().exportStl("MCTS_with_CoT.stl")