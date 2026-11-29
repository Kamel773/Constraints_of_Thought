import cadquery as cq

# Dimensions
base_length = 0.337772  # X direction
base_width = 0.75       # Y direction
base_height = 0.021792  # Z direction
margin = 0.01816        # Margin on sides and top

# 1. Create the rectangular base
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# 2. Cut the centered rectangle from the top face to form the U-shape
cut_length = base_length - 2 * margin
cut_width = base_width - margin  # Only margin at the top (positive Y)
# The cut rectangle is offset so that a margin is left on the top (Y+) and both sides (X+/-)
# So its center in Y is shifted towards -Y
cut_center_y = -(margin/2)

result = (
    result.faces("+Z")
    .workplane()
    .center(0, cut_center_y)
    .rect(cut_length, cut_width)
    .cutBlind(-base_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")