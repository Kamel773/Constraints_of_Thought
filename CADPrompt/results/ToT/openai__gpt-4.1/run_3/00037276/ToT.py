import cadquery as cq
import math

# Given parameters
d_large = 0.485133
r_large = d_large / 2

d_small = 0.157385
r_small = d_small / 2

width = 0.243343

total_length = 0.993343

# The centers should be separated so that the total length is
# total_length = (r_large + r_small) + center_separation
center_separation = total_length - (r_large + r_small)

# Place large circle at (0, 0), small at (center_separation, 0)
center_large = (0, 0)
center_small = (center_separation, 0)

# Compute the two external tangents between the circles
# Vector from large to small:
dx = center_small[0] - center_large[0]
dy = center_small[1] - center_large[1]
d = math.hypot(dx, dy)

# Angle between centers
ang_centers = math.atan2(dy, dx)
# Angle offset for external tangents
angle_offset = math.acos((r_large - r_small) / d)

# First tangent (upper)
angle1 = ang_centers + angle_offset
# Second tangent (lower)
angle2 = ang_centers - angle_offset

# Points on the large circle
pt1_large = (
    center_large[0] + r_large * math.cos(angle1),
    center_large[1] + r_large * math.sin(angle1)
)
pt2_large = (
    center_large[0] + r_large * math.cos(angle2),
    center_large[1] + r_large * math.sin(angle2)
)

# Points on the small circle
pt1_small = (
    center_small[0] + r_small * math.cos(angle1),
    center_small[1] + r_small * math.sin(angle1)
)
pt2_small = (
    center_small[0] + r_small * math.cos(angle2),
    center_small[1] + r_small * math.sin(angle2)
)

# Create the 2D profile
sk = (
    cq.Workplane("XY")
    .moveTo(*pt1_large)
    .radiusArc(center_large, r_large)
    .radiusArc(pt2_large, r_large)
    .lineTo(*pt2_small)
    .radiusArc(center_small, r_small)
    .radiusArc(pt1_small, r_small)
    .close()
)

# Extrude to 3D
result = sk.extrude(width)

# Export as STL
result.val().exportStl("ToT.stl")