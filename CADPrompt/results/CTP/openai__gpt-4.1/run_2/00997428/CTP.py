import cadquery as cq

outer_d = 0.503822
outer_r = outer_d / 2
cyl_h = 0.75
inner_d = 0.426316
inner_r = inner_d / 2
hollow_d = 0.710526
rod_d = 0.05921
rod_r = rod_d / 2
rod_l = 0.631579
rod_margin_top = 0.049342

bucket = (
    cq.Workplane('XY')
    .circle(outer_r)
    .extrude(cyl_h)
    .faces('>Z').workplane()
    .circle(inner_r)
    .cutBlind(-hollow_d)
)

rod_center_z = cyl_h - rod_margin_top - rod_r
# By default, cylinder is along Z. To orient along X, we make on 'YZ' plane and center along X.
rod = (
    cq.Workplane('YZ')
    .workplane(offset=rod_center_z)
    .center(0, 0)
    .cylinder(rod_l, rod_r, centered=True)
)

result = bucket.union(rod)
result.val().exportStl('CTP.stl')