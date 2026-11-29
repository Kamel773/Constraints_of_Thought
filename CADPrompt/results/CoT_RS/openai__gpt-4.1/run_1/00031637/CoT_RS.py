import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362
cut_length = length / 4  # 0.26491
cut_height = height * 0.75  # 0.197715

# For higher precision, use values as specified
cut_length = 0.206758
cut_height = 0.186082

# Create the main rectangular prism, centered at (0,0,0)
main = cq.Workplane("XY").box(length, width, height)

# The cut-out will be on the right side (positive X direction)
# Find the center of the cut-out box:
# The right face of the main box is at x = +length/2
# The center of the cut-out box should be at:
# x = length/2 - cut_length/2
# y = 0 (centered in width)
# z = (cut_height - height)/2 (so bottom aligns with main box)
cutout_center_x = (length/2) - (cut_length/2)
cutout_center_y = 0
cutout_center_z = (cut_height - height)/2

# Build the cut-out box
cutout = (
    cq.Workplane("XY")
    .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
    .box(cut_length, width, cut_height)
)

# Subtract the cut-out from the main box
result = main.cut(cutout)

# Export as STL
result.val().exportStl("CoT_RS.stl")