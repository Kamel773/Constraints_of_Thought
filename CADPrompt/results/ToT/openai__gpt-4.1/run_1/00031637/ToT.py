import cadquery as cq

# Dimensions (in units)
length = 1.05964
width = 0.56859
height = 0.26362

# Cut-out dimensions
cut_length = length / 4  # 0.26491
cut_width = width        # same as original
cut_height = height * 0.75  # 0.197715

# Create the main rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Position for the cut-out: right side (positive X)
# The main box is centered on (0,0,0)
# The right face is at X = length/2
# The cut-out should be aligned with the right edge, and centered in Y and Z
cutout_center_x = (length/2) - (cut_length/2)
cutout_center_y = 0
cutout_center_z = (height - cut_height)/2  # so bottom aligns with original bottom

cutout = (
    cq.Workplane("XY")
    .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
    .box(cut_length, cut_width, cut_height)
)

# Subtract the cut-out
final = result.cut(cutout)

# Export as STL
final.val().exportStl("ToT.stl")