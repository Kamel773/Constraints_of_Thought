import cadquery as cq

length = 1.10769
width = 0.474725
height = 0.18989
base_box = (length, width, height)

d_cyl = length / 2
h_cyl = width

conn_box_w = d_cyl
conn_box_l = d_cyl
conn_box_h = h_cyl / 2

inner_cyl_d = 0.194358
inner_box_x = inner_cyl_d
inner_box_y = inner_cyl_d
inner_box_z = h_cyl + conn_box_h

poly_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]

result = cq.Workplane("XY").box(length, width, height)

cyl_x = (length/2) - (d_cyl/2)
cyl_y = 0
cyl_z = (height/2) + (h_cyl/2)
result = result.union(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=height/2)
    .circle(d_cyl/2)
    .extrude(h_cyl)
)

conn_z = height/2 + h_cyl + (conn_box_h/2)
result = result.union(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=height/2 + h_cyl)
    .box(conn_box_l, conn_box_w, conn_box_h, centered=(True, True, True))
)

result = result.cut(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=height/2)
    .circle(inner_cyl_d/2)
    .extrude(h_cyl + conn_box_h)
)

result = result.cut(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=height/2)
    .box(inner_box_x, inner_box_y, inner_box_z, centered=(True, True, False))
)

arm_wire = cq.Workplane("XY").polyline(poly_pts).close()
arm_solid = arm_wire.extrude(width)
arm_solid = arm_solid.translate((0, -width/2, 0))
result = result.union(arm_solid)

result.val().exportStl("MCTS_with_Const.stl")
