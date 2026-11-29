import cadquery as cq

outer_length = 0.75
outer_width = 0.199115
extrude_height = 0.165929
square_w = 0.126106
square_h = 0.225664
u_wall = 0.115

inner_length = outer_length - 2 * u_wall
inner_width = outer_width - 2 * u_wall  # Corrected: Subtract both sides for inner width

# Outer shell with pocketed center
u_body = (
    cq.Workplane('XY')
    .rect(outer_length, outer_width)
    .rect(inner_length, inner_width)
    .extrude(extrude_height)
)

# Left square position
left_x = -outer_length/2 + square_w/2 - 0.01
left_y = -outer_width/2 + square_h/2
left_square = (
    cq.Workplane('XY')
    .center(left_x, left_y)
    .rect(square_w, square_h)
    .extrude(extrude_height)
)

# Right square position
right_x = outer_length/2 - square_w/2 + 0.01
right_y = -outer_width/2 + square_h/2
right_square = (
    cq.Workplane('XY')
    .center(right_x, right_y)
    .rect(square_w, square_h)
    .extrude(extrude_height)
)

# Combine all solids
result = u_body.union(left_square).union(right_square)

# Export as STL
result.val().exportStl('CoV.stl')