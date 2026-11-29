import cadquery as cq

# Main trapezoid parameters
bottom_length = 0.75
height = 0.340821
left_margin = 0.117823
right_margin = 0.16366
top_length = bottom_length - left_margin - right_margin
extrude_height = 0.031444
offset = 0.047166

# Define the 2D points for the outer trapezoid (bottom left, bottom right, top right, top left)
pts_outer = [
    (0, 0),
    (bottom_length, 0),
    (bottom_length - right_margin, height),
    (left_margin, height)
]

# Create the outer sketch
wp = cq.Workplane("XY")
outer_trap = wp.polyline(pts_outer).close()

# Extrude the outer trapezoid
solid = outer_trap.extrude(extrude_height)

# Compute the points for the inner trapezoid by offsetting inward
# Offset each margin and the height by 'offset'
inner_left_margin = left_margin + offset
inner_right_margin = right_margin + offset
inner_bottom_x0 = offset
inner_bottom_x1 = bottom_length - offset
inner_top_y = height - offset
inner_top_x0 = inner_left_margin
inner_top_x1 = bottom_length - inner_right_margin

pts_inner = [
    (inner_bottom_x0, offset),
    (inner_bottom_x1, offset),
    (inner_top_x1, inner_top_y),
    (inner_top_x0, inner_top_y)
]

# Create the inner trapezoid profile and cut it through the solid
hole = cq.Workplane("XY").polyline(pts_inner).close().extrude(extrude_height + 1E-3)
final = solid.cut(hole)

final.val().exportStl("MCTS_with_CoT.stl")