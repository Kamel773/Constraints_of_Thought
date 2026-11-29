import cadquery as cq
import math

# Parameters
D1 = 0.485133  # Diameter of large circle
D2 = 0.157385  # Diameter of small circle
R1 = D1 / 2
R2 = D2 / 2
profile_length = 0.993343  # Total length
extrude_width = 0.243343

# Compute center-to-center distance
# Described: circles separated by distance equal to the diameter of the larger circle,
# calculated as (total length) - (sum of the radii)
center_distance = profile_length - (R1 + R2)

# Place large circle at (0, 0)
# Place small circle on x-axis at (center_distance, 0)
center1 = (0, 0)
center2 = (center_distance, 0)

# Find tangent points between the two circles (external tangents)
dx = center2[0] - center1[0]
dy = center2[1] - center1[1]
d = math.hypot(dx, dy)

# External tangent angle
angle = math.acos((R1 - R2)/d)

# Angle from center1 to center2
base_angle = math.atan2(dy, dx)

# Tangent angles
angle1a = base_angle + angle
angle1b = base_angle - angle
angle2a = base_angle + angle
angle2b = base_angle - angle

# Tangent points on large circle
p1a = (center1[0] + R1 * math.cos(angle1a), center1[1] + R1 * math.sin(angle1a))
p1b = (center1[0] + R1 * math.cos(angle1b), center1[1] + R1 * math.sin(angle1b))
# Tangent points on small circle
p2a = (center2[0] + R2 * math.cos(angle1a), center2[1] + R2 * math.sin(angle1a))
p2b = (center2[0] + R2 * math.cos(angle1b), center2[1] + R2 * math.sin(angle1b))

# Build the profile: Start at p1a, arc on large circle to p1b, line to p2b, arc on small circle to p2a, line back to p1a

# Calculate sweep angles for arcs
start_angle1 = math.degrees(math.atan2(p1a[1] - center1[1], p1a[0] - center1[0]))
end_angle1 = math.degrees(math.atan2(p1b[1] - center1[1], p1b[0] - center1[0]))
start_angle2 = math.degrees(math.atan2(p2b[1] - center2[1], p2b[0] - center2[0]))
end_angle2 = math.degrees(math.atan2(p2a[1] - center2[1], p2a[0] - center2[0]))

# Ensure arc direction is correct (always less than 360 degrees)
# For the large circle, the arc goes from p1a to p1b (counter-clockwise)
# For the small circle, the arc goes from p2b to p2a (counter-clockwise)

# Construct the profile
result = (
    cq.Workplane("XY")
    .moveTo(p1a[0], p1a[1])
    .threePointArc((
        center1[0] + R1 * math.cos(math.radians((start_angle1 + end_angle1)/2)),
        center1[1] + R1 * math.sin(math.radians((start_angle1 + end_angle1)/2))
    ), (p1b[0], p1b[1]))
    .lineTo(p2b[0], p2b[1])
    .threePointArc((
        center2[0] + R2 * math.cos(math.radians((start_angle2 + end_angle2)/2)),
        center2[1] + R2 * math.sin(math.radians((start_angle2 + end_angle2)/2))
    ), (p2a[0], p2a[1]))
    .lineTo(p1a[0], p1a[1])
    .close()
    .extrude(extrude_width)
)

result.val().exportStl("MCTS_with_Const.stl")