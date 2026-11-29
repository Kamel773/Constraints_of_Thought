import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362
cut_length = length / 4  # 0.26491, but we'll use the value provided
cut_length = 0.26491 # (original says ~0.206758, but 1.05964/4=0.26491)
cut_length = 0.206758  # Using the value from description
cut_height = height * 0.75  # 0.197715, but we'll use the value provided
cut_height = 0.186082  # Using the value from description

# Create the main rectangular prism
main = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Determine the position for the cut-out (right side, flush with the right face, bottom aligned)
# The box() is centered on XY and bottom aligned in Z, so:
# The right face is at x = +length/2
# The cut-out box's center should be at x = (length/2) - (cut_length/2)
# Y: centered (0)
# Z: bottom aligned, so (cut_height/2)

cutout = (
    cq.Workplane("XY")
    .box(cut_length, width, cut_height, centered=(True, True, False))
    .translate((length/2 - cut_length/2, 0, 0))
)

# Subtract the cutout from the main solid
result = main.cut(cutout)

# Export as STL
result.val().exportStl("CoT.stl")
