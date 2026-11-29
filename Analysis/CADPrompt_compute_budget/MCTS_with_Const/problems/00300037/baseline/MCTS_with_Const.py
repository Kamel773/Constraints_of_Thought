import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
u_wall = 0.055
square_w = 0.126106
square_h = 0.225664
extrude_height = u_thickness

def u_shape():
    wp = cq.Workplane("XY")
    outer = wp.rect(u_length, u_width).extrude(extrude_height)
    cutout_length = u_length - 2 * u_wall
    cutout_height = u_width - u_wall
    cutout_y = (u_width - cutout_height) / 2 + (u_wall / 2)
    cutout = cq.Workplane("XY").rect(cutout_length, cutout_height).translate((0, cutout_y, 0)).extrude(extrude_height)
    total = outer.cut(cutout)
    return total

u_base = u_shape()
square_overlap = 0.15 * square_w
left_square_x = -u_length/2 + square_w/2 - square_overlap
right_square_x = u_length/2 - square_w/2 + square_overlap
square_y = -u_width/2 + square_h/2 - square_overlap

result = u_base.union(
    cq.Workplane("XY")
    .center(left_square_x, square_y)
    .rect(square_w, square_h)
    .extrude(extrude_height)
)
result = result.union(
    cq.Workplane("XY")
    .center(right_square_x, square_y)
    .rect(square_w, square_h)
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_Const.stl")