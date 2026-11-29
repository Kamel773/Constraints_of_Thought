import cadquery as cq

# Parameters
diam_circle = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = 0.592709 * 7  # approx 7 times width
overlap = 0.02193
hole_diam = 0.052367
hole_edge_dist = 0.048552
extrude_depth = 0.029536

# Start a workplane
result = (
    cq.Workplane("XY")
    # Draw the large circle (the "bulb" of the thermometer)
    .circle(diam_circle / 2)
    # Draw the rectangle (the "stem" of the thermometer)
    .workplane(offset=0)
    .center(0, (diam_circle / 2) - overlap)
    .rect(rect_width, rect_height, centered=(True, False))
    .extrude(0.001)  # Temporary to create face for combine
    .faces('>Z').workplane()
    # Cut the hole near the top of the rectangle
    .center(0, rect_height - hole_edge_dist - (hole_diam / 2))
    .hole(hole_diam)
    # Clean up: Go back to the first workplane and combine shapes
    .faces('>Z').workplane()
    .center(0, -((rect_height/2) - (overlap + diam_circle/2)))
    .circle(diam_circle / 2)
    .rect(rect_width, rect_height, centered=(True, False))
    .extrude(extrude_depth)
    # Cut the hole again through the final solid
    .faces('>Z').workplane()
    .center(0, rect_height - hole_edge_dist - (hole_diam / 2))
    .hole(hole_diam)
)

# Export to STL
result.val().exportStl("ToT.stl")