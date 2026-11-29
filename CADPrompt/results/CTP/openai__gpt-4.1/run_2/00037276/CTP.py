import cadquery as cq
import math

large_diameter = 0.485133
small_diameter = 0.157385
total_length = 0.993343
extrude_width = 0.243343

large_radius = large_diameter / 2
small_radius = small_diameter / 2
center_distance = total_length - (large_radius + small_radius)
cx1, cy1 = 0, 0
cx2, cy2 = center_distance, 0
R = large_radius
r = small_radius
d = center_distance

# Compute angle for external tangents
if d == 0 or (R - r) / d > 1 or (R - r) / d < -1:
    raise ValueError("Invalid geometry.")
theta = math.acos((R - r) / d)

# First tangent points (upper)
dy = math.sin(theta) * R
dx = math.cos(theta) * R
dy2 = math.sin(theta) * r
dx2 = math.cos(theta) * r

# Tangent points
p1 = (cx1 + dx, cy1 + dy)
p2 = (cx2 + dx2, cy2 + dy2)
p3 = (cx2 + dx2, cy2 - dy2)
p4 = (cx1 + dx, cy1 - dy)

# Create the profile in 2D, as a closed wire
result = (
    cq.Workplane("XY")
      .moveTo(*p1)
      .lineTo(*p2)
      .lineTo(*p3)
      .lineTo(*p4)
      .close()
      .extrude(extrude_width)
)

result.val().exportStl("CTP.stl")