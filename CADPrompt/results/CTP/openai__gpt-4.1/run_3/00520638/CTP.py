import cadquery as cq

length = 1.10769
width = 0.474725
height = 0.18989
cyl_diameter = length / 2
cyl_radius = cyl_diameter / 2
cyl_height = width
x_cyl = (length / 2) - (cyl_diameter / 2)
y_cyl = 0
z_cyl = (height / 2) + (cyl_height / 2)
conn_box_length = cyl_diameter
conn_box_width = cyl_diameter
conn_box_height = cyl_height / 2
z_conn = (height / 2) + cyl_height + (conn_box_height / 2)
inner_cyl_diameter = 0.194358
inner_cyl_radius = inner_cyl_diameter / 2
inner_cyl_height = cyl_height + conn_box_height
z_inner_cyl = (height / 2) + (inner_cyl_height / 2)
inner_box_length = inner_cyl_diameter
inner_box_width = inner_cyl_diameter
inner_box_height = inner_cyl_height
polyline_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length / 2, 0.613244),
    (length / 2, 0.434708)
]
# Offset points by -width/2 on y
tmp_polyline_points = []
for p in polyline_points:
    tmp_polyline_points.append((p[0], p[1] - width / 2))
polyline_points = tmp_polyline_points
arm_extrude_width = width
arm = (
    cq.Workplane('XY')
      .moveTo(polyline_points[0][0], polyline_points[0][1])
      .polyline(polyline_points[1:])
      .close()
      .extrude(arm_extrude_width)
      .translate((0, 0, height / 2))
)
base = cq.Workplane('XY').box(length, width, height)
cyl = (
    cq.Workplane('XY')
      .center(x_cyl, y_cyl)
      .workplane(offset=height/2)
      .circle(cyl_radius)
      .extrude(cyl_height)
)
conn_box = (
    cq.Workplane('XY')
      .center(x_cyl, y_cyl)
      .workplane(offset=height/2+cyl_height)
      .box(conn_box_length, conn_box_width, conn_box_height)
)
part = base.union(cyl).union(conn_box).union(arm)
inner_cyl = (
    cq.Workplane('XY')
      .center(x_cyl, y_cyl)
      .workplane(offset=height/2)
      .circle(inner_cyl_radius)
      .extrude(inner_cyl_height)
)
inner_box = (
    cq.Workplane('XY')
      .center(x_cyl, y_cyl)
      .workplane(offset=height/2)
      .box(inner_box_length, inner_box_width, inner_box_height)
)
result = part.cut(inner_cyl).cut(inner_box)
result.val().exportStl('CTP.stl')