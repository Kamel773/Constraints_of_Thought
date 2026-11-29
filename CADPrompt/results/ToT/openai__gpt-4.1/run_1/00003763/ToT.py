import cadquery as cq

# Dimensions
first_cyl_height = 0.248985
first_cyl_diam = 0.192096
second_cyl_height = 0.220645
second_cyl_diam = 0.13302
third_cyl_height = 0.070261
third_cyl_diam = 0.250707
cutout_height = first_cyl_height + second_cyl_height + third_cyl_height # 0.539891
cutout_diam = 0.098666

# Start with the first cylinder
result = cq.Workplane("XY").circle(first_cyl_diam/2).extrude(first_cyl_height)

# Second cylinder on top of the first
result = result.union(
    cq.Workplane("XY")
    .circle(second_cyl_diam/2)
    .extrude(second_cyl_height)
    .translate((0, 0, first_cyl_height))
)

# Third cylinder on top of the second
result = result.union(
    cq.Workplane("XY")
    .circle(third_cyl_diam/2)
    .extrude(third_cyl_height)
    .translate((0, 0, first_cyl_height + second_cyl_height))
)

# Cut-out through all cylinders
result = result.cut(
    cq.Workplane("XY")
    .circle(cutout_diam/2)
    .extrude(cutout_height)
)

# Export to STL
result.val().exportStl("ToT.stl")