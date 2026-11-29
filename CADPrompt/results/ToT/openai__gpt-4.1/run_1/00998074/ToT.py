import cadquery as cq

# Parameters
circle_dia = 0.358436
rect_len = 0.192347  # along thermometer's 'shaft' (vertical)
rect_width = 0.592709  # across 'shaft'
rect_height = rect_width * 7  # as per description
rect_overlap = 0.02193  # overlap into circle
hole_dia = 0.052367
hole_edge_offset = 0.048552
extrude_depth = 0.029536

# Start a new workplane
result = cq.Workplane("XY")

# 1. Draw the circle (thermometer bulb)
result = result.circle(circle_dia/2)

# 2. Draw the rectangle (thermometer shaft)
# - Place rectangle vertically, bottom edge slightly overlapping circle
# - The circle is centered at (0,0)
# - The rectangle's width is along X, its length along Y
# - The rectangle's bottom Y position: circle radius - overlap
circle_radius = circle_dia/2
rect_bottom_y = circle_radius - rect_overlap
rect_top_y = rect_bottom_y + rect_height

# Center of rectangle in Y: (rect_bottom_y + rect_top_y) / 2
rect_center_y = (rect_bottom_y + rect_top_y)/2

# Add rectangle
result = result.moveTo(0, rect_center_y).rect(rect_width, rect_height, centered=True)

# 3. Cut hole near top edge of rectangle
# Hole center Y: at top edge, minus offset
hole_center_y = rect_top_y - hole_edge_offset

# Add hole to sketch
result = result.moveTo(0, hole_center_y).circle(hole_dia/2)

# 4. Extrude the closed profile
final = result.extrude(extrude_depth)

# 5. Export
final.val().exportStl("ToT.stl")