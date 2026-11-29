import cadquery as cq

# Parameters
outer_length = 0.75
outer_width = 0.199115
extrude_distance = 0.165929

# U-shape cutout parameters (define a central cutout from the bottom)
cutout_width = outer_length * 0.6
cutout_height = outer_width * 0.6

# Square parameters
square_w = 0.126106
square_h = 0.225664

# Main body (extrude rectangle)
main_body = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(extrude_distance)
)

# Cutout (centered horizontally, bottom aligned)
cutout_origin_x = 0
cutout_origin_y = -outer_width/2 + cutout_height/2
cutout = (
    cq.Workplane("XY")
    .center(cutout_origin_x, cutout_origin_y)
    .rect(cutout_width, cutout_height)
    .extrude(extrude_distance)
)

# Subtract the cutout from the main body to make the U-shape
u_shape = main_body.cut(cutout)

# Place left square at the bottom-left
left_square_center_x = -outer_length/2 + square_w/2
left_square_center_y = -outer_width/2 + square_h/2
left_square = (
    cq.Workplane("XY")
    .center(left_square_center_x, left_square_center_y)
    .rect(square_w, square_h)
    .extrude(extrude_distance)
)

# Place right square at the bottom-right
right_square_center_x = outer_length/2 - square_w/2
right_square_center_y = -outer_width/2 + square_h/2
right_square = (
    cq.Workplane("XY")
    .center(right_square_center_x, right_square_center_y)
    .rect(square_w, square_h)
    .extrude(extrude_distance)
)

# Combine everything
result = u_shape.union(left_square).union(right_square)

# Export STL
result.val().exportStl("Const.stl")