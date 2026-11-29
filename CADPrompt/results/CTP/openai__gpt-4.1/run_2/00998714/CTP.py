import cadquery as cq
import math

side_length = 0.929516
h = (3 ** 0.5 / 2) * side_length
cutout_diameter = (2 / 3) * side_length
cutout_radius = cutout_diameter / 2
extrude_height = 0.3

# Define triangle points
pts = [
    (0, 0),
    (side_length / 2, -h),
    (-side_length / 2, -h)
]

# Build triangle
tri = cq.Workplane('XY').polyline(pts + [pts[0]]).close()

# For the semi-circular cutout at the base, need to ensure radiusArc uses correct start, end, and radius
# Instead, use a full circle at the base and cut it from the triangle
semi = (
    cq.Workplane('XY')
    .center(0, -h)
    .circle(cutout_radius)
    .extrude(extrude_height)
)

tri3d = tri.extrude(extrude_height)
sketch = tri3d.cut(semi)

sketch.val().exportStl('CTP.stl')