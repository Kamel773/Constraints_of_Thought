import cadquery as cq

# Parameters
circle_diameter = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625  # slightly less than circle_height

# 1. Create base cylinder (bulb of thermometer)
bulb = (
    cq.Workplane("XY")
    .circle(circle_diameter / 2)
    .extrude(circle_height)
)

# 2. Add rectangle (stem of thermometer) at the top edge of the circle
# The rectangle should start touching the top of the bulb, and extend out
# We'll align it such that its left short edge is flush with the bulb's edge
# The bulb is centered at (0,0), so the rectangle should be placed at
# x = circle_diameter/2 (rightmost edge),
# y = 0 (centered),
# z = circle_height (on top of the bulb)

rect_origin_x = circle_diameter / 2
rect_origin_y = 0
rect_origin_z = circle_height

stem = (
    cq.Workplane("XY")
    .workplane(offset=circle_height)
    .transformed(offset=(rect_origin_x, rect_origin_y, 0))
    .box(rect_length, rect_width, rect_height, combine=False)
    .translate((rect_length / 2, 0, rect_height / 2))  # move so that one end is flush with bulb
)

# Combine bulb and stem
thermometer = bulb.union(stem)

# Optional: Rotate for proper orientation (e.g., so stem is along X axis)
# If needed, you can rotate as follows, for example:
thermometer = thermometer.rotate((0,0,0), (0,1,0), 90)

# Export
thermometer.val().exportStl("CoT.stl")
