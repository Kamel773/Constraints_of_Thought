import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362

cut_length = length / 4  # 0.26491
cut_height = height * 0.75  # 0.197715

# Using more precise values per user description
cut_length = 0.26491  # Approximate as per 1/4th original length
cut_height = 0.197715  # Approximate as per 3/4th original height
# But let's use the values user gave (for clarity):
cut_length = 0.206758
cut_height = 0.186082

# Create the base rectangular prism
base = cq.Workplane("XY").box(length, width, height)

# Position the cut-out on the right side of the base
# The box() is centered, so the base extends from -length/2 to +length/2 in X
# The cut-out should be on the right (positive X), so its center is at:
# X: + (length/2 - cut_length/2)
# Y: 0 (centered)
# Z: bottom aligned, so Z = -height/2 + cut_height/2
cut_center_x = (length/2) - (cut_length/2)
cut_center_y = 0
cut_center_z = (-height/2) + (cut_height/2)

cutout = (
    cq.Workplane("XY")
    .transformed(offset=(cut_center_x, cut_center_y, cut_center_z))
    .box(cut_length, width, cut_height)
)

# Cut out the smaller prism
result = base.cut(cutout)

# Export to STL
result.val().exportStl("ToT.stl")