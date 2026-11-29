import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362
cutout_length = length / 4  # 0.206758
cutout_width = width       # 0.56859
cutout_height = height * 0.75  # 0.186082

# 1. Create main rectangular prism
main = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Create the cut-out on the right face
# The right face is at x = +length/2
# The cut-out should be aligned with the right edge and bottom face
# So its lower-left corner is at (x = length/2 - cutout_length, y = -width/2, z = 0)

cutout = (
    cq.Workplane("XY")
    .workplane(offset=0)  # base at z=0
    .center(length/2 - cutout_length/2, 0)  # center the cutout rectangle at the correct x
    .rect(cutout_length, cutout_width)
    .extrude(cutout_height)
)

# 3. Cut the cut-out from the main prism
result = main.cut(cutout)

# 4. Export to STL
result.val().exportStl("MCTS.stl")