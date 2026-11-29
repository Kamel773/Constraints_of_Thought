import cadquery as cq
import math

# Step 1: Create the main cylinder
cylinder_height = 0.375
cylinder_diameter = 1.5
cylinder_radius = cylinder_diameter / 2
main_body = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Step 2: Add the central hole
central_hole_diameter = 0.1875
central_hole_radius = central_hole_diameter / 2
main_body = main_body.faces("<Z").workplane(centerOption="CenterOfBoundBox") \
    .hole(central_hole_diameter, depth=cylinder_height)

# Step 3: Add three equally spaced smaller holes (triangular pattern)
small_hole_diameter = 0.1125
small_hole_radius = small_hole_diameter / 2
offset_from_center = 0.24375
num_holes = 3
for i in range(num_holes):
    angle_deg = 120 * i
    angle_rad = math.radians(angle_deg)
    x = offset_from_center * math.cos(angle_rad)
    y = offset_from_center * math.sin(angle_rad)
    main_body = main_body.faces("<Z").workplane(centerOption="CenterOfBoundBox") \
        .pushPoints([(x, y)]).hole(small_hole_diameter, depth=cylinder_height)

# Export the result
main_body.val().exportStl("Const.stl")