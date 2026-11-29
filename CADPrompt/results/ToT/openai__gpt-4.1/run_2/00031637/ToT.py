import cadquery as cq

# Dimensions
total_length = 1.05964
width = 0.56859
height = 0.26362

cut_length = total_length / 4  # 0.26491
cut_height = height * 0.75    # 0.197715

# Using the more precise values as given in the description:
cut_length = 0.26491  # or use 0.206758 if following description
cut_length = 0.206758  # as per description
cut_height = 0.186082  # as per description

# Create the main block
result = cq.Workplane("XY").box(total_length, width, height)

# Cut-out block is on the right side (positive X direction)
# Center of the cut-out block:
# X: (total_length/2) - (cut_length/2)
# Y: 0 (center)
# Z: ((cut_height - height)/2)

cut_x = (total_length/2) - (cut_length/2)
cut_y = 0
cut_z = (cut_height - height)/2

# Perform the cut
result = result.cut(
    cq.Workplane("XY")
    .transformed(offset=(cut_x, cut_y, cut_z))
    .box(cut_length, width, cut_height)
)

# Export to STL
result.val().exportStl("ToT.stl")