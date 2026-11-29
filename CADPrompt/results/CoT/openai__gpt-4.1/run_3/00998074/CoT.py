import cadquery as cq

# Parameters
circle_diameter = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = 7 * rect_width  # 4.148963
rect_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_from_top = 0.048552
extrude_depth = 0.029536

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the thermometer bulb (circle)
    .circle(circle_diameter / 2)
    # Draw the thermometer stem (rectangle)
    .rect(rect_length, rect_height)
    # Union the bulb and stem
    .extrude(extrude_depth)
    # Cut the hole near the top of the stem
    .faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(0, -(hole_offset_from_top + hole_diameter / 2), 0))
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")
