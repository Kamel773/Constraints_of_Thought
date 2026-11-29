import cadquery as cq

# Dimensions
circle_diameter = 0.358436
rect_length = 0.192347  # Along thermometer 'stem'
rect_width = 0.592709   # Across thermometer 'stem'
rect_height = 7 * rect_width  # 7x width
rect_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_from_top = 0.048552
extrude_depth = 0.029536

# 1. Start with a 2D workplane
result = cq.Workplane('XY')

# 2. Draw the bulb (circle)
result = result.circle(circle_diameter / 2)

# 3. Draw the rectangle (stem) at the edge of the circle, overlapping by rect_overlap
# We'll align the rectangle so its bottom (minus overlap) touches the circle's edge
# The rectangle is 'standing up' vertically from the bulb
# The origin of the rectangle is at its center
circle_radius = circle_diameter / 2
rect_bottom_y = circle_radius - rect_overlap  # bottom y of rectangle (overlapping the bulb)
rect_center_y = rect_bottom_y + rect_height / 2  # center y of rectangle

result = result.moveTo(0, rect_center_y).rect(rect_width, rect_height, centered=True)

# 4. Cut the hole near the top edge of the rectangle
# Position: The hole is 0.048552 units from the top edge, centered horizontally
hole_center_y = rect_center_y + (rect_height / 2) - hole_offset_from_top

result = result.moveTo(0, hole_center_y).circle(hole_diameter / 2)

# 5. Extrude the closed profile
thermometer = result.extrude(extrude_depth)

# 6. Export the model
thermometer.val().exportStl("CoT.stl")