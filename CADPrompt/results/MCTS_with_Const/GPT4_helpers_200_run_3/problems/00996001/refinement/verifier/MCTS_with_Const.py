import cadquery as cq
col_width = 0.416667
horz_width = 0.083333
height = 0.475
hole_dia = 0.1375
u_width = 2 * col_width + horz_width
u_height = col_width
x0 = -u_width / 2
x1 = x0 + col_width
x2 = x1 + horz_width
x3 = x2 + col_width
y0 = 0
y1 = u_height
u_pts = [
    (x0, y0),
    (x0, y1),
    (x1, y1),
    (x1, y0),
    (x2, y0),
    (x2, y1),
    (x3, y1),
    (x3, y0),
    (x0, y0)
]
result = (
    cq.Workplane("XY")
    .polyline(u_pts)
    .close()
    .extrude(height)
)
center_x = 0
center_y = y1 / 2
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(center_x, center_y)
    .hole(hole_dia)
)
result.val().exportStl("MCTS_with_Const.stl")
