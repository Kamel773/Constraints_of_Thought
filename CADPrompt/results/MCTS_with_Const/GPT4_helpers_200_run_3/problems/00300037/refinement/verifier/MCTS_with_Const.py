import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
u_leg_width = 0.126106
square_w = 0.126106
square_h = 0.225664

opening_length = u_length - 2 * u_leg_width
opening_height = u_width - u_leg_width
if opening_height < 0:
    opening_height = 0

# Create the U-shaped profile by extruding, then cutting opening
u_shape = (
    cq.Workplane("XY")
    .rect(u_length, u_width)
    .extrude(u_thickness)
    .faces(">Z").workplane()
    .rect(opening_length, opening_height)
    .cutBlind(-u_thickness)
)

overlap = 0.01
left_square_x = -u_length / 2 + square_w / 2 - overlap
left_square_y = -u_width / 2 + square_h / 2 - overlap
right_square_x = u_length / 2 - square_w / 2 + overlap
right_square_y = -u_width / 2 + square_h / 2 - overlap

left_square = (
    cq.Workplane("XY")
    .transformed(offset=(left_square_x, left_square_y, 0))
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

right_square = (
    cq.Workplane("XY")
    .transformed(offset=(right_square_x, right_square_y, 0))
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

result = u_shape.union(left_square).union(right_square)

result.val().exportStl("MCTS_with_Const.stl")
