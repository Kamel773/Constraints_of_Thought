import cadquery as cq

# Parameters
diameter = 0.15
cyl_radius = diameter / 2
cyl_height = 0.0375

rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625  # slightly less than cylinder height

# Base circle (bulb of thermometer)
thermometer = (
    cq.Workplane("XY")
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Rectangle (stem of thermometer)
# Position rectangle so its bottom edge is flush with top of cylinder and it extends from the circle
# The rectangle's Y position should be shifted so its bottom edge is at Y = cyl_radius
rect_offset_y = cyl_radius + rect_width/2
rect_offset_z = cyl_height  # Place on top of the cylinder

stem = (
    cq.Workplane("XY")
    .center(0, rect_offset_y)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Combine the bulb and stem
thermometer = thermometer.union(stem.translate((0, 0, rect_offset_z)))

# Optional: Rotate for proper orientation (e.g., so stem is vertical along Y axis)
thermometer = thermometer.rotate((0,0,0), (1,0,0), -90)

# Export
thermometer.val().exportStl("CoT.stl")
