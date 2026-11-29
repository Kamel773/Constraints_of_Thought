import cadquery as cq

col_width = 0.416667
horiz_width = 0.083333
col_height = 0.475
hole_dia = 0.1375
col_depth = 0.416667
total_width = col_width * 2 + horiz_width

def make_u_profile():
    pts = [
        (0, 0),
        (0, col_depth),
        (col_width, col_depth),
        (col_width, col_depth - horiz_width),
        (col_width + horiz_width, col_depth - horiz_width),
        (col_width + horiz_width, col_depth),
        (2 * col_width + horiz_width, col_depth),
        (2 * col_width + horiz_width, 0),
        (col_width + horiz_width, 0),
        (col_width + horiz_width, horiz_width),
        (col_width, horiz_width),
        (col_width, 0),
        (0, 0)
    ]
    return pts

profile_pts = make_u_profile()

result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(col_height)
)

horiz_center_x = col_width + horiz_width / 2
horiz_center_y = col_depth / 2

result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .center(horiz_center_x - total_width / 2, 0)
    .hole(hole_dia)
)

result.val().exportStl("MCTS_with_Const.stl")
