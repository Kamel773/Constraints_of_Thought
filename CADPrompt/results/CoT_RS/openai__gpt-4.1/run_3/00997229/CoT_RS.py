import cadquery as cq

# Parameters
length = 0.848067
rect_width = 0.197368
circle1_dia = 0.157782  # smaller end
circle2_dia = 0.196626  # larger end
extrude_thickness = 0.03  # arbitrary thickness for the wrench
hole_dia = 0.094737

# Centers for the end circles, positioned along the Y-axis
center1_y = -length / 2
center2_y = length / 2

# Start a 2D sketch
result = (
    cq.Workplane("XY")
    # Draw circles at each end
    .moveTo(0, center1_y)
    .circle(circle1_dia / 2)
    .moveTo(0, center2_y)
    .circle(circle2_dia / 2)
    # Draw the connecting rectangle using lines between tangent points
    .moveTo(-rect_width / 2, center1_y)
    .lineTo(-rect_width / 2, center2_y)
    .lineTo(rect_width / 2, center2_y)
    .lineTo(rect_width / 2, center1_y)
    .close()
    # Extrude the sketch
    .extrude(extrude_thickness)
)

# Cut hole at smaller circle end
result = result.faces('>Z').workplane(centerOption='CenterOfMass') \
    .center(0, center1_y) \
    .hole(hole_dia)

# Cut hole at larger circle end
result = result.faces('>Z').workplane(centerOption='CenterOfMass') \
    .center(0, center2_y) \
    .hole(hole_dia)

# Export as STL
result.val().exportStl("CoT_RS.stl")