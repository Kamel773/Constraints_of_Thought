from cadquery import cq

cylinder_diameter = 0.02262
hole_diameter = 0.015476
cylinder_height = 0.75
hole1_distance_from_top = 0.004167
hole2_distance_from_bottom = 0.123228
hole3_distance_from_bottom = 0.06399
num_holes = 3

# Create the cylinder
result = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Create the holes
hole1 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(cylinder_height)
hole1 = hole1.translate([0, 0, cylinder_height - hole1_distance_from_top])

hole2 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(cylinder_height)
hole2 = hole2.translate([0, 0, hole2_distance_from_bottom])

hole3 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(cylinder_height)
hole3 = hole3.translate([0, 0, hole3_distance_from_bottom])

# Cut the holes from the cylinder
result = result.cut(hole1)
result = result.cut(hole2)
result = result.cut(hole3)

# Rotate and translate the final assembly
result = result.rotate([0, 0, 0], [0, 0, 1], 90).translate([0, 0, 0])

# Export the result
result.val().exportStl("Const.stl")