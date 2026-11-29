import cadquery as cq

# Dimensions
length = 0.333333
width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# 1. Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(rect_height)
)

# 2. Position for the cylinder: near one short (width) edge, centered in Y
# Place it so its center is one radius away from the +X edge (right/positive), centered in Y
cyl_center_x = (length / 2) - cyl_radius  # Near the right edge
cyl_center_y = 0  # Centered along the width

# 3. Add the cylinder on top of the rectangle, protruding upward from the top face
result = (
    base
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(cyl_center_x, cyl_center_y)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")