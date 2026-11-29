import cadquery as cq

# Step 1: Define base dimensions
length = 1.05964
width = 0.56859
height = 0.26362

# Step 2: Define cut-out dimensions
cutout_length = length / 4  # 0.26491
cutout_width = width        # 0.56859
cutout_height = height * 0.75  # 0.197715

# Step 3: Create base prism (centered at origin)
base = cq.Workplane("XY").box(length, width, height)

# Step 4: Position the cut-out
# The base is centered at (0,0,0), so its right face (along X) is at +length/2
# The cut-out should be flush with the right face, bottom face, and fully cover the width.
# So, cut-out center x = (length/2) - (cutout_length/2)
# cut-out center y = 0 (centered in Y, covers full width)
# cut-out center z = -(height/2) + (cutout_height/2) (bottom aligned)
cutout_center_x = (length / 2) - (cutout_length / 2)
cutout_center_y = 0
cutout_center_z = -(height / 2) + (cutout_height / 2)

cutout = (
    cq.Workplane("XY")
    .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
    .box(cutout_length, cutout_width, cutout_height)
)

# Step 5: Subtract the cut-out from the base
final = base.cut(cutout)

# Export the result
final.val().exportStl("Const.stl")