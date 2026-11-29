import cadquery as cq
import math

# Parameters
d_large = 0.485133
r_large = d_large / 2

d_small = 0.157385
r_small = d_small / 2

length_total = 0.993343
extrude_width = 0.243343

# Compute center distance
# As per instructions:
# distance = total length - (sum of radii)
center_dist = length_total - (r_large + r_small)

# Circle centers
center1 = (0, 0)  # Large circle at origin
center2 = (center_dist, 0)  # Small circle to the right

# Find the two mutual external tangent points
# Vector from large center to small center
C1 = cq.Vector(center1)
C2 = cq.Vector(center2)
d = (C2 - C1).Length

# External tangent angle offset
# https://math.stackexchange.com/questions/2248617/how-to-find-the-equation-of-common-tangent-to-two-circles
angle_offset = math.acos((r_large - r_small) / d)

# Angle of line connecting centers
base_angle = math.atan2(C2.y - C1.y, C2.x - C1.x)

# Points on large circle
pt1a_angle = base_angle + angle_offset
pt1b_angle = base_angle - angle_offset
pt1a = (center1[0] + r_large * math.cos(pt1a_angle),
         center1[1] + r_large * math.sin(pt1a_angle))
pt1b = (center1[0] + r_large * math.cos(pt1b_angle),
         center1[1] + r_large * math.sin(pt1b_angle))

# Points on small circle
pt2a_angle = base_angle + angle_offset
pt2b_angle = base_angle - angle_offset
pt2a = (center2[0] + r_small * math.cos(pt2a_angle),
         center2[1] + r_small * math.sin(pt2a_angle))
pt2b = (center2[0] + r_small * math.cos(pt2b_angle),
         center2[1] + r_small * math.sin(pt2b_angle))

# Build closed wire: Large arc -> tangent -> small arc -> tangent
sketch = (
    cq.Workplane("XY")
    .moveTo(*pt1a)
    .radiusArc(pt1b, r_large)
    .lineTo(*pt2b)
    .radiusArc(pt2a, r_small)
    .lineTo(*pt1a)
    .close()
)

result = sketch.extrude(extrude_width)

# Export as STL
result.val().exportStl("CoT_RS.stl")
