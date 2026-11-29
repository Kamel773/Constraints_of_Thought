import cadquery as cq

col_width = 0.416667
hor_width = 0.083333
extrude_height = 0.475
hole_dia = 0.1375
u_total_width = 1.25
u_inside_height = 0.6
left_col_x0 = 0
left_col_x1 = col_width
right_col_x0 = u_total_width - col_width
right_col_x1 = u_total_width
bottom_y = 0
mid_y = hor_width
u_top_y = u_inside_height + hor_width
pts = [
    (left_col_x0, bottom_y),
    (left_col_x0, u_top_y),
    (left_col_x1, u_top_y),
    (left_col_x1, mid_y),
    (right_col_x0, mid_y),
    (right_col_x0, u_top_y),
    (right_col_x1, u_top_y),
    (right_col_x1, bottom_y),
    (right_col_x0, bottom_y),
    (right_col_x0, mid_y),
    (left_col_x1, mid_y),
    (left_col_x1, bottom_y),
    (left_col_x0, bottom_y)
]
wp = cq.Workplane("XY")
u_profile = wp.polyline(pts).close()
solid = u_profile.extrude(extrude_height)
hole_center_x = u_total_width / 2
hole_center_y = mid_y
hole_center_z = extrude_height
# Select the top face of the horizontal section by filtering for the face at highest Z
# Then filter for face nearest to the correct Y value
horizontal_top_face = solid.faces("<Z").faces(cq.NearestToPointSelector((hole_center_x, hole_center_y, extrude_height)))
result = horizontal_top_face.workplane(centerOption="CenterOfBoundBox").hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")