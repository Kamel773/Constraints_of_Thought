import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362

cut_length = length / 4  # 0.26491
cut_height = height * 0.75  # 0.197715

# Use the more precise values from the description
cut_length = 0.26491  # Accepting the calculated value
cut_height = 0.197715  # Accepting the calculated value

# 1. Create the original rectangular prism
box = cq.Workplane("XY").box(length, width, height)

# 2. Position the cutout box at the right side of the original box.
# The box is centered on (0,0,0), so the right face is at x = length/2
# The cutout should be flush with the right side, same width, and aligned to bottom
# The cutout's center X: length/2 - cut_length/2
# The cutout's center Z: -height/2 + cut_height/2
cutout = (
    cq.Workplane("XY")
    .transformed(offset=(length/2 - cut_length/2, 0, -height/2 + cut_height/2))
    .box(cut_length, width, cut_height)
)

# 3. Cut the smaller box from the original
result = box.cut(cutout)

# 4. Export to STL
result.val().exportStl("CoT.stl")