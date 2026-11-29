import cadquery as cq

# Parameters
circle_diameter = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = rect_width * 7  # 4.148963
rect_overlap = 0.02193
hole_diameter = 0.052367
hole_edge_dist = 0.048552
extrude_depth = 0.029536

# Calculate rectangle center Y position
y_circle_bottom = -circle_diameter / 2
rect_bottom = y_circle_bottom + rect_overlap
rect_center_y = rect_bottom + rect_height / 2

# Start with the circle
thermometer_profile = (
    cq.Workplane("XY")
    .circle(circle_diameter / 2)
    .extrude(extrude_depth)
)

# Add the rectangle (overlapping the circle)
rect3d = (
    cq.Workplane("XY")
    .center(0, rect_center_y)
    .rect(rect_length, rect_height)
    .extrude(extrude_depth)
)

# Union the circle and rectangle to form the solid
thermometer = thermometer_profile.union(rect3d)

# Cut the hole near the top of the rectangle
hole_center_y = rect_center_y + (rect_height / 2) - hole_edge_dist - (hole_diameter / 2)
thermometer = (
    thermometer
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .center(0, hole_center_y)
    .hole(hole_diameter)
)

thermometer.val().exportStl("CoT_RS.stl")
