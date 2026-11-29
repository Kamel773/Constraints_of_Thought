import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_extrude_height = 0.165929
u_thickness = u_width / 2
u_inner_gap = u_length - 2 * u_thickness
square_width = 0.126106
square_height = 0.225664
square_extrude_height = 0.165929
overlap = 0.01

square_left_offset_x = -u_length / 2 + square_width / 2 - overlap
square_left_offset_y = -u_width / 2 + square_height / 2 - overlap
square_right_offset_x = u_length / 2 - square_width / 2 + overlap
square_right_offset_y = -u_width / 2 + square_height / 2 - overlap

# First extrude the rectangles to get solids
u_outer = cq.Workplane('XY').rect(u_length, u_width).extrude(u_extrude_height)
u_inner = cq.Workplane('XY').rect(u_inner_gap, u_width).extrude(u_extrude_height)
# Cut the inner from the outer
u_shape = u_outer.cut(u_inner)

left_square = (
    cq.Workplane('XY')
    .center(square_left_offset_x, square_left_offset_y)
    .rect(square_width, square_height)
    .extrude(square_extrude_height)
)
right_square = (
    cq.Workplane('XY')
    .center(square_right_offset_x, square_right_offset_y)
    .rect(square_width, square_height)
    .extrude(square_extrude_height)
)

result = u_shape.union(left_square).union(right_square)
result.val().exportStl('CTP.stl')