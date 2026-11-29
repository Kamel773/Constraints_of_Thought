import cadquery as cq

# Base dimensions
length = 0.337772
width = 0.75
height = 0.021792
margin = 0.01816

# Create the rectangular base
base = cq.Workplane('XY').box(length, width, height)

# The cutout rectangle is smaller by 2*margin on X (length) and by margin on Y (width, only at the top)
# The cutout starts at the top edge, leaving a margin at left, right, and top (but not bottom)
cutout_length = length - 2 * margin
cutout_width = width - margin

# The base is centered at (0,0), sitting on the XY plane
# The cutout needs to be centered horizontally, but offset toward the top
cutout_center_y = (width/2) - (margin/2)

# Create the cutout box (slightly larger in Z to ensure full cut)
cutout = (cq.Workplane('XY')
    .center(0, cutout_center_y)
    .box(cutout_length, cutout_width, height + 0.01, centered=(True, True, True))
)

# Subtract the cutout to form the U-shape
u_shape = base.cut(cutout)

# Extrude by a small amount (use the same height to match requirements)
result = u_shape.translate((0, 0, height/2))

result.val().exportStl("MCTS_with_CoT.stl")