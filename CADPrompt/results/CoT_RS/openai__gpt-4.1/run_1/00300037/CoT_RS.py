import cadquery as cq

# Dimensions
u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
u_leg_width = 0.126106
u_inner_gap = u_length - 2 * u_leg_width  # gap between U legs

square_w = 0.126106
square_h = 0.225664

# 1. Create U-shaped sketch
# We'll draw a rectangle then cut out the inner gap to form the U
u_outer = cq.Workplane('XY').rect(u_length, u_width).extrude(u_thickness)
u_inner = cq.Workplane('XY').rect(u_inner_gap, u_width - square_h).extrude(u_thickness)

u_shape = u_outer.cut(u_inner)

# 2. Create squares at bottom left and right corners, slightly overlapping
# Compute positions for the squares
# The U bottom is along the -Y side (for default orientation)
left_square_center = (
    -u_length/2 + square_w/2,  # X
    -u_width/2 + square_h/2    # Y
)
right_square_center = (
    u_length/2 - square_w/2,   # X
    -u_width/2 + square_h/2    # Y
)

# Create squares and extrude them
left_square = (
    cq.Workplane('XY')
    .center(left_square_center[0], left_square_center[1])
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

right_square = (
    cq.Workplane('XY')
    .center(right_square_center[0], right_square_center[1])
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

# 3. Combine all parts
result = u_shape.union(left_square).union(right_square)

# 4. Export as STL
result.val().exportStl("CoT_RS.stl")
