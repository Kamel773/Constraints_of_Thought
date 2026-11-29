import cadquery as cq

# Parameters
dia = 0.15                # Diameter of the bulb (circle)
cyl_height = 0.0375       # Height of the bulb cylinder
rect_length = 0.691425    # Length of the rectangle (stem)
rect_width = 0.093715     # Width of the rectangle
rect_height = 0.02625     # Height of the rectangle (slightly less than cylinder)

# Create bulb (cylinder)
bulb = (
    cq.Workplane("XY")
    .circle(dia/2)
    .extrude(cyl_height)
)

# The rectangle will be positioned such that its height is slightly less than the cylinder,
# and its bottom aligns with the top of the cylinder (bulb), extending from the edge.

# The rectangle's lower left corner aligns with the top tangent of the bulb.
# So, the center of rectangle is at:
# x = (dia/2) + (rect_length/2)
# y = 0
# z = cyl_height - rect_height
rect_center_x = (dia/2) + (rect_length/2)
rect_center_y = 0
rect_center_z = cyl_height - rect_height

stem = (
    cq.Workplane("XY")
    .transformed(offset=(rect_center_x, rect_center_y, rect_center_z))
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)

thermometer = bulb.union(stem)

# Optional: Rotate for proper orientation if needed
# For example, make stem vertical (along Y), pointing up:
thermometer = thermometer.rotate((0, 0, 0), (0, 0, 1), -90)

thermometer.val().exportStl("ToT.stl")