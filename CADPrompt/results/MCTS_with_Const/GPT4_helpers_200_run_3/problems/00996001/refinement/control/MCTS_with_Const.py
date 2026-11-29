import cadquery as cq
col_width = 0.416667
horz_width = 0.083333
height = 0.475
hole_dia = 0.1375
u_width = 2 * col_width + horz_width
u_height = col_width
leg_length = u_height
# Build each part on separate workplanes to get solids
left_leg = cq.Workplane("XY").rect(col_width, leg_length, centered=False).extrude(height).translate((0, 0, 0))
right_leg = cq.Workplane("XY").rect(col_width, leg_length, centered=False).extrude(height).translate((col_width + horz_width, 0, 0))
top_bar = cq.Workplane("XY").rect(u_width, horz_width, centered=False).extrude(height).translate((0, leg_length, 0))
# union the solids
u_shape = left_leg.union(right_leg).union(top_bar)
# Place the hole in the center of the top bar on the top face
center_x = u_width / 2
center_y = leg_length + horz_width / 2
result = u_shape.faces("<Z").workplane().center(center_x, center_y).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")