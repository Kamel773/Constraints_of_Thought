import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = u_width / 3
extrude_height = 0.165929
square_width = 0.126106
square_height = 0.225664
overlap_amount = 0.01

# Create the 2D outer and inner rectangles and extrude them to make solids
u_outer = cq.Workplane('XY').rect(u_length, u_width).extrude(extrude_height).translate((0, u_width / 2, 0))
u_inner = cq.Workplane('XY').rect(u_length - 2 * u_thickness, u_width - u_thickness).extrude(extrude_height).translate((0, (u_width - u_thickness) / 2 + u_thickness, 0))

# Cut the inner solid from the outer solid to create the 'U' shape
u_shape = u_outer.cut(u_inner)

left_sq_x = -(u_length / 2) - square_width + overlap_amount
left_sq_y = -square_height + overlap_amount
left_square = cq.Workplane('XY').transformed(offset=(left_sq_x, left_sq_y, 0)).rect(square_width, square_height).extrude(extrude_height)

right_sq_x = (u_length / 2) - overlap_amount
right_sq_y = -square_height + overlap_amount
right_square = cq.Workplane('XY').transformed(offset=(right_sq_x, right_sq_y, 0)).rect(square_width, square_height).extrude(extrude_height)

result = u_shape.union(left_square).union(right_square)
result.val().exportStl('CTP.stl')