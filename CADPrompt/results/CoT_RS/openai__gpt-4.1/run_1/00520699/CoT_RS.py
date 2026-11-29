import cadquery as cq

# Parameters
circle_diameter = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625
# Slightly less height for rectangle
rect_height_adj = rect_height * 0.98

# Create the bulb (cylinder)
bulb = cq.Workplane("XY").circle(circle_diameter / 2).extrude(circle_height)

# Calculate rectangle position: place it on top edge of cylinder, aligned to center on Y, and flush with circle on X
# The rectangle should extend from the circle (thermometer stem)
# So, place the rectangle so that its one end coincides with the circle's edge
# The rectangle's base Z is at the top face of the cylinder, slightly inset for visual separation
rect_offset_x = (circle_diameter / 2)
rect_offset_z = circle_height - rect_height_adj  # Slightly below the top face

rect = (
    cq.Workplane("XY")
    .transformed(offset=(rect_offset_x, 0, rect_offset_z))
    .box(rect_length, rect_width, rect_height_adj, combine=False)
)

# Combine the bulb and the rectangle (stem)
thermometer = bulb.union(rect)

# Rotate the assembly for proper thermometer orientation (so stem is along Y+)
thermometer = thermometer.rotate((0,0,0), (0,0,1), 90)

# Export as STL
thermometer.val().exportStl("CoT_RS.stl")
