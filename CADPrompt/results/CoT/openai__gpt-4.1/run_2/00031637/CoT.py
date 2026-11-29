import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362

# Cut-out dimensions
cut_length = length / 4  # 0.26491 (approx 0.206758 per description, but this is the exact 1/4th)
cut_length = 0.206758  # use provided value
cut_width = width
cut_height = height * 0.75  # 0.197715 (approx 0.186082 per description, but this is the exact 3/4)
cut_height = 0.186082  # use provided value

# Create the main rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Cut-out position: right side (along +X). The cut-out should be flush to the right (positive X face).
# The center of the main box is at (0,0,0), so the right face is at x = +length/2
# The cut-out box should be centered in Y and Z, and its X center is at:
# x = (length/2) - (cut_length/2)

cutout = (
    cq.Workplane("XY")
    .transformed(offset=( (length/2)-(cut_length/2), 0, (cut_height - height)/2 ))
    .box(cut_length, cut_width, cut_height)
)

# Cut the small prism from the main box
result = result.cut(cutout)

# Export
result.val().exportStl("CoT.stl")