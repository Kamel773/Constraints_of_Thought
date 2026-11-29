import cadquery as cq
# Dimensions
col_width = 0.416667
horz_width = 0.083333
height = 0.475
hole_dia = 0.1375
# Overall 'U' width: columns + horizontal section
u_width = 2 * col_width + horz_width
u_height = col_width  # Use column width as 'leg' height to form a proportional U
# Start sketch at (0,0) center
x0 = -u_width / 2
x1 = x0 + col_width
x2 = x1 + horz_width
x3 = x2 + col_width
y0 = 0
y1 = u_height
# Define closed 'U' polyline
u_pts = [
    (x0, y0),           # bottom left
    (x0, y1),           # up left column
    (x1, y1),           # right across left column top
    (x1, y0),           # down left column
    (x2, y0),           # move across to base of right column
    (x2, y1),           # up right column
    (x3, y1),           # right across right column top
    (x3, y0),           # down right column
    (x0, y0)            # close loop
]
result = (
    cq.Workplane("XY")
    .polyline(u_pts)
    .close()
    .extrude(height)
)
# Center of horizontal section at top
center_x = 0
center_y = y1
hole_z = height
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(center_x, center_y - u_height / 2)
    .hole(hole_dia)
)
result.val().exportStl("MCTS_with_Const.stl")