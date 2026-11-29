import cadquery as cq
import math
length = 1.10769
width = 0.474725
height = 0.18989
cyl_diam = length / 2
cyl_height = width
conn_box_side = cyl_diam
conn_box_height = cyl_height / 2
inner_cyl_diam = 0.194358
inner_cyl_height = conn_box_height + cyl_height + height
poly_points = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length / 2, 0.613244),
    (length / 2, 0.434708)
]
base = cq.Workplane("XY").box(length, width, height)
cyl_x = length / 2
cyl_y = width / 2 + cyl_diam / 4
cyl_z = height / 2 + cyl_height / 2
cylinder = (
    cq.Workplane("XY")
    .center(cyl_x - length/2, cyl_y - width/2)
    .workplane(offset=height/2)
    .circle(cyl_diam / 2)
    .extrude(cyl_height)
)
conn_center_x = cyl_x
conn_center_y = cyl_y
conn_center_z = height + cyl_height + conn_box_height / 2
connector = (
    cq.Workplane("XY")
    .center(conn_center_x - length/2, conn_center_y - width/2)
    .workplane(offset=height + cyl_height)
    .box(conn_box_side, conn_box_side, conn_box_height)
)
result = base.union(cylinder).union(connector)
inner_cyl_x = cyl_x
inner_cyl_y = cyl_y
inner_cyl_z = height/2 + cyl_height/2
inner_cyl = (
    cq.Workplane("XY")
    .center(inner_cyl_x - length/2, inner_cyl_y - width/2)
    .workplane(offset=0)
    .circle(inner_cyl_diam / 2)
    .extrude(inner_cyl_height, both=True)
)
result = result.cut(inner_cyl)
inner_box = (
    cq.Workplane("XY")
    .center(inner_cyl_x - length/2, inner_cyl_y - width/2)
    .workplane(offset=height + cyl_height)
    .box(inner_cyl_diam, inner_cyl_diam, conn_box_height * 2, centered=True)
)
result = result.cut(inner_box)
arm_profile = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .polyline(poly_points)
    .close()
)
arm = arm_profile.extrude(width)
arm = arm.translate((0, 0, 0))
result = result.union(arm)
result.val().exportStl("MCTS_with_Const.stl")
