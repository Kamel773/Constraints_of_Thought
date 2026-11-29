import cadquery as cq

length = 1.10769
width = 0.474725
height = 0.18989
cyl_d = length / 2
cyl_h = width

base = cq.Workplane('XY').box(length, width, height)
cyl_x = length / 2 - cyl_d / 2
cyl_center_z = height / 2 + cyl_h / 2
cyl = (
    cq.Workplane('XY')
    .center(cyl_x, 0)
    .workplane(offset=height / 2)
    .circle(cyl_d / 2)
    .extrude(cyl_h)
)
conn_h = cyl_h / 2
conn_z = height + cyl_h + conn_h / 2
# Removed 'center=True' as it's not accepted by box()
conn_box = (
    cq.Workplane('XY')
    .center(cyl_x, 0)
    .workplane(offset=height + cyl_h)
    .box(cyl_d, cyl_d, conn_h)
)
assembly = base.union(cyl).union(conn_box)

inner_cyl_d = 0.194358
inner_cyl_h = conn_h + cyl_h + height + 1
inner_cyl_z = height / 2 + cyl_h / 2 + conn_h / 2
inner_cyl = (
    cq.Workplane('XY')
    .center(cyl_x, 0)
    .workplane(offset=inner_cyl_z)
    .circle(inner_cyl_d / 2)
    .extrude(inner_cyl_h, both=True)
)
# Removed 'center=True' as it's not accepted by box()
inner_box = (
    cq.Workplane('XY')
    .center(cyl_x, 0)
    .workplane(offset=inner_cyl_z)
    .box(inner_cyl_d, inner_cyl_d, inner_cyl_h)
)
cut_assembly = assembly.cut(inner_cyl).cut(inner_box)

arm_pts = [
    (0, 0.316484),
    (-0.056, 0.483119),
    (length / 2, 0.613244),
    (length / 2, 0.434708)
]
arm_profile = cq.Workplane('XY').polyline(arm_pts).close()
arm = arm_profile.workplane(offset=height / 2).extrude(width, both=False)

result = cut_assembly.union(arm)
result.val().exportStl('CoV.stl')