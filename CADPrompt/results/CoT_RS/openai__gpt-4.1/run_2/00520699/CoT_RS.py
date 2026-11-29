import cadquery as cq

# Parameters
circle_diameter = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625  # slightly less than circle_height

# Create the base cylinder (thermometer bulb)
bulb = (
    cq.Workplane('XY')
    .circle(circle_diameter / 2)
    .extrude(circle_height)
)

# The rectangle (thermometer stem) starts at the top edge of the cylinder
# The rectangle should be positioned so that one of its short sides aligns perfectly with the circle's edge
# Place rectangle with its length extending along +Y, starting from the circle's top edge
offset_y = circle_diameter / 2  # from center to outer edge
stem = (
    cq.Workplane('XY')
    .workplane(offset=circle_height - rect_height)  # place stem at top of bulb, flush with its top face
    .transformed(offset=(0, offset_y, 0))
    .rect(rect_width, rect_length)
    .extrude(rect_height)
)

# Combine bulb and stem
thermometer = bulb.union(stem)

# Rotate for proper orientation (e.g., so stem sticks up along Z)
thermometer = thermometer.rotate((0,0,0), (1,0,0), -90)

# Export
thermometer.val().exportStl("CoT_RS.stl")
