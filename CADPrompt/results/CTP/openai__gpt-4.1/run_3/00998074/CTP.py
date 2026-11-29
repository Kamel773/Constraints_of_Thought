import cadquery as cq

circle_diameter = 0.358436
circle_radius = circle_diameter / 2
rectangle_length = 0.192347
rectangle_width = 0.592709
rectangle_height = rectangle_width * 7
rectangle_overlap = 0.02193
hole_diameter = 0.052367
hole_radius = hole_diameter / 2
hole_edge_offset = 0.048552
extrude_depth = 0.029536
rect_cy = circle_radius + rectangle_height / 2 - rectangle_overlap
hole_cy = circle_radius + rectangle_height - rectangle_overlap - hole_edge_offset - hole_radius

# The 'rect' function does not accept 'center' as a keyword argument. It centers by default.
result = (
    cq.Workplane('XY')
    .circle(circle_radius)
    .rect(rectangle_length, rectangle_height)
    .extrude(extrude_depth)
    .faces('>Z').workplane()
    .moveTo(0, hole_cy)
    .hole(hole_diameter)
)

result.val().exportStl('CTP.stl')