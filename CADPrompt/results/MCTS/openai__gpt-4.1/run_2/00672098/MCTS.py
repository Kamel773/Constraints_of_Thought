import cadquery as cq

# Dimensions
length = 0.337772  # X direction
width = 0.75       # Y direction
height = 0.021792  # base thickness
margin = 0.01816   # margin on sides and top

# 1. Sketch base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Compute inner rectangle position and size for U-shape cut
inner_length = length - 2 * margin  # left and right margins
inner_width = width - margin        # margin only at the top, bottom stays solid (U-shape)

# The inner rectangle for the cut should be centered horizontally, but aligned at the top
# So its center Y position is offset downward by (margin/2)
inner_center_y = (inner_width / 2) - (width / 2) + (margin / 2)

# 3. Cut the centered rectangle from the top face to form 'U' shape
u_shaped = (
    base.faces(">Z").workplane(centerOption="CenterOfMass")
    .center(0, inner_center_y)
    .rect(inner_length, inner_width)
    .cutBlind(-height)
)

# Export as STL
u_shaped.val().exportStl("MCTS.stl")