import cadquery as cq
import math

large_diameter = 0.485133
small_diameter = 0.157385
total_length = 0.993343
extrude_width = 0.243343

large_radius = large_diameter / 2
small_radius = small_diameter / 2
circle_centers_distance = total_length - (large_radius + small_radius)

c1 = (0, 0)
c2 = (circle_centers_distance, 0)

# Calculate tangent points for external tangents
# The corrected formula for tangent angle (external tangents)
# Prevent math domain error by ensuring argument for acos is in [-1, 1]
arg = (large_radius - small_radius) / circle_centers_distance
# The arc radius in radiusArc must be >= 0.5 * distance between points
# let's use 'center' style arcs connecting the points instead.
if not -1 <= arg <= 1:
    raise ValueError("Arc radius is not large enough to reach the end point.")
a = math.acos(arg)

p1 = (c1[0] + large_radius * math.cos(a), c1[1] + large_radius * math.sin(a))
p2 = (c2[0] + small_radius * math.cos(a), c2[1] + small_radius * math.sin(a))
p3 = (c2[0] + small_radius * math.cos(-a), c2[1] + small_radius * math.sin(-a))
p4 = (c1[0] + large_radius * math.cos(-a), c1[1] + large_radius * math.sin(-a))

# Use the *smaller* radius when connecting between p1 and p2, and p3 and p4
arc_radius1 = math.dist(p1, p2) / 2 + 1e-6  # add epsilon to avoid math errors
arc_radius2 = math.dist(p3, p4) / 2 + 1e-6

result = (
    cq.Workplane('XY')
    .moveTo(*p1)
    .radiusArc(p2, arc_radius1)
    .lineTo(*p3)
    .radiusArc(p4, arc_radius2)
    .close()
    .extrude(extrude_width)
)

result.val().exportStl('CTP.stl')