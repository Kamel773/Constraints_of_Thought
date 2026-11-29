import cadquery as cq

# Dimensions
rect_length = 0.75          # X direction
rect_height = 0.0018        # Y direction (very thin)
rect_width = 0.042          # For reference, not used in sketch
extrude_depth = 0.84        # Z direction (20 * width)
square1_side = 0.021        # First square (on top of rectangle)
square2_side = 0.0192       # Second, smaller square

# Compute base rectangle corners (draw profile in XY plane, extrude along Z)
# Rectangle bottom left at (0, 0), bottom right at (rect_length, 0)
# Rectangle top right at (rect_length, rect_height)
# Rectangle top left at (0, rect_height)

# Compute center X for rectangle
rect_cx = rect_length / 2

# First square positioning:
# Bottom right corner: (rect_length, rect_height)
# Bottom left corner: (rect_cx, rect_height)
# So, square1 runs from (rect_cx, rect_height) to (rect_length, rect_height + square1_side)

# Second square positioning:
# Bottom right corner: (rect_length, rect_height + square1_side)
# So, square2 runs from (rect_length - square2_side, rect_height + square1_side) to (rect_length, rect_height + square1_side + square2_side)

# Build list of points for the closed profile
pts = []

# 1. Rectangle base
pts.append((0, 0))  # Rectangle bottom left
pts.append((rect_length, 0))  # Rectangle bottom right
pts.append((rect_length, rect_height))  # Rectangle top right

# 2. First square
pts.append((rect_length, rect_height + square1_side))  # Square 1 top right
pts.append((rect_cx, rect_height + square1_side))      # Square 1 top left
pts.append((rect_cx, rect_height))                     # Square 1 bottom left

# 3. Rectangle top left
pts.append((0, rect_height))  # Rectangle top left

# 4. Back to starting point (0,0) to close base
# (implicit in polyline)

# Now, from square 1 top right, go to square 2 top right, top left, bottom left, bottom right (which is square 1 top right)
# Insert square 2 after square 1 top right

# Insert points for square 2 between square 1 top right and square 1 top left
# square2 bottom right: (rect_length, rect_height + square1_side)
# square2 top right: (rect_length, rect_height + square1_side + square2_side)
# square2 top left: (rect_length - square2_side, rect_height + square1_side + square2_side)
# square2 bottom left: (rect_length - square2_side, rect_height + square1_side)

# We'll build the polyline in this order:
# (0,0) -> (rect_length,0) -> (rect_length,rect_height)  # rectangle base
# (rect_length,rect_height + square1_side)  # first square top right
# (rect_length,rect_height + square1_side + square2_side)  # second square top right
# (rect_length - square2_side,rect_height + square1_side + square2_side)  # second square top left
# (rect_length - square2_side,rect_height + square1_side)  # second square bottom left
# (rect_cx, rect_height + square1_side)  # first square top left
# (rect_cx, rect_height)  # first square bottom left
# (0, rect_height)  # rectangle top left
# (0,0)  # close

profile_pts = [
    (0, 0),
    (rect_length, 0),
    (rect_length, rect_height),
    (rect_length, rect_height + square1_side),
    (rect_length, rect_height + square1_side + square2_side),
    (rect_length - square2_side, rect_height + square1_side + square2_side),
    (rect_length - square2_side, rect_height + square1_side),
    (rect_cx, rect_height + square1_side),
    (rect_cx, rect_height),
    (0, rect_height),
    (0, 0)
]

result = (
    cq.Workplane("XY")
      .polyline(profile_pts)
      .close()
      .extrude(extrude_depth)
)

result.val().exportStl("MCTS.stl")