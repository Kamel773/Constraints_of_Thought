import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
square_w = 0.126106
square_h = 0.225664

leg_width = 0.126106
inner_length = u_length - 2 * leg_width

# Build the U-shape by subtracting an inner rectangle from an outer rectangle and extruding
outer = cq.Workplane("XY").rect(u_length, u_width).extrude(u_thickness)
inner = cq.Workplane("XY").rect(inner_length, u_width - square_h).extrude(u_thickness)
u_shape = outer.cut(inner)

x_left = -u_length / 2
x_right = u_length / 2 - square_w
square_y = -u_width / 2 + square_h / 2

left_square = cq.Workplane("XY").transformed(offset=(x_left + square_w / 2, square_y, 0)).rect(square_w, square_h).extrude(u_thickness)
right_square = cq.Workplane("XY").transformed(offset=(x_right + square_w / 2, square_y, 0)).rect(square_w, square_h).extrude(u_thickness)

result = u_shape.union(left_square).union(right_square)

result.val().exportStl("MCTS_with_CoT.stl")