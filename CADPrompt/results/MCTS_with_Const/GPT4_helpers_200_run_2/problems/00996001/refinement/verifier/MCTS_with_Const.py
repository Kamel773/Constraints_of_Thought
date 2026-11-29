import cadquery as cq

col_width = 0.416667
hor_width = 0.083333
extrude_height = 0.475
hole_dia = 0.1375
u_total_width = 1.25
u_inside_height = 0.6

outer_left = 0
outer_right = u_total_width
bottom = 0
mid = hor_width
u_top = u_inside_height + hor_width

outer_pts = [
    (outer_left, bottom),
    (outer_left, u_top),
    (outer_right, u_top),
    (outer_right, bottom),
    (outer_left, bottom)
]

inner_left = col_width
inner_right = u_total_width - col_width
inner_top = u_inside_height + hor_width
inner_bottom = hor_width
inner_pts = [
    (inner_left, inner_bottom),
    (inner_right, inner_bottom),
    (inner_right, inner_top),
    (inner_left, inner_top),
    (inner_left, inner_bottom)
]

wp = cq.Workplane("XY")
u_profile = (
    wp.polyline(outer_pts).close()
      .polyline(inner_pts).close()
)
solid = u_profile.extrude(extrude_height)

hole_x = u_total_width / 2
hole_y = hor_width
hole_z = extrude_height

horizontal_top_faces = solid.faces(
    cq.NearestToPointSelector((hole_x, hole_y, hole_z))
)

result = horizontal_top_faces.workplane(origin=(hole_x, hole_y, hole_z)).hole(hole_dia)

result.val().exportStl("MCTS_with_Const.stl")
