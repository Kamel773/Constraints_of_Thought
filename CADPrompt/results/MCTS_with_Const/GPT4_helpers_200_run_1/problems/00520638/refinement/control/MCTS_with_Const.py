import cadquery as cq
import math

length = 1.10769
width = 0.474725
height = 0.18989

cyl_diam = length / 2
cyl_height = width

conn_box_size = cyl_diam
conn_box_height = cyl_height / 2

inner_cyl_diam = 0.194358
inner_box_size = inner_cyl_diam

arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length/2, 0.613244),
    (length/2, 0.434708)
]

result = cq.Workplane("XY").box(length, width, height)

cyl_offset_x = (length/2) - (cyl_diam/2) + (cyl_diam/4)
cyl_center_y = 0
cyl_base_z = height/2 + cyl_height/2

cylinder = (
    cq.Workplane("XY")
      .center(cyl_offset_x, cyl_center_y)
      .workplane(offset=height/2)
      .cylinder(cyl_height, cyl_diam/2)
)
result = result.union(cylinder)

conn_box_center_x = cyl_offset_x
conn_box_center_y = 0
conn_box_base_z = height/2 + cyl_height + conn_box_height/2
connector_box = (
    cq.Workplane("XY")
      .center(conn_box_center_x, conn_box_center_y)
      .workplane(offset=height/2 + cyl_height)
      .box(conn_box_size, conn_box_size, conn_box_height, centered=(True, True, False))
)
result = result.union(connector_box)

inner_cyl_height = cyl_height + conn_box_height + 2*height
inner_cyl_base_z = height/2 + cyl_height/2 + conn_box_height/4
inner_cylinder = (
    cq.Workplane("XY")
      .center(cyl_offset_x, cyl_center_y)
      .workplane(offset=height/2 + cyl_height/2)
      .cylinder(inner_cyl_height, inner_cyl_diam/2, centered=(True, True, True))
)
result = result.cut(inner_cylinder)

inner_box_height = inner_cyl_height
inner_box = (
    cq.Workplane("XY")
      .center(cyl_offset_x, cyl_center_y)
      .workplane(offset=height/2 + cyl_height/2)
      .box(inner_box_size, inner_box_size, inner_box_height, centered=(True, True, True))
)
result = result.cut(inner_box)

arm_profile = cq.Workplane("XY").polyline(arm_pts).close()
arm_solid = (
    arm_profile
    .workplane(offset=-height/2)
    .extrude(width, both=False)
)
result = result.union(arm_solid)

result.val().exportStl("MCTS_with_Const.stl")
