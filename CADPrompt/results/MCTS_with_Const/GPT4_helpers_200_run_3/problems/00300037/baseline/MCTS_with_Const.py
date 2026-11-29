import cadquery as cq

# Dimensions
u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
u_leg_width = 0.126106
u_leg_spacing = 0.398125  # central opening width (u_length - 2*leg)
square_w = 0.126106
square_h = 0.225664

# Calculate U-shape geometry
outer_length = u_length
outer_width = u_width
leg_width = u_leg_width
opening_width = u_length - 2 * leg_width

# Sketch U-shape: draw the outer rectangle, then cut away the interior opening
u_shape = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .rect(opening_width, outer_width - leg_width)
    .extrude(u_thickness)
)

# Position for left square (bottom left corner of U, slightly overlapping)
left_square_x = -outer_length/2 + square_w/2 - 0.01  # -0.01 for slight overlap
left_square_y = -outer_width/2 + square_h/2 - 0.01

# Position for right square (bottom right corner of U, slightly overlapping)
right_square_x = outer_length/2 - square_w/2 + 0.01  # +0.01 for slight overlap
right_square_y = -outer_width/2 + square_h/2 - 0.01

# Add left square
result = (
    u_shape.union(
        cq.Workplane("XY")
        .transformed(offset=(left_square_x, left_square_y, 0))
        .rect(square_w, square_h)
        .extrude(u_thickness)
    )
)

# Add right square
result = (
    result.union(
        cq.Workplane("XY")
        .transformed(offset=(right_square_x, right_square_y, 0))
        .rect(square_w, square_h)
        .extrude(u_thickness)
    )
)

result.val().exportStl("MCTS_with_Const.stl")