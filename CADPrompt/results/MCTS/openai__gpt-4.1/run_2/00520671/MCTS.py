import cadquery as cq

# Parameters
d_base = 1.5  # Diameter of base cylinder
h_base = 0.06 # Height of base cylinder
d_cyl2 = 0.75 # Diameter of second (top) cylinder
h_cyl2 = 0.375 # Height of second cylinder
rect_length = 0.21 # Length of rectangle to cut
rect_width = 0.45  # Width of rectangle to cut
padding = 0.12     # Padding from edge of base cylinder

# 1. Create the base cylinder
result = cq.Workplane("XY").circle(d_base / 2).extrude(h_base)

# 2. Create the second cylinder on top, centered
result = result.union(
    cq.Workplane("XY")
    .circle(d_cyl2 / 2)
    .extrude(h_cyl2)
    .translate((0, 0, h_base))
)

# 3. Position the rectangle to cut on the right side of the second cylinder, with padding from edge
# The rectangle needs to be placed so its left edge is (edge of base) - padding - (rect_length/2)
# The center of the rectangle along X is:
# x_center = (d_base / 2) - padding - (rect_length / 2)
# It is centered along Y. It must cut through the entire height.
rect_x = (d_base / 2) - padding - (rect_length / 2)
rect_y = 0

# Cut the rectangle
result = result.cut(
    cq.Workplane("XY")
    .center(rect_x, rect_y)
    .rect(rect_length, rect_width)
    .extrude(h_base + h_cyl2 + 0.1) # ensure cut passes all the way through
)

# Export
result.val().exportStl("MCTS.stl")