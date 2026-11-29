import cadquery as cq

# Dimensions
length = 1.05964
width = 0.56859
height = 0.26362
cut_length = length / 4  # 0.206758
cut_height = height * 0.75  # 0.197715, but the prompt says 0.186082 so we use that
cut_height = 0.186082

# 1. Create the base rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# 2. Cut out the smaller prism from the right side
# The right face is at x = +length/2
cutout = (
    cq.Workplane("XY")
    .transformed(offset=(length/2 - cut_length/2, 0, 0))  # move to center of cutout area
    .rect(cut_length, width, centered=True)
    .workplane(offset=height)  # move up to top face
    .transformed(offset=(0, 0, -cut_height))  # so the cut extrudes downward
    .extrude(-cut_height)
)

# Subtract the cutout from the base
final = result.cut(cutout)

# Export STL
final.val().exportStl("MCTS.stl")