import cadquery as cq
import math

# Rectangle dimensions
rect_width = 0.399631
rect_height = 0.091591

# Semi-hexagon dimensions
hex_length = (2/3) * rect_width  # Length along the rectangle's long edge
hex_max_width = 0.188808  # Distance from the rectangle edge outward (perpendicular)

# Start a new sketch on the XY-plane
sketch = (
    cq.Sketch()
    .rect(rect_width, rect_height, mode='a')
)

# Coordinates for the semi-hexagonal section
# p0 = (0, 0)
# p1 = (hex_length, 0)
# p2 = (p0[0] + hex_length / 4, p0[1] - hex_max_width)
# p3 = (p0[0] + hex_length * 3 / 4, p0[1] - hex_max_width)

# The correct way is to select bottom horizontal edge(s) by both start and end y-coords
bottom_y = -rect_height / 2

def is_horizontal_bottom_edge(e):
    sp = e.startPoint()
    ep = e.endPoint()
    return (
        abs(sp.y - bottom_y) < 1e-6 
        and abs(ep.y - bottom_y) < 1e-6
        and abs(sp.x - ep.x) > 1e-6  # horizontal, not a point
    )

sketch = (
    sketch.edges(is_horizontal_bottom_edge).delete()
    .polyline([
        (-rect_width / 2, bottom_y),
        (-rect_width / 2 + hex_length / 4, bottom_y - hex_max_width),
        (-rect_width / 2 + hex_length * 3 / 4, bottom_y - hex_max_width),
        (-rect_width / 2 + hex_length, bottom_y)
    ], close=False)
)

# Extrude the sketch
result = sketch.extrude(0.133054)

# Export as STL
result.val().exportStl("CoT.stl")
